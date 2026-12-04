from __future__ import annotations

from orca_kg.extractors.base_llm_agent import BaseLLMGraphAgent


class ContentLLMAgent(BaseLLMGraphAgent):
    prompt_name = "content"
    agent_name = "content"
