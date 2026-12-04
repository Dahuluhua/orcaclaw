from __future__ import annotations

import math
import re
from pathlib import Path
from typing import Optional

from orca_openclaw.core.electrons import (
    validate_electron_multiplicity,
    validate_electron_multiplicity_values,
    xyz_text_electron_count,
)
from orca_openclaw.core.run_store import (
    append_event,
    artifact_root,
    safe_artifact_relpath,
    safe_slug,
    update_manifest,
    write_registered_artifact,
    run_exists,
)
from orca_openclaw.core.tool_result import artifact, result

_XYZFILE_RE = re.compile(r"^\s*\*\s+xyzfile\s+(?P<charge>[-+]?\d+)\s+(?P<multiplicity>\d+)\s+(?P<name>\S+)\s*$", re.IGNORECASE | re.MULTILINE)
_INLINE_XYZ_RE = re.compile(r"^\s*\*\s+xyz\s+(?P<charge>[-+]?\d+)\s+(?P<multiplicity>\d+)\s*$", re.IGNORECASE | re.MULTILINE)
_STAR_BASIS_RE = re.compile(r"^\s*\*\s*basis\b", re.IGNORECASE | re.MULTILINE)
_NEW_JOB_RE = re.compile(r"^\s*\$new_job\b", re.IGNORECASE | re.MULTILINE)
_NEW_GTO_RE = re.compile(r"^\s*newgto\s+(?P<target>[A-Za-z]{1,2}|\d+)\b", re.IGNORECASE | re.MULTILINE)
_BASIS_SCAN_TOKEN_RE = re.compile(
    r"(?P<block>%[A-Za-z][A-Za-z0-9_]*)"
    r"|(?P<declaration>\b(?P<keyword>NewGTO|NewAuxGTO|NewAuxJGTO|NewAuxCGTO|NewAuxJKGTO)"
    r"\s+(?P<target>[A-Za-z]{1,2}|\d+)\b)"
    r"|(?P<end>\bend\b)",
    re.IGNORECASE,
)
_ROUTE_LINE_RE = re.compile(r"^\s*!\s*(?P<body>.*)$", re.MULTILINE)
_PARAMETERIZED_CASSCF_SIMPLE_RE = re.compile(
    r"(?<!\S)(?P<keyword>(?:SA-)?CASSCF)\s*\((?P<parameters>[^()\r\n]*)\)",
    re.IGNORECASE,
)
_SCF_BLOCK_RE = re.compile(r"%scf\b(?P<body>.*?)\bend\b", re.IGNORECASE | re.DOTALL)
_METHOD_BLOCK_RE = re.compile(r"%method\b(?P<body>.*?)\bend\b", re.IGNORECASE | re.DOTALL)
_MOINP_RE = re.compile(
    r"^\s*%moinp\s+(?:\"(?P<double>[^\"]+)\"|'(?P<single>[^']+)'|(?P<bare>\S+))",
    re.IGNORECASE | re.MULTILINE,
)
_REDUCED_ORBITAL_POPULATION_RE = re.compile(r"\bP_ReducedOrbPopMO_L\b", re.IGNORECASE)
_AILFT_SKIP_ORBOPT_TRUE_RE = re.compile(
    r"\bAILFT_SkipOrbOpt\s*(?:=\s*)?true\b",
    re.IGNORECASE,
)
_ORCA_BLOCK_TOKEN_RE = re.compile(r"%[A-Za-z][A-Za-z0-9_]*|[A-Za-z][A-Za-z0-9_]*")
_CASSCF_NESTED_BLOCKS = {
    "ailft",
    "aniso",
    "aughess",
    "ci",
    "dmrg",
    "ptsettings",
    "refs",
    "rel",
}
_HFTYP_RESTRICTED_RE = re.compile(r"\bhftyp\s*(?:=\s*)?(?:rhf|rks)\b", re.IGNORECASE)
_ALLOW_RHF_TRUE_RE = re.compile(r"\ballowrhf\s*(?:=\s*)?true\b", re.IGNORECASE)
_CASSCF_NEL_RE = re.compile(r"\bnel\s*(?:=\s*)?(?P<nel>\d+)\b", re.IGNORECASE)
_CASSCF_NORB_RE = re.compile(r"\bnorb\s*(?:=\s*)?(?P<norb>\d+)\b", re.IGNORECASE)
_CASSCF_MULT_RE = re.compile(
    r"\bmult\s*(?:=\s*)?(?P<values>\d+(?:\s*,\s*\d+)*)",
    re.IGNORECASE,
)
_CASSCF_NROOTS_RE = re.compile(
    r"\bnroots\s*(?:=\s*)?(?P<values>\d+(?:\s*,\s*\d+)*)",
    re.IGNORECASE,
)
_CASSCF_LFTCASE_RE = re.compile(
    r"\bLFTCase\s*(?:=\s*)?(?P<value>[A-Za-z0-9_+-]+)",
    re.IGNORECASE,
)
_CASSCF_TRAFOSTEP_RI_RE = re.compile(
    r"\bTrafoStep\s*(?:=\s*)?RI\b",
    re.IGNORECASE,
)
_NEVPT2_REQUEST_RE = re.compile(r"\b[A-Za-z0-9_-]*NEVPT2\b", re.IGNORECASE)
_SIMPLE_AUX_BASIS_RE = re.compile(
    r"(?<!\S)(?P<token>[A-Za-z0-9][A-Za-z0-9_.+*()\-]*/(?:JK|J|C))(?=\s|$)",
    re.IGNORECASE,
)
def _safe_input_relpath(relpath: Optional[str], molecule: Optional[str]) -> str:
    if relpath:
        clean = safe_artifact_relpath(relpath, default_dir="inputs")
    else:
        safe = safe_slug((molecule or "molecule").lower().replace(" ", "_"), "molecule")
        clean = f"inputs/{safe}.inp"
    if not clean.startswith("inputs/"):
        raise ValueError("ORCA input artifacts must be written under inputs/.")
    if not clean.lower().endswith(".inp"):
        raise ValueError("ORCA input artifact relpath must end with .inp.")
    return clean


def _without_orca_comments(text: str) -> str:
    return "\n".join(line.split("#", 1)[0] for line in text.splitlines())


def _mask_quoted_strings(text: str) -> str:
    return re.sub(
        r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',
        lambda match: " " * len(match.group(0)),
        text,
    )


def _basis_block_facts(text: str) -> list[dict]:
    """Report observable closure facts for element-level basis sub-blocks."""

    facts: list[dict] = []
    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(text), start=1):
        clean = _without_orca_comments(raw_job_text)
        scan_text = _mask_quoted_strings(clean)
        current: Optional[dict] = None
        active_declaration: Optional[dict] = None
        completed: list[dict] = []

        for match in _BASIS_SCAN_TOKEN_RE.finditer(scan_text):
            line_number = scan_text.count("\n", 0, match.start()) + 1
            block_token = match.group("block")
            if current is None:
                if block_token and block_token.casefold() == "%basis":
                    current = {
                        "job": job_number,
                        "line": line_number,
                        "block_closed": False,
                        "declarations": [],
                    }
                continue

            if block_token:
                if active_declaration is not None:
                    active_declaration["issue"] = "end_not_found"
                    active_declaration = None
                completed.append(current)
                current = None
                if block_token.casefold() == "%basis":
                    current = {
                        "job": job_number,
                        "line": line_number,
                        "block_closed": False,
                        "declarations": [],
                    }
                continue

            if match.group("declaration"):
                if active_declaration is not None:
                    active_declaration["issue"] = "next_declaration_before_end"
                active_declaration = {
                    "keyword": match.group("keyword"),
                    "target": match.group("target"),
                    "line": line_number,
                    "closed": False,
                }
                current["declarations"].append(active_declaration)
                continue

            if match.group("end"):
                if active_declaration is not None:
                    active_declaration["closed"] = True
                    active_declaration = None
                else:
                    current["block_closed"] = True
                    completed.append(current)
                    current = None

        if current is not None:
            if active_declaration is not None:
                active_declaration["issue"] = "end_not_found"
            completed.append(current)

        for block in completed:
            declarations = list(block.pop("declarations"))
            unclosed = [
                {
                    "keyword": item["keyword"],
                    "target": item["target"],
                    "line": item["line"],
                    "issue": item.get("issue", "end_not_found"),
                }
                for item in declarations
                if not item["closed"]
            ]
            if not declarations and block["block_closed"]:
                continue
            block["declaration_count"] = len(declarations)
            block["closed_declaration_count"] = len(declarations) - len(unclosed)
            if unclosed:
                block["unclosed_declarations"] = unclosed
            facts.append(block)
    return facts


def _scan_casscf_blocks(job_text: str, job_number: int) -> tuple[list[str], Optional[dict]]:
    """Return recognized %casscf bodies and a structural error, if present.

    This is deliberately not a general ORCA grammar.  It balances ``end`` for
    the CASSCF child blocks documented in the ORCA manual, including AILFT,
    properties (``rel``/``aniso``), CI/DMRG, references, augmented-Hessian
    settings and perturbation-theory settings.
    """

    clean = _without_orca_comments(job_text)
    scan_text = _mask_quoted_strings(clean)
    bodies: list[str] = []
    stack: list[str] = []
    body_start: Optional[int] = None
    just_closed_casscf = False
    last_closed_block = ""

    for match in _ORCA_BLOCK_TOKEN_RE.finditer(scan_text):
        token = match.group(0).casefold()
        line_number = scan_text.count("\n", 0, match.start()) + 1
        if not stack:
            if token == "%casscf":
                stack.append(token)
                body_start = match.end()
                just_closed_casscf = False
            elif just_closed_casscf:
                if token == "end":
                    return bodies, {
                        "reason": (
                            f"ORCA job {job_number} has an extra end after a closed %casscf "
                            f"block (line {line_number})."
                        ),
                        "job": job_number,
                        "open_block_stack": [],
                    }
                just_closed_casscf = False
            continue

        if token.startswith("%"):
            return bodies, {
                "reason": (
                    f"ORCA job {job_number} starts {token} before closing %casscf "
                    f"(line {line_number})."
                ),
                "job": job_number,
                "open_block_stack": list(stack),
                "end_closure_rule": "Each end closes only the innermost open block.",
            }
        if token == "end":
            last_closed_block = stack.pop()
            if not stack:
                assert body_start is not None
                bodies.append(clean[body_start : match.start()])
                body_start = None
                just_closed_casscf = True
            continue
        if len(stack) == 1 and token in _CASSCF_NESTED_BLOCKS:
            stack.append(token)

    if stack:
        unclosed = stack[-1]
        label = "%casscf" if unclosed == "%casscf" else f"{unclosed} inside %casscf"
        open_stack = list(stack)
        rendered_stack = " > ".join(open_stack)
        last_closed_note = (
            f" The last end closed {last_closed_block}, leaving {rendered_stack} open."
            if last_closed_block
            else ""
        )
        return bodies, {
            "reason": (
                f"ORCA job {job_number} has an unclosed {label} block. Open block stack "
                f"(outermost to innermost): {rendered_stack}.{last_closed_note} Each end "
                "closes only the innermost open block; every remaining block needs its "
                "own end."
            ),
            "job": job_number,
            "open_block_stack": open_stack,
            **({"last_closed_block": last_closed_block} if last_closed_block else {}),
            "end_closure_rule": "Each end closes only the innermost open block.",
        }
    return bodies, None


def _casscf_child_spans(body: str) -> list[tuple[str, int, int]]:
    """Locate recognized direct child blocks inside one validated CASSCF body."""

    scan_text = _mask_quoted_strings(_without_orca_comments(body))
    spans: list[tuple[str, int, int]] = []
    active_name = ""
    active_start = 0
    for match in _ORCA_BLOCK_TOKEN_RE.finditer(scan_text):
        token = match.group(0).casefold()
        if active_name:
            if token == "end":
                spans.append((active_name, active_start, match.end()))
                active_name = ""
            continue
        if token in _CASSCF_NESTED_BLOCKS:
            active_name = token
            active_start = match.start()
    return spans


def _casscf_direct_text(body: str) -> str:
    """Mask child blocks so direct CASSCF options are not confused with child options."""

    characters = list(body)
    for _, start, end in _casscf_child_spans(body):
        for position in range(start, end):
            if characters[position] != "\n":
                characters[position] = " "
    return "".join(characters)


def _casscf_lftcase_entries(body: str) -> list[dict]:
    spans = _casscf_child_spans(body)
    entries: list[dict] = []
    for match in _CASSCF_LFTCASE_RE.finditer(body):
        child = next(
            (name for name, start, end in spans if start <= match.start() < end),
            "",
        )
        entries.append(
            {
                "value": match.group("value"),
                "scope": f"%casscf>{child}" if child else "%casscf",
            }
        )
    return entries


def _route_keywords(text: str) -> set[str]:
    keywords: set[str] = set()
    for match in _ROUTE_LINE_RE.finditer(text):
        keywords.update(
            token.casefold()
            for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]*", match.group("body"))
        )
    return keywords


def _active_space_selector(job_text: str) -> str | None:
    """Return the explicitly requested automatic active-space selector, if any."""

    scan_text = _mask_quoted_strings(_without_orca_comments(job_text))
    if "avas" in _route_keywords(scan_text):
        return "AVAS"
    if any(
        re.search(r"(?<!\S)avas(?=\s|$)", match.group("body"), re.IGNORECASE)
        for match in _SCF_BLOCK_RE.finditer(scan_text)
    ):
        return "AVAS"
    return None


def _job_multiplicity(text: str) -> Optional[int]:
    coordinate = _XYZFILE_RE.search(text) or _INLINE_XYZ_RE.search(text)
    if coordinate is None:
        return None
    return int(coordinate.group("multiplicity"))


def _validate_orca_spin_settings(text: str) -> Optional[str]:
    """Return a deterministic spin/reference error for an ORCA input, if any."""

    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(text), start=1):
        job_text = _without_orca_comments(raw_job_text)
        multiplicity = _job_multiplicity(job_text)
        route_keywords = _route_keywords(job_text)
        explicit_restricted = bool({"rhf", "rks"} & route_keywords) or any(
            _HFTYP_RESTRICTED_RE.search(match.group("body"))
            for match in _SCF_BLOCK_RE.finditer(job_text)
        )
        allow_rhf = "allowrhf" in route_keywords or any(
            _ALLOW_RHF_TRUE_RE.search(match.group("body"))
            for match in _METHOD_BLOCK_RE.finditer(job_text)
        )
        if multiplicity is not None and multiplicity > 1 and explicit_restricted and not allow_rhf:
            return (
                f"ORCA job {job_number} explicitly requests RHF/RKS for multiplicity {multiplicity}. "
                "Use an open-shell reference, or deliberately enable ORCA's documented "
                "AllowRHF override when a half-electron restricted reference is intended."
            )

        casscf_blocks, _ = _scan_casscf_blocks(job_text, job_number)
        for body in casscf_blocks:
            direct_body = _casscf_direct_text(body)
            nel_match = _CASSCF_NEL_RE.search(direct_body)
            if nel_match is None:
                continue
            nel = int(nel_match.group("nel"))
            mult_match = _CASSCF_MULT_RE.search(direct_body)
            if mult_match is not None:
                requested_multiplicities = [
                    int(value.strip()) for value in mult_match.group("values").split(",")
                ]
            elif multiplicity is not None:
                requested_multiplicities = [multiplicity]
            else:
                continue
            automatic_selector = _active_space_selector(job_text)
            invalid = [
                value
                for value in requested_multiplicities
                if value <= 0
                or (automatic_selector is None and nel % 2 == value % 2)
            ]
            if invalid:
                rendered = ", ".join(str(value) for value in invalid)
                if automatic_selector:
                    return (
                        f"ORCA job {job_number} requests invalid CASSCF multiplicity "
                        f"value(s): {rendered}. Multiplicities must be positive integers."
                    )
                return (
                    f"ORCA job {job_number} requests CASSCF nel={nel} with incompatible "
                    f"multiplicity value(s): {rendered}. Even active-electron counts require "
                    "odd multiplicities; odd active-electron counts require even multiplicities."
                )
    return None


def _maximum_spin_free_csf_count(nel: int, norb: int, multiplicity: int) -> int:
    """Return the exact number of spin-adapted CSFs for one CAS spin."""

    if nel < 0 or norb <= 0 or nel > 2 * norb or multiplicity <= 0:
        return 0
    alpha_numerator = nel + multiplicity - 1
    beta_numerator = nel - multiplicity + 1
    if alpha_numerator % 2 or beta_numerator % 2:
        return 0
    alpha = alpha_numerator // 2
    beta = beta_numerator // 2
    if not (0 <= beta <= alpha <= norb):
        return 0
    fixed_ms = math.comb(norb, alpha) * math.comb(norb, beta)
    next_ms = (
        math.comb(norb, alpha + 1) * math.comb(norb, beta - 1)
        if alpha < norb and beta > 0
        else 0
    )
    return fixed_ms - next_ms


def _other_casscf_spin_spaces(nel: int, norb: int, requested: list[int]) -> list[dict]:
    """Return exact nonzero CAS spin spaces that were not explicitly requested."""

    maximum_unpaired = min(nel, 2 * norb - nel)
    if maximum_unpaired < 0:
        return []
    spaces: list[dict] = []
    for multiplicity in range(maximum_unpaired + 1, 0, -2):
        count = _maximum_spin_free_csf_count(nel, norb, multiplicity)
        if count and multiplicity not in requested:
            spaces.append(
                {
                    "multiplicity": multiplicity,
                    "maximum_spin_free_roots": count,
                }
            )
    return spaces


def _requests_nevpt2_ailft(job_text: str, casscf_blocks: list[str]) -> bool:
    """Return whether one job explicitly combines NEVPT2 and CASSCF AILFT."""

    scan_text = _mask_quoted_strings(_without_orca_comments(job_text))
    if _NEVPT2_REQUEST_RE.search(scan_text) is None:
        return False
    if "ailft" in _route_keywords(job_text):
        return True
    return any(
        _CASSCF_LFTCASE_RE.search(body)
        or any(name == "ailft" for name, _, _ in _casscf_child_spans(body))
        for body in casscf_blocks
    )


def _casscf_root_spaces(text: str) -> list[dict]:
    """Expose root-space arithmetic as facts; do not decide scientific suitability."""

    spaces: list[dict] = []
    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(text), start=1):
        job_text = _without_orca_comments(raw_job_text)
        job_multiplicity = _job_multiplicity(job_text)
        casscf_blocks, _ = _scan_casscf_blocks(job_text, job_number)
        nevpt2_ailft_requested = _requests_nevpt2_ailft(job_text, casscf_blocks)
        active_space_selector = _active_space_selector(job_text)
        for body in casscf_blocks:
            direct_body = _casscf_direct_text(body)
            nel_match = _CASSCF_NEL_RE.search(direct_body)
            norb_match = _CASSCF_NORB_RE.search(direct_body)
            if nel_match is None or norb_match is None:
                continue
            nel = int(nel_match.group("nel"))
            norb = int(norb_match.group("norb"))
            mult_match = _CASSCF_MULT_RE.search(direct_body)
            if mult_match is not None:
                multiplicities = [int(value.strip()) for value in mult_match.group("values").split(",")]
            elif job_multiplicity is not None:
                multiplicities = [job_multiplicity]
            else:
                continue
            root_match = _CASSCF_NROOTS_RE.search(direct_body)
            requested_roots = (
                [int(value.strip()) for value in root_match.group("values").split(",")]
                if root_match is not None
                else []
            )
            maximum_roots: list[Optional[int]] = (
                [None for _ in multiplicities]
                if active_space_selector
                else [
                    _maximum_spin_free_csf_count(nel, norb, multiplicity)
                    for multiplicity in multiplicities
                ]
            )
            item = {
                "job": job_number,
                "multiplicities": multiplicities,
            }
            if active_space_selector:
                item.update(
                    {
                        "requested_nel": nel,
                        "requested_norb": norb,
                        "nel_norb_scope": "requested_input_ignored_by_active_space_selector",
                        "active_space_selector": active_space_selector,
                        "effective_nel": None,
                        "effective_norb": None,
                        "maximum_spin_free_roots_scope": (
                            "unknown_until_runtime_effective_active_space_is_reported"
                        ),
                    }
                )
            else:
                item.update(
                    {
                        "nel": nel,
                        "norb": norb,
                        "maximum_spin_free_roots": maximum_roots,
                    }
                )
            if requested_roots:
                item["requested_roots"] = requested_roots
            if nevpt2_ailft_requested:
                item["nevpt2_ailft_requested"] = True
                saturation: list[Optional[bool]] = []
                for index in range(len(multiplicities)):
                    maximum = maximum_roots[index]
                    saturation.append(
                        requested_roots[index] >= maximum
                        if index < len(requested_roots)
                        and maximum is not None
                        and maximum > 0
                        else None
                    )
                item["nevpt2_ailft_root_saturated"] = saturation
            if not active_space_selector:
                other_spin_spaces = _other_casscf_spin_spaces(nel, norb, multiplicities)
                if other_spin_spaces:
                    item["other_mathematical_spin_spaces"] = other_spin_spaces
            spaces.append(item)
    return spaces


def _observed_auxiliary_basis_sources(job_text: str) -> tuple[list[str], list[str]]:
    """Return observable AuxJ/AuxC sources without deciding basis suitability."""

    tokens = list(dict.fromkeys(match.group("token") for match in _SIMPLE_AUX_BASIS_RE.finditer(job_text)))
    aux_j = [token for token in tokens if token.casefold().endswith(("/j", "/jk"))]
    aux_c = [token for token in tokens if token.casefold().endswith("/c")]
    route_keywords = _route_keywords(job_text)
    if "autoaux" in route_keywords:
        aux_j.append("AutoAux")
        aux_c.append("AutoAux")
    declarations = {
        "AuxJ": r"\b(?:AuxJ|NewAuxGTO|AddAuxGTO|NewAuxJGTO|AddAuxJGTO|FragAuxJ)\b",
        "AuxC": r"\b(?:AuxC|NewAuxCGTO|AddAuxCGTO|FragAuxC)\b",
        "AuxJK": r"\b(?:AuxJK|NewAuxJKGTO|AddAuxJKGTO|FragAuxJK)\b",
    }
    for label, pattern in declarations.items():
        if re.search(pattern, job_text, re.IGNORECASE):
            if label in {"AuxJ", "AuxJK"}:
                aux_j.append(f"explicit {label} declaration")
            if label == "AuxC":
                aux_c.append(f"explicit {label} declaration")
    return list(dict.fromkeys(aux_j)), list(dict.fromkeys(aux_c))


def _casscf_ri_facts(job_text: str, casscf_blocks: list[str]) -> dict | None:
    route_keywords = _route_keywords(job_text)
    requested_by: list[str] = []
    if "rijcosx" in route_keywords:
        requested_by.append("RIJCOSX")
    if any(_CASSCF_TRAFOSTEP_RI_RE.search(_casscf_direct_text(body)) for body in casscf_blocks):
        requested_by.append("TrafoStep RI")
    if not requested_by:
        return None
    aux_j, aux_c = _observed_auxiliary_basis_sources(job_text)
    return {
        "requested_by": requested_by,
        "aux_j_sources": aux_j,
        "aux_c_sources": aux_c,
    }


def _casscf_input_facts(text: str) -> list[dict]:
    """Expose observable orbital-input facts without judging the active space."""

    facts: list[dict] = []
    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(text), start=1):
        job_text = _without_orca_comments(raw_job_text)
        casscf_blocks, _ = _scan_casscf_blocks(job_text, job_number)
        if not casscf_blocks:
            continue
        moinp_match = _MOINP_RE.search(job_text)
        moinp_filename = ""
        if moinp_match is not None:
            moinp_filename = next(
                (value for value in moinp_match.groupdict().values() if value is not None),
                "",
            )
        item = {
            "job": job_number,
            "moinp_reference_present": bool(moinp_match),
            **({"moinp_filename": moinp_filename} if moinp_filename else {}),
            "moread_keyword_present": "moread" in _route_keywords(job_text),
            "noiter_keyword_present": "noiter" in _route_keywords(job_text),
            "ailft_skip_orbital_optimization_true": any(
                _AILFT_SKIP_ORBOPT_TRUE_RE.search(body) for body in casscf_blocks
            ),
            "per_mo_composition_output_requested": bool(
                _REDUCED_ORBITAL_POPULATION_RE.search(job_text)
            ),
        }
        active_space_selector = _active_space_selector(job_text)
        if active_space_selector:
            item["active_space_selector"] = active_space_selector
        lftcase_entries = [
            entry
            for body in casscf_blocks
            for entry in _casscf_lftcase_entries(body)
        ]
        if lftcase_entries:
            item["lftcase_entries"] = lftcase_entries
        ri_facts = _casscf_ri_facts(job_text, casscf_blocks)
        if ri_facts:
            item["casscf_ri"] = ri_facts
        if _requests_nevpt2_ailft(job_text, casscf_blocks):
            _, aux_c_sources = _observed_auxiliary_basis_sources(job_text)
            item["nevpt2_ailft"] = {"aux_c_sources": aux_c_sources}
        facts.append(item)
    return facts


def _validate_orca_input_text(input_text: str, *, run_id: Optional[str] = None) -> dict:
    text = input_text or ""
    stripped = text.strip()
    if not stripped:
        return {"valid": False, "preflight_status": "failed", "reason": "ORCA input text is required."}
    if len(stripped) > 300_000:
        return {"valid": False, "preflight_status": "failed", "reason": "ORCA input text is too large for this local artifact writer."}
    if _STAR_BASIS_RE.search(stripped):
        return {
            "valid": False,
            "preflight_status": "failed",
            "reason": "ORCA input blocks start with '%'; use '%basis', not '*basis'.",
        }
    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(stripped), start=1):
        job_text = _without_orca_comments(raw_job_text)
        for route_line in _ROUTE_LINE_RE.finditer(job_text):
            match = _PARAMETERIZED_CASSCF_SIMPLE_RE.search(route_line.group("body"))
            if match is None:
                continue
            observed = match.group(0)
            return {
                "valid": False,
                "preflight_status": "failed",
                "reason": (
                    f"ORCA job {job_number} uses unsupported parameterized CASSCF "
                    f"simple-input keyword '{observed}'. Use the unparameterized "
                    "'! CASSCF' method keyword and put the active-space dimensions in "
                    "a separate '%casscf' block as 'nel N' and 'norb M'. State averaging "
                    "is also configured in that block with mult, nroots, and optional "
                    "weights. This check does not certify the remaining ORCA runtime "
                    "syntax or scientific suitability."
                ),
                "job": job_number,
                "syntax_issue": {
                    "kind": "parameterized_casscf_simple_keyword",
                    "observed": observed,
                    "method_keyword": "CASSCF",
                    "active_space_fields": ["nel", "norb"],
                    "active_space_block": "%casscf ... end",
                    "remaining_boundary": (
                        "Other ORCA runtime syntax and scientific suitability remain "
                        "unchecked."
                    ),
                },
            }
    for job_text in _NEW_JOB_RE.split(stripped):
        seen_newgto: set[str] = set()
        for match in _NEW_GTO_RE.finditer(job_text):
            target = match.group("target").casefold()
            if target in seen_newgto:
                return {
                    "valid": False,
                    "preflight_status": "failed",
                    "reason": (
                        f"Duplicate NewGTO assignment for target {match.group('target')} in one ORCA job. "
                        "NewGTO defines the orbital basis; keep one assignment and use a NewAux... "
                        "keyword for an auxiliary fitting basis."
                    ),
                }
            seen_newgto.add(target)
    for job_number, raw_job_text in enumerate(_NEW_JOB_RE.split(stripped), start=1):
        _, structure_error = _scan_casscf_blocks(raw_job_text, job_number)
        if structure_error:
            return {
                "valid": False,
                "preflight_status": "failed",
                **structure_error,
            }
    spin_error = _validate_orca_spin_settings(stripped)
    if spin_error:
        return {
            "valid": False,
            "preflight_status": "failed",
            "reason": spin_error,
        }
    casscf_root_spaces = _casscf_root_spaces(stripped)
    casscf_input_facts = _casscf_input_facts(stripped)
    basis_block_facts = _basis_block_facts(stripped)
    xyzfile = _XYZFILE_RE.search(stripped)
    if xyzfile:
        charge = int(xyzfile.group("charge"))
        multiplicity = int(xyzfile.group("multiplicity"))
        name = xyzfile.group("name").strip().strip('"\'')
        if "/" in name or "\\" in name or name in {".", ".."}:
            basename = Path(name).name
            return {
                "valid": False,
                "preflight_status": "failed",
                "reason": "xyzfile must use the run-local sidecar filename, without a directory path.",
                "xyz_filename": basename,
            }
        if run_id:
            xyz_path = artifact_root(run_id, create=False) / "inputs" / name
            if not xyz_path.exists():
                return {"valid": False, "preflight_status": "failed", "reason": f"The referenced XYZ file is not present in this run workspace: inputs/{name}", "xyz_filename": name}
            try:
                electrons = validate_electron_multiplicity(xyz_path, charge, multiplicity)
            except ValueError as exc:
                return {"valid": False, "preflight_status": "failed", "reason": str(exc), "xyz_filename": name}
        else:
            electrons = None
        return {
            "valid": True,
            "preflight_status": "pending",
            "checks_passed": [
                "coordinate_reference",
                "electron_multiplicity_parity",
                "recognized_casscf_block_structure",
            ],
            "remaining_checks": ["ORCA syntax execution", "scientific suitability"],
            "coordinate_mode": "xyzfile",
            "xyz_filename": name,
            "charge": charge,
            "multiplicity": multiplicity,
            **({"electron_count": electrons} if electrons is not None else {}),
            **({"casscf_root_spaces": casscf_root_spaces} if casscf_root_spaces else {}),
            **({"casscf_input_facts": casscf_input_facts} if casscf_input_facts else {}),
            **({"basis_block_facts": basis_block_facts} if basis_block_facts else {}),
        }

    inline = _INLINE_XYZ_RE.search(stripped)
    if inline:
        if not stripped.rstrip().endswith("*"):
            return {"valid": False, "preflight_status": "failed", "reason": "Inline * xyz blocks must be terminated with a final * line."}
        charge = int(inline.group("charge"))
        multiplicity = int(inline.group("multiplicity"))
        coordinate_lines = []
        for line in stripped[inline.end() :].splitlines():
            if line.strip() == "*":
                break
            if line.strip():
                coordinate_lines.append(line)
        try:
            xyz_text = f"{len(coordinate_lines)}\ninline ORCA coordinates\n" + "\n".join(coordinate_lines) + "\n"
            electrons = xyz_text_electron_count(xyz_text, charge, label="inline coordinates")
            validate_electron_multiplicity_values(electrons, charge, multiplicity, label="inline coordinates")
        except ValueError as exc:
            return {"valid": False, "preflight_status": "failed", "reason": str(exc)}
        return {
            "valid": True,
            "preflight_status": "pending",
            "checks_passed": [
                "coordinate_block",
                "electron_multiplicity_parity",
                "recognized_casscf_block_structure",
            ],
            "remaining_checks": ["ORCA syntax execution", "scientific suitability"],
            "coordinate_mode": "inline_xyz",
            "charge": charge,
            "multiplicity": multiplicity,
            "electron_count": electrons,
            **({"casscf_root_spaces": casscf_root_spaces} if casscf_root_spaces else {}),
            **({"casscf_input_facts": casscf_input_facts} if casscf_input_facts else {}),
            **({"basis_block_facts": basis_block_facts} if basis_block_facts else {}),
        }

    return {
        "valid": False,
        "preflight_status": "failed",
        "reason": "ORCA input text must include either a '* xyzfile charge multiplicity filename.xyz' line or an inline '* xyz charge multiplicity' coordinate block.",
    }


def write_orca_input_artifact_tool(
    input_text: str,
    run_id: str = "",
    molecule: Optional[str] = None,
    relpath: Optional[str] = None,
    overwrite: bool = False,
) -> dict:
    """Write an LLM-authored ORCA input artifact after validation.

    The model/user is responsible for the scientific content of the ORCA input. This
    tool only validates, writes, and records the artifact in the run manifest. It
    reports observable element-level basis-block closure facts. For a CASSCF input it
    also reports starting-orbital and diagnostic-output facts; those facts do not
    establish active-orbital identity or scientific suitability.
    """

    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required before writing an ORCA input. Call create_orca_run first.")
    try:
        clean_rel = _safe_input_relpath(relpath, molecule)
    except ValueError as exc:
        append_event(run_id, {"tool": "write_orca_input_artifact", "status": "blocked", "reason": str(exc)})
        return result("blocked", str(exc), run_id=run_id)

    validation = _validate_orca_input_text(input_text=input_text, run_id=run_id)
    if not validation.get("valid"):
        status = "failed"
        append_event(run_id, {"tool": "write_orca_input_artifact", "status": status, "artifact": clean_rel, "validation": validation})
        compact = {
            "coordinate_mode": str(validation.get("coordinate_mode") or ""),
            "xyz_filename": str(validation.get("xyz_filename") or ""),
            "reason": str(validation.get("reason") or ""),
            "job": validation.get("job"),
            "open_block_stack": validation.get("open_block_stack"),
            "last_closed_block": validation.get("last_closed_block"),
            "end_closure_rule": validation.get("end_closure_rule"),
            "syntax_issue": validation.get("syntax_issue"),
        }
        compact = {k: v for k, v in compact.items() if v is not None and v != ""}
        return result(
            status,
            str(validation.get("reason") or "ORCA input artifact validation failed."),
            run_id=run_id,
            validation=compact,
        )

    target = artifact_root(run_id) / clean_rel
    previous_text = ""
    target_existed = target.exists()
    if target_existed:
        try:
            previous_text = target.read_text(encoding="utf-8", errors="replace")
        except Exception:
            previous_text = ""
    if target.exists() and not overwrite:
        append_event(run_id, {"tool": "write_orca_input_artifact", "status": "blocked", "artifact": clean_rel, "reason": "exists"})
        return result(
            "blocked",
            "An ORCA input artifact already exists at that relpath. Pass overwrite=true to replace it deliberately.",
            run_id=run_id,
            relpath=clean_rel,
        )

    new_text = input_text.strip() + "\n"
    write_registered_artifact(
        run_id,
        kind="orca_input",
        relpath=clean_rel,
        content=new_text,
        metadata={
            "molecule": molecule or "",
            "coordinate_mode": str(validation.get("coordinate_mode") or ""),
            "charge": validation.get("charge"),
            "multiplicity": validation.get("multiplicity"),
            "electron_count": validation.get("electron_count"),
            "preflight_status": validation.get("preflight_status"),
            **(
                {"casscf_root_spaces": validation["casscf_root_spaces"]}
                if validation.get("casscf_root_spaces")
                else {}
            ),
            **(
                {"casscf_input_facts": validation["casscf_input_facts"]}
                if validation.get("casscf_input_facts")
                else {}
            ),
            **(
                {"basis_block_facts": validation["basis_block_facts"]}
                if validation.get("basis_block_facts")
                else {}
            ),
        },
    )
    event_validation = {k: v for k, v in validation.items() if k != "normalized_input_text"}
    append_event(run_id, {"tool": "write_orca_input_artifact", "status": "completed", "artifact": clean_rel, "validation": event_validation})
    update_manifest(run_id, molecule=molecule, last_orca_input_artifact=clean_rel)
    summary = "Wrote the ORCA input after deterministic local checks; runtime syntax and scientific preflight remain pending."
    if validation.get("casscf_root_spaces"):
        state_requests: list[str] = []
        for space in list(validation["casscf_root_spaces"])[:4]:
            multiplicities = list(space.get("multiplicities") or [])
            roots = list(space.get("requested_roots") or [])
            maximum_roots = list(space.get("maximum_spin_free_roots") or [])
            if space.get("active_space_selector"):
                requested = ",".join(
                    f"{multiplicity}:{roots[index] if index < len(roots) else 'default'}"
                    for index, multiplicity in enumerate(multiplicities)
                )
                state_requests.append(
                    f"job {space.get('job')} {space.get('active_space_selector')} roots requested "
                    f"{requested}; effective nel/norb and root maxima require runtime output"
                )
                continue
            requested = ",".join(
                f"{multiplicity}:{roots[index] if index < len(roots) else 'default'}"
                f"/{maximum_roots[index] if index < len(maximum_roots) else 'unknown'}"
                for index, multiplicity in enumerate(multiplicities)
            )
            state_requests.append(f"job {space.get('job')} {requested}")
        if state_requests:
            summary += " CASSCF root-space observations: " + " | ".join(state_requests) + "."
    basis_block_facts = list(validation.get("basis_block_facts") or [])
    basis_closure_observations: list[str] = []
    for block in basis_block_facts[:4]:
        for declaration in list(block.get("unclosed_declarations") or [])[:4]:
            issue = declaration.get("issue")
            detail = (
                "before the next basis declaration"
                if issue == "next_declaration_before_end"
                else "before the basis block ended"
            )
            basis_closure_observations.append(
                f"job {block.get('job')} {declaration.get('keyword')} "
                f"{declaration.get('target')} (line {declaration.get('line')}) has no end {detail}"
            )
        if not block.get("block_closed"):
            basis_closure_observations.append(
                f"job {block.get('job')} %basis (line {block.get('line')}) has no separate closing end"
            )
    if basis_closure_observations:
        summary += (
            " Basis block closure observations: "
            + "; ".join(basis_closure_observations[:6])
            + "."
        )
    casscf_input_facts = list(validation.get("casscf_input_facts") or [])
    nested_lftcase = [
        (int(item["job"]), entry)
        for item in casscf_input_facts
        for entry in item.get("lftcase_entries") or []
        if entry.get("scope") != "%casscf"
    ][:4]
    if nested_lftcase:
        rendered = ", ".join(
            f"job {job} LFTCase {entry.get('value')} at {entry.get('scope')}"
            for job, entry in nested_lftcase
        )
        summary += f" LFTCase scope: {rendered}."
    ri_facts = [
        item
        for item in casscf_input_facts
        if item.get("casscf_ri")
    ]
    if ri_facts:
        rendered = ", ".join(
            f"job {item['job']} requested by {'/'.join(item['casscf_ri']['requested_by'])} "
            f"AuxJ={item['casscf_ri'].get('aux_j_sources') or []} "
            f"AuxC={item['casscf_ri'].get('aux_c_sources') or []}"
            for item in ri_facts[:4]
        )
        summary += f" CASSCF RI auxiliary-basis observations: {rendered}."
    nevpt2_ailft_observations: list[str] = []
    facts_by_job = {int(item["job"]): item for item in casscf_input_facts}
    for space in list(validation.get("casscf_root_spaces") or [])[:4]:
        if not space.get("nevpt2_ailft_requested"):
            continue
        multiplicities = list(space.get("multiplicities") or [])
        saturated = list(space.get("nevpt2_ailft_root_saturated") or [])
        saturation_text = ",".join(
            f"{multiplicity}:{str(saturated[index]).lower()}"
            if index < len(saturated) and saturated[index] is not None
            else f"{multiplicity}:unknown"
            for index, multiplicity in enumerate(multiplicities)
        )
        method_facts = facts_by_job.get(int(space.get("job") or 0), {})
        aux_c = (method_facts.get("nevpt2_ailft") or {}).get("aux_c_sources") or []
        nevpt2_ailft_observations.append(
            f"job {space.get('job')} saturated={saturation_text} AuxC={aux_c}"
        )
    if nevpt2_ailft_observations:
        summary += " NEVPT2+AILFT observations: " + " | ".join(nevpt2_ailft_observations) + "."
    if casscf_input_facts:
        orbital_facts = ", ".join(
            f"job {item['job']} MOREAD={str(bool(item.get('moread_keyword_present'))).lower()} "
            f"moinp={str(bool(item.get('moinp_reference_present'))).lower()} "
            f"NoIter={str(bool(item.get('noiter_keyword_present'))).lower()} "
            f"AILFT_SkipOrbOpt={str(bool(item.get('ailft_skip_orbital_optimization_true'))).lower()} "
            f"per-MO-population={str(bool(item.get('per_mo_composition_output_requested'))).lower()}"
            for item in casscf_input_facts[:4]
        )
        summary += f" CASSCF orbital-input observations: {orbital_facts}."
    return result(
        "completed",
        summary,
        run_id=run_id,
        artifacts=[artifact("orca_input", clean_rel, name=Path(clean_rel).name)],
        preflight_status=str(validation.get("preflight_status") or "pending"),
        charge=validation.get("charge"),
        multiplicity=validation.get("multiplicity"),
        electron_count=validation.get("electron_count"),
        **(
            {"casscf_root_spaces": validation["casscf_root_spaces"]}
            if validation.get("casscf_root_spaces")
            else {}
        ),
        **(
            {"casscf_input_facts": validation["casscf_input_facts"]}
            if validation.get("casscf_input_facts")
            else {}
        ),
        **(
            {"basis_block_facts": validation["basis_block_facts"]}
            if validation.get("basis_block_facts")
            else {}
        ),
    )
