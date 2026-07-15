"""
Base agent class wrapping Microsoft Agent Framework primitives.

Provides a unified interface for all specialized agents in the SE team.
"""

from __future__ import annotations

import asyncio
from typing import Any

from agent_framework import Agent, AgentSession
from agent_framework_openai import OpenAIChatCompletionClient
from config.team_config import AgentRole, ROLES, get_llm_config
from loguru import logger

from tools import TOOL_DEFINITIONS


class SEAgent:
    """Base Software Engineering Agent wrapping MAF.

    Each agent has:
    - A specialized role with a system prompt
    - Access to shared team tools (read/write/search/test files)
    - The ability to produce structured outputs
    - A conversation session for multi-turn interactions
    """

    def __init__(
        self,
        role_key: str,
        model: str | None = None,
        temperature: float | None = None,
    ) -> None:
        if role_key not in ROLES:
            raise ValueError(
                f"Unknown role '{role_key}'. Available: {list(ROLES.keys())}"
            )

        self.role_key = role_key
        self.role: AgentRole = ROLES[role_key]
        llm_config = get_llm_config()

        self.model = model or llm_config.model
        self.temperature = (
            temperature if temperature is not None else llm_config.temperature
        )

        # Build the chat client based on provider
        self.client = self._build_client(llm_config)

        # Create the MAF Agent
        self.agent = Agent(
            client=self.client,
            name=self.role.name,
            instructions=self.role.system_prompt,
            tools=TOOL_DEFINITIONS,
        )

        # Active session (created per conversation)
        self._session: AgentSession | None = None

    def _build_client(self, llm_config):
        """Build the appropriate chat client based on provider configuration."""
        if llm_config.provider == "azure_openai":
            return OpenAIChatCompletionClient(
                model=llm_config.model,
                api_key=llm_config.api_key,
                azure_endpoint=llm_config.endpoint,
                api_version="2024-10-21",
            )
        if llm_config.provider == "deepseek":
            return OpenAIChatCompletionClient(
                model=llm_config.model,
                api_key=llm_config.api_key,
                base_url=llm_config.endpoint or "https://api.deepseek.com/v1",
            )
        # Default: OpenAI
        return OpenAIChatCompletionClient(
            model=llm_config.model,
            api_key=llm_config.api_key,
            base_url="https://api.openai.com/v1",
        )

    async def run(self, task: str, context: str = "") -> str:
        """Execute a task and return the agent's response.

        Args:
            task: The specific task/question for this agent.
            context: Optional context from previous team members.

        Returns:
            The agent's response as a string.
        """
        prompt = self._build_prompt(task, context)
        logger.info(
            f"{self.role.icon} [{self.role.name}] Processing: {task[:80]}..."
        )

        try:
            response = await self.agent.run(prompt)
            result = self._extract_response(response)
            logger.info(
                f"{self.role.icon} [{self.role.name}] "
                f"Completed ({len(result)} chars)"
            )
            return result
        except Exception as e:
            error_msg = f"❌ [{self.role.name}] Error: {str(e)}"
            logger.error(error_msg)
            return error_msg

    async def chat(self, message: str) -> str:
        """Continue an existing conversation session.

        Args:
            message: The follow-up message.

        Returns:
            The agent's reply.
        """
        if self._session is None:
            self._session = self.agent.create_session()

        try:
            response = await self._session.send(message)
            return self._extract_response(response)
        except Exception as e:
            error_msg = f"❌ [{self.role.name}] Chat error: {str(e)}"
            logger.error(error_msg)
            return error_msg

    async def review(self, artifact: str, criteria: str = "") -> str:
        """Review an artifact (code, design doc, etc.) against criteria.

        Args:
            artifact: The artifact to review (code, design, test plan, etc.).
            criteria: Specific review criteria or focus areas.

        Returns:
            Review feedback.
        """
        prompt = f"""Review the following artifact against these criteria: {criteria or 'general quality standards'}

Artifact:
---
{artifact}
---

Provide your detailed review with specific, actionable feedback."""
        return await self.run(prompt)

    def _build_prompt(self, task: str, context: str = "") -> str:
        """Build the full prompt including context from previous stages."""
        parts = []
        if context:
            parts.append(
                f"## Context from Previous Team Members\n\n{context}\n\n---\n"
            )
        parts.append(f"## Your Task\n\n{task}")
        return "\n".join(parts)

    def _extract_response(self, response: Any) -> str:
        """Extract text from various MAF response types."""
        if isinstance(response, str):
            return response
        if hasattr(response, "content"):
            return str(response.content)
        if hasattr(response, "text"):
            return str(response.text)
        if hasattr(response, "messages"):
            # Extract last assistant message
            for msg in reversed(response.messages):
                if hasattr(msg, "content") and msg.role == "assistant":
                    return str(msg.content)
        return str(response)

    def create_session(self) -> None:
        """Initialize a new conversation session for multi-turn interactions."""
        self._session = self.agent.create_session()
        logger.debug(f"[{self.role.name}] New session created")

    def __repr__(self) -> str:
        return f"SEAgent({self.role.icon} {self.role.name})"


# ─── Agent Factory ────────────────────────────────────────────────────

def create_team(
    roles: list[str] | None = None,
    model: str | None = None,
) -> dict[str, SEAgent]:
    """Create a team of SE agents.

    Args:
        roles: List of role keys to include. None = all roles.
        model: Model override for all agents.

    Returns:
        Dictionary of role_key -> SEAgent.
    """
    if roles is None:
        roles = list(ROLES.keys())

    team = {}
    for key in roles:
        if key in ROLES:
            team[key] = SEAgent(role_key=key, model=model)
            logger.info(f"  ✅ {ROLES[key].icon} {ROLES[key].name} ready")

    return team
