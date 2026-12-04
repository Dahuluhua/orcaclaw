from __future__ import annotations

import re
from collections import Counter

from .config import RetrievalConfig
from .llm_utils import SimpleLLM, load_prompt
from .models import RetrievalBias, RetrievalPlan


STOPWORDS = {
    "the", "a", "an", "and", "or", "to", "of", "for", "in", "on", "with",
    "is", "are", "how", "what", "why", "when", "where", "does", "do", "can",
    "请", "帮我", "一下", "这个", "那个", "如何", "怎么", "为什么", "关于",
}


_ASCII_LITERAL_TOKEN = (
    r"(?:\d+[A-Za-z_]|[A-Za-z_!%])"
    r"[A-Za-z0-9_!%.-]*"
    r"(?:/[A-Za-z0-9_.-]+)*"
    r"(?:\([A-Za-z0-9+_-]+\))?"
)

LITERAL_TOKEN_PATTERN = re.compile(_ASCII_LITERAL_TOKEN)

COMPARISON_PATTERN = re.compile(
    r"\b(?:compare|comparison|differ(?:s|ence|ent)?|versus|vs\.?|relative\s+to)\b"
    r"|比较|相比|区别|差异|不同",
    re.IGNORECASE,
)

_QUOTED_LITERAL_PATTERN = re.compile(
    r"['\"`]([A-Za-z][A-Za-z0-9_!%./()\-]*)['\"`]"
)
_LABELED_LITERAL_PATTERN = re.compile(
    r"(?P<token>[!%]?[A-Za-z][A-Za-z0-9_./()\-]*)\s+"
    r"(?:keywords?|options?|parameters?|commands?|subblocks?|blocks?|entries?)\b",
    re.IGNORECASE,
)
_LITERAL_META_WORDS = {
    "exact", "input", "keyword", "option", "parameter", "command",
    "subblock", "block", "entry", "syntax", "example", "template", "orca",
}


def is_comparison_question(question: str) -> bool:
    return bool(COMPARISON_PATTERN.search(question or ""))


def is_explanatory_question(question: str) -> bool:
    q = (question or "").casefold()
    return any(
        marker in q
        for marker in (
            "meaning", "explain", "explanation", "physical interpretation",
            "purpose", "used for", "use case", "含义", "意义", "解释", "用途",
            "作用", "适用于", "是什么", "为什么",
        )
    )


def literal_token_forms(token: str) -> list[str]:
    """Split slash-separated method lists while preserving basis aliases.

    ORCA basis names use short slash suffixes such as ``def2/J`` and
    ``def2-TZVP/C``.  Longer slash-separated forms are normally lists of
    methods or keywords and should remain independently searchable.
    """
    clean = (token or "").strip().rstrip(".")
    parts = clean.split("/")
    if len(parts) <= 1:
        return [clean] if clean else []
    if len(parts) == 2 and 1 <= len(parts[1]) <= 2 and parts[1].isalpha():
        return [clean]
    return [part for part in parts if part]


def is_technical_literal_token(token: str) -> bool:
    """Return whether *token* has an explicit technical-identifier shape."""
    clean = (token or "").strip().strip("'\"`[]{}:;,\\")
    stripped = clean.lstrip("!%").rstrip(".")
    if not stripped:
        return False
    letters = [char for char in stripped if char.isalpha()]
    dotted_identifier = "." in stripped and all(
        len(part) >= 2 for part in stripped.split(".") if part
    )
    return (
        clean.startswith(("!", "%"))
        or "_" in stripped
        or any(char.isdigit() for char in stripped)
        or (len(letters) >= 2 and all(char.isupper() for char in letters))
        or any(char.isupper() for char in stripped[1:])
        or dotted_identifier
    )


def _literal_identity(token: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "", (token or "").lstrip("!%")).casefold()


def _literal_form_priority(token: str) -> int:
    clean = token or ""
    if clean.startswith(("!", "%")):
        return 2
    if any(separator in clean for separator in ("_", ".", "-", "/", "(")):
        return 1
    return 0


def _is_ignored_literal(token: str) -> bool:
    clean = (token or "").strip()
    normalized = clean.casefold().lstrip("!%")
    identity = _literal_identity(clean)
    return (
        normalized in STOPWORDS
        or normalized in _LITERAL_META_WORDS
        or (
            len(identity) == 1
            and identity.isascii()
            and identity.isalpha()
            and not clean.startswith(("!", "%"))
        )
    )


class QueryPlanner:
    def __init__(self, cfg: RetrievalConfig) -> None:
        self.cfg = cfg
        self.llm = None
        if cfg.use_llm and cfg.enable_planner and cfg.openai_api_key:
            self.llm = SimpleLLM(cfg.llm_model, cfg.openai_api_key, base_url=getattr(cfg, "llm_base_url", ""), timeout_seconds=getattr(cfg, "llm_timeout_seconds", 300))

    def plan(self, question: str) -> RetrievalPlan:
        if self.cfg.forced_routes:
            return RetrievalPlan(
                question=question,
                routes=list(self.cfg.forced_routes),
                keywords=self._fallback_keywords(question),
                entities=self._literal_terms(question)[: self.cfg.keyword_limit],
                intent="forced_routes",
                reasoning="forced by config",
                retrieval_bias=self._rule_bias(question, list(self.cfg.forced_routes)),
            )
        if self.llm:
            try:
                return self._llm_plan(question)
            except Exception:
                pass
        return self._rule_plan(question)

    def _llm_plan(self, question: str) -> RetrievalPlan:
        prompt = load_prompt(self.cfg.prompt_dir, "planner.md")
        data = self.llm.complete_json(prompt, question)
        deterministic_routes = self._deterministic_routes(question)
        routes = self._normalize_routes([*(data.get("routes") or ["content"]), *deterministic_routes])
        if is_explanatory_question(question) and "content" not in routes:
            routes.append("content")
        keywords = self._merge_literal_terms(question, (data.get("keywords") or self._fallback_keywords(question)))[: self.cfg.keyword_limit]
        entities = self._merge_literal_terms(question, (data.get("entities") or []))[: self.cfg.keyword_limit]
        bias = self._coerce_bias(data.get("retrieval_bias") or {}, question, routes)
        if deterministic_routes:
            for note in deterministic_routes:
                marker = f"deterministic_route::{note}"
                if marker not in bias.notes:
                    bias.notes.append(marker)
        return RetrievalPlan(
            question=question,
            routes=routes,
            keywords=keywords,
            entities=entities,
            intent=data.get("intent", "general"),
            reasoning=data.get("reasoning", ""),
            retrieval_bias=bias,
        )

    def _rule_plan(self, question: str) -> RetrievalPlan:
        routes = self._deterministic_routes(question)
        q = question.lower()
        if not routes or is_explanatory_question(question) or any(k in q for k in ["介绍", "安装", "module", "变量", "平台", "环境变量", "program"]):
            routes.append("content")
        routes = self._normalize_routes(routes)
        return RetrievalPlan(
            question=question,
            routes=routes,
            keywords=self._fallback_keywords(question),
            entities=self._literal_terms(question)[: self.cfg.keyword_limit],
            intent="comparison" if is_comparison_question(question) else "rule_based",
            reasoning="rule-based route planning with retrieval bias",
            retrieval_bias=self._rule_bias(question, routes),
        )

    def _coerce_bias(self, raw: dict, question: str, routes: list[str]) -> RetrievalBias:
        bias = self._rule_bias(question, routes)
        if not isinstance(raw, dict):
            return bias
        for field_name in (
            "prefer_local_section",
            "prefer_troubleshooting_pattern",
            "prefer_template_examples",
            "allow_cross_section",
            "require_original_snippets",
            "enable_deeper_expansion",
        ):
            if field_name in raw:
                setattr(bias, field_name, bool(raw[field_name]))
        for field_name in ("section_recall_weight", "path_recall_weight"):
            if field_name in raw:
                try:
                    setattr(bias, field_name, float(raw[field_name]))
                except Exception:
                    pass
        if "max_hops" in raw:
            try:
                bias.max_hops = max(1, int(raw["max_hops"]))
            except Exception:
                pass
        notes = raw.get("notes")
        if isinstance(notes, list):
            bias.notes.extend(str(x) for x in notes[:8])
        return bias

    def _rule_bias(self, question: str, routes: list[str]) -> RetrievalBias:
        q = question.lower()
        notes: list[str] = []
        prefer_local_section = any(tok in q for tok in ["哪一节", "这一节", "原文", "出处", "本节", "section", "章节", "位置"])
        prefer_troubleshooting_pattern = "troubleshooting" in routes or any(tok in q for tok in ["报错", "错误", "失败", "不收敛", "重启", "oom"]) 
        prefer_template_examples = "template" in routes or any(tok in q for tok in ["模板", "示例", "例子", "example", "case", "变量怎么填"]) 
        allow_cross_section = not prefer_local_section or any(tok in q for tok in ["相关", "还有", "扩展", "关联", "cross", "bridge", "更多", "compare", "区别"]) 
        require_original_snippets = True
        enable_deeper_expansion = any(tok in q for tok in ["相关", "延伸", "扩展", "更多", "why", "原因", "解决", "步骤", "链路"]) or prefer_troubleshooting_pattern
        max_hops = 2
        if prefer_troubleshooting_pattern:
            max_hops = 4
            notes.append("troubleshooting_pattern")
        elif prefer_template_examples:
            max_hops = 3
            notes.append("template_example_focus")
        elif "syntax" in routes:
            max_hops = 3
            notes.append("syntax_route")
        if prefer_local_section:
            notes.append("prefer_local_section")
        if allow_cross_section:
            notes.append("allow_cross_section")

        section_recall_weight = 0.22 if prefer_local_section else 0.14
        path_recall_weight = 0.22 if enable_deeper_expansion else 0.12
        return RetrievalBias(
            prefer_local_section=prefer_local_section,
            prefer_troubleshooting_pattern=prefer_troubleshooting_pattern,
            prefer_template_examples=prefer_template_examples,
            allow_cross_section=allow_cross_section,
            require_original_snippets=require_original_snippets,
            enable_deeper_expansion=enable_deeper_expansion,
            section_recall_weight=section_recall_weight,
            path_recall_weight=path_recall_weight,
            max_hops=max_hops,
            notes=notes,
        )


    def _deterministic_routes(self, question: str) -> list[str]:
        q = question.lower()
        routes: list[str] = []
        literal_terms = self._literal_terms(question)
        if any(k in q for k in ["在哪", "哪一章", "哪一节", "section", "chapter", "path", "位置", "原文", "出处"]):
            routes.append("navigation")
        if any(k in q for k in ["报错", "错误", "不收敛", "oom", "trouble", "problem", "error", "fix", "解决", "重启", "restart"]):
            routes.append("troubleshooting")
        if is_comparison_question(question):
            routes.append("content")
        has_literal_command = bool(literal_terms) or any(k in q for k in ["!", "%", "keyword", "syntax", "参数", "关键字", "命令", "输入文件", "block", "用法"])
        if has_literal_command:
            routes.append("syntax")
        if any(k in q for k in ["例子", "模板", "example", "template", "case", "示例", "变量"]):
            routes.append("template")
        return routes

    def _normalize_routes(self, routes: list[str]) -> list[str]:
        seen = []
        for route in routes:
            r = route.strip().lower()
            if r in {"navigation", "content", "syntax", "template", "troubleshooting"} and r not in seen:
                seen.append(r)
        return seen or ["content"]

    def _fallback_keywords(self, question: str) -> list[str]:
        tokens = re.findall(
            rf"{_ASCII_LITERAL_TOKEN}|[\u4e00-\u9fff]{{2,}}",
            question,
        )
        counts = Counter(
            tok for tok in tokens
            if tok.lower().strip(".") not in STOPWORDS
        )
        ordered = self._merge_literal_terms(question, [tok for tok, _ in counts.most_common(self.cfg.keyword_limit)])
        if not ordered:
            ordered = [question]
        return ordered[: self.cfg.keyword_limit]

    def _literal_terms(self, question: str) -> list[str]:
        order: list[str] = []
        representatives: dict[str, str] = {}

        def add(clean: str, *, explicit: bool = False) -> None:
            clean = clean.strip().strip("'\"`[]{}:;,\\").rstrip(".")
            if not clean or (not explicit and not is_technical_literal_token(clean)):
                return
            if _is_ignored_literal(clean):
                return
            identity = _literal_identity(clean)
            if not identity:
                return
            if identity not in representatives:
                order.append(identity)
                representatives[identity] = clean
            elif _literal_form_priority(clean) > _literal_form_priority(representatives[identity]):
                representatives[identity] = clean

        for matched_token in LITERAL_TOKEN_PATTERN.findall(question):
            forms = literal_token_forms(matched_token)
            for token in forms:
                add(token)
        for pattern in (_QUOTED_LITERAL_PATTERN, _LABELED_LITERAL_PATTERN):
            for match in pattern.finditer(question):
                token = match.groupdict().get("token") or match.group(1)
                for form in literal_token_forms(token):
                    add(form, explicit=True)
        return [representatives[identity] for identity in order]

    def _merge_literal_terms(self, question: str, values: list[str]) -> list[str]:
        merged: list[str] = []
        for token in [*self._literal_terms(question), *values]:
            if token and not _is_ignored_literal(token) and token not in merged:
                merged.append(token)
        return merged
