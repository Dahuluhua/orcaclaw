from __future__ import annotations

from orca_kg.extractors.base_llm_agent import BaseLLMGraphAgent


class TemplateLLMAgent(BaseLLMGraphAgent):
    prompt_name = "template"
    agent_name = "template"
