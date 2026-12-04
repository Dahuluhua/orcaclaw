from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from orca_kg.schemas import GraphNode
from orca_kg.utils import normalize_name

STRUCTURE_KINDS = {"Manual", "Chapter", "Section", "Chunk"}
SYNTAX_KINDS = {"SyntaxCommand", "SyntaxBlock", "SyntaxKeyword", "SyntaxOption", "SyntaxParameter", "SyntaxPattern", "SyntaxConstraint"}
TEMPLATE_KINDS = {"ExampleTemplate", "TemplateVariable", "UseCase"}
CONTENT_KINDS = {
    "Concept", "Module", "Platform", "Problem", "Solution", "Recommendation", "Warning",
    "EnvironmentVariable", "FileType", "WorkflowStep", "Program", "UseCase"
}

KNOWN_PLATFORMS = {"linux", "windows", "macos", "mac os", "unix", "wsl"}
ENV_VAR_HINTS = {"path", "orcadir", "xtbexe"}
PROGRAM_HINTS = {"avogadro", "avogadro 2", "chimerax", "seqcrow"}
MODULE_HINTS = {"orca", "xtb module", "orca graphical user interface (gui)", "gui"}
NOISY_CONCEPTS = {
    "with", "available", "new", "modified", "respective", "developed", "which", "note:", "warning:",
    "research groups", "worldwide network", "external developers and contributors"
}
CONTENT_SHOULD_NOT_BE_PLATFORM = {"academic use", "industry", "stanford university", "faccts gmbh", "max-planck-institut für kohlenforschung"}
SYNTAX_FALSE_FRIENDS = {"gui", "orca inputs", "orca output files", "avogadro 2", "chimerax", "seqcrow"}
STRUCTURAL_RELATIONS = {"HAS_CHAPTER", "HAS_SECTION", "HAS_CHUNK", "PART_OF", "HAS_EXAMPLE", "DOCUMENTS", "ILLUSTRATES", "RELATED_TO"}
INVALID_REL_TYPES = set()
SHELL_COMMANDS = {"orca", "mpirun", "tail", "rm", "orca_plot"}
BLOCK_TOKENS = {"*xyz", "* xyz", "*", "%pal", "%coords", "%sym"}
COMMAND_PREFIX = "!"
OPTION_PREFIX = "%"

ALLOWED_RELATIONS: dict[str, set[str]] = {
    "Section": {"HAS_CHUNK", "HAS_EXAMPLE", "MENTIONS_CONCEPT", "DOCUMENTS", "RELATED_TO", "SUPPORTED_ON", "WARNS_ABOUT", "RECOMMENDS"},
    "Chunk": {"PART_OF"},
    "Module": {"SUPPORTED_ON", "DEPENDS_ON", "REQUIRES_ENV", "PART_OF_WORKFLOW", "MENTIONS_CONCEPT", "DOCUMENTS", "USES_COMMAND"},
    "Program": {"SUPPORTED_ON", "SHOWS_CONCEPT", "ILLUSTRATES", "SUITABLE_FOR", "ALTERNATIVE_TO"},
    "Platform": {"SUPPORTED_ON", "REQUIRES_ENV"},
    "Concept": {"MENTIONS_CONCEPT", "DEPENDS_ON", "CAUSES", "SHOWS_CONCEPT", "PART_OF_WORKFLOW", "DOCUMENTS"},
    "Problem": {"CAUSES", "SOLVED_BY", "WARNS_ABOUT", "SHOWS_CONCEPT", "ILLUSTRATES"},
    "Solution": {"SOLVED_BY", "SHOWS_CONCEPT", "SUITABLE_FOR"},
    "Recommendation": {"RECOMMENDS", "SHOWS_CONCEPT", "SUITABLE_FOR", "ILLUSTRATES"},
    "Warning": {"WARNS_ABOUT", "SHOWS_CONCEPT", "ILLUSTRATES"},
    "EnvironmentVariable": {"REQUIRES_ENV", "DOCUMENTS", "SHOWS_CONCEPT", "USES_PARAMETER"},
    "FileType": {"SHOWS_CONCEPT", "SUITABLE_FOR", "USES_PARAMETER"},
    "WorkflowStep": {"PART_OF_WORKFLOW", "REQUIRES", "USES_COMMAND", "SHOWS_CONCEPT"},
    "ExampleTemplate": {"HAS_VARIABLE", "USES_COMMAND", "USES_OPTION", "USES_PARAMETER", "SHOWS_CONCEPT", "SUITABLE_FOR", "ILLUSTRATES"},
    "TemplateVariable": {"HAS_VARIABLE"},
    "UseCase": {"SUITABLE_FOR", "SHOWS_CONCEPT", "ILLUSTRATES"},
    "SyntaxCommand": {"HAS_OPTION", "TAKES_PARAMETER", "HAS_PATTERN", "REQUIRES", "CONFLICTS_WITH", "DOCUMENTS", "USES_COMMAND", "SHOWS_CONCEPT"},
    "SyntaxBlock": {"HAS_OPTION", "TAKES_PARAMETER", "HAS_PATTERN", "BELONGS_TO_BLOCK", "DOCUMENTS", "SHOWS_CONCEPT"},
    "SyntaxKeyword": {"HAS_OPTION", "TAKES_PARAMETER", "HAS_PATTERN", "BELONGS_TO_BLOCK", "DOCUMENTS", "SHOWS_CONCEPT"},
    "SyntaxOption": {"TAKES_PARAMETER", "BELONGS_TO_BLOCK", "REQUIRES", "CONFLICTS_WITH", "SHOWS_CONCEPT", "USES_OPTION"},
    "SyntaxParameter": {"SHOWS_CONCEPT", "USES_PARAMETER", "BELONGS_TO_BLOCK"},
    "SyntaxPattern": {"TAKES_PARAMETER", "HAS_PATTERN", "SHOWS_CONCEPT"},
}


def normalize_lower(name: str) -> str:
    return normalize_name(name).lower()


def is_placeholder(name: str) -> bool:
    n = normalize_name(name)
    return n.startswith("<") and n.endswith(">")


def is_file_like(name: str) -> bool:
    n = normalize_lower(name)
    return any(n.endswith(ext) for ext in (".inp", ".out", ".gbw", ".tmp", ".xyz", ".run", ".exe")) or n.startswith("*.")


def syntax_kind_priority(name: str) -> list[str]:
    n = normalize_lower(name)
    if n == "*":
        return ["DROP"]
    if n.startswith(COMMAND_PREFIX):
        return ["SyntaxCommand", "SyntaxKeyword", "SyntaxOption", "SyntaxParameter"]
    if n in BLOCK_TOKENS or n.startswith("*xyz") or n.startswith("* xyz"):
        return ["SyntaxBlock", "SyntaxKeyword", "SyntaxCommand"]
    if n.startswith(OPTION_PREFIX):
        if n in {"%pal", "%coords", "%sym"}:
            return ["SyntaxBlock", "SyntaxOption", "SyntaxKeyword", "SyntaxParameter"]
        return ["SyntaxOption", "SyntaxBlock", "SyntaxKeyword", "SyntaxParameter"]
    if n in SHELL_COMMANDS:
        return ["SyntaxCommand", "Program", "SyntaxKeyword"]
    return ["SyntaxKeyword", "SyntaxOption", "SyntaxParameter", "SyntaxCommand"]


def acceptable_multi_kind_set(kinds: set[str]) -> bool:
    allowed = {
        frozenset({"Module", "SyntaxCommand"}),
        frozenset({"Problem", "UseCase"}),
        frozenset({"Concept", "SyntaxParameter"}),
        frozenset({"TemplateVariable", "SyntaxParameter"}),
        frozenset({"FileType", "SyntaxParameter", "TemplateVariable"}),
        frozenset({"Program", "FileType"}),
        frozenset({"SyntaxOption", "SyntaxParameter"}),
        frozenset({"SyntaxKeyword", "SyntaxOption"}),
        frozenset({"SyntaxKeyword", "SyntaxCommand"}),
    }
    return frozenset(kinds) in allowed


@dataclass
class NodeDecision:
    keep: bool
    new_kind: str | None = None
    reason: str = ""


def guess_better_kind(node: GraphNode) -> NodeDecision:
    name = normalize_lower(node.name)
    kind = node.kind
    desc = normalize_lower(str(node.properties.get("description", "")))
    evidence = normalize_lower(str(node.properties.get("evidence", "")))
    combined = f"{name} {desc} {evidence}".strip()

    if kind == "Concept" and name in NOISY_CONCEPTS:
        return NodeDecision(keep=False, reason="noisy_concept")

    if kind == "Platform" and (name not in KNOWN_PLATFORMS or name in CONTENT_SHOULD_NOT_BE_PLATFORM):
        return NodeDecision(keep=True, new_kind="Concept", reason="platform_to_concept")

    if kind.startswith("Syntax") and name in SYNTAX_FALSE_FRIENDS:
        if name in PROGRAM_HINTS:
            return NodeDecision(keep=True, new_kind="Program", reason="syntax_to_program")
        return NodeDecision(keep=True, new_kind="Concept", reason="syntax_to_content")

    if kind == "SyntaxKeyword" and name in ENV_VAR_HINTS:
        return NodeDecision(keep=True, new_kind="EnvironmentVariable", reason="syntax_keyword_to_envvar")

    if kind == "Concept" and (name in ENV_VAR_HINTS or name.isupper()):
        return NodeDecision(keep=True, new_kind="EnvironmentVariable", reason="concept_to_envvar")

    if kind == "Concept" and name in PROGRAM_HINTS:
        return NodeDecision(keep=True, new_kind="Program", reason="concept_to_program")

    if kind == "Module" and name in PROGRAM_HINTS:
        return NodeDecision(keep=True, new_kind="Program", reason="module_to_program")

    if kind == "Concept" and name in MODULE_HINTS:
        return NodeDecision(keep=True, new_kind="Module", reason="concept_to_module")

    if kind == "Program" and any(token in combined for token in ("forum", "repository", "website", "portal", "registration required")):
        return NodeDecision(keep=True, new_kind="Concept", reason="program_to_resource_like_concept")

    if kind == "Program" and any(token in combined for token in ("version", "release")):
        return NodeDecision(keep=True, new_kind="Concept", reason="program_to_version_like_concept")

    # Only convert Program -> FileType for very explicit file/executable artifact names.
    explicit_file_program_names = {
        "xtb executable", "xtb binary", "gbw file", "tmp file", "input file", "output file"
    }
    if kind == "Program" and (is_file_like(name) or name in explicit_file_program_names):
        return NodeDecision(keep=True, new_kind="FileType", reason="program_to_filetype")

    if kind == "Concept" and (name.startswith("!") or name.startswith("%")):
        return NodeDecision(keep=False, reason="concept_duplicates_syntax")

    if kind == "ExampleTemplate":
        raw_example = str(node.properties.get("raw_example", "") or "")
        template = str(node.properties.get("template", "") or "")
        purpose = str(node.properties.get("purpose", "") or "")
        if not raw_example and not template and not purpose:
            return NodeDecision(keep=False, reason="empty_template")

    if kind == "Concept" and len(name) < 2:
        return NodeDecision(keep=False, reason="tiny_concept")

    return NodeDecision(keep=True)


def relation_allowed(start_kind: str, rel_type: str) -> bool:
    if rel_type in INVALID_REL_TYPES:
        return False
    # Be permissive. Relation validity is mainly judged by LLM extraction and later optional review.
    return True


def choose_canonical_node(nodes: Iterable[GraphNode]) -> GraphNode:
    nodes = list(nodes)
    priority = {
        "EnvironmentVariable": 100,
        "SyntaxCommand": 95,
        "SyntaxBlock": 94,
        "SyntaxOption": 93,
        "SyntaxParameter": 92,
        "SyntaxKeyword": 91,
        "Program": 88,
        "Module": 87,
        "Problem": 86,
        "Solution": 85,
        "Recommendation": 84,
        "Warning": 83,
        "FileType": 82,
        "UseCase": 81,
        "WorkflowStep": 80,
        "Concept": 70,
        "Platform": 65,
        "ExampleTemplate": 60,
        "TemplateVariable": 59,
    }
    return sorted(
        nodes,
        key=lambda n: (
            priority.get(n.kind, 0),
            1 if n.properties.get("description") else 0,
            1 if n.properties.get("evidence") else 0,
            len(str(n.properties.get("description", ""))),
        ),
        reverse=True,
    )[0]
