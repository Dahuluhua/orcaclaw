from __future__ import annotations

from orca_kg.extractors.base_llm_agent import BaseLLMGraphAgent


class SyntaxLLMAgent(BaseLLMGraphAgent):
    prompt_name = "syntax"
    agent_name = "syntax"
