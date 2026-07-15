"""
Team Orchestrator — The central coordinator for the multi-agent SE team.

Provides a high-level API for:
- Creating and managing agent teams
- Running different workflow patterns
- Handling team communication and state
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from loguru import logger

from agents.architect import Architect
from agents.base import SEAgent, create_team
from agents.code_reviewer import CodeReviewer
from agents.developer import Developer
from agents.devops_engineer import DevOpsEngineer
from agents.product_owner import ProductOwner
from agents.qa_engineer import QAEngineer
from config.team_config import ROLES, WORKFLOWS, TeamConfig
from orchestrator.workflows import (
    group_chat_workflow,
    handoff_workflow,
    sequential_workflow,
)


class TeamOrchestrator:
    """Orchestrates a multi-agent software engineering team.

    Usage:
        orchestrator = TeamOrchestrator()
        orchestrator.setup_team(roles=["product_owner", "architect", "developer"])
        result = await orchestrator.run("Build a REST API for a todo app")
    """

    def __init__(self, config: TeamConfig | None = None) -> None:
        self.config = config or TeamConfig()
        self.team: dict[str, SEAgent] = {}
        self.session_history: list[dict[str, Any]] = []
        self._output_dir = Path("team_outputs")
        self._output_dir.mkdir(exist_ok=True)

        logger.info("🎯 Team Orchestrator initialized")

    def setup_team(
        self,
        roles: list[str] | None = None,
        model: str | None = None,
    ) -> dict[str, SEAgent]:
        """Initialize the agent team.

        Args:
            roles: List of role keys. None = all roles.
            model: Model override.

        Returns:
            The created team.
        """
        roles = roles or self.config.active_roles
        logger.info(
            f"👥 Setting up team with {len(roles)} members: "
            f"{', '.join(ROLES[r].icon + ' ' + ROLES[r].name for r in roles if r in ROLES)}"
        )

        self.team = create_team(roles=roles, model=model)
        return self.team

    def get_agent(self, role_key: str) -> SEAgent | None:
        """Get a specific agent by role key.

        Args:
            role_key: The role identifier (e.g., 'developer').

        Returns:
            The agent or None if not in the team.
        """
        return self.team.get(role_key)

    async def run(
        self,
        task: str,
        workflow: str = "sequential",
        stages: list[str] | None = None,
    ) -> dict[str, Any]:
        """Run a task through the team using the specified workflow.

        Args:
            task: The task description or requirement.
            workflow: Workflow pattern ('sequential', 'handoff', 'group_chat').
            stages: Ordered stages for sequential workflow.

        Returns:
            Results from the workflow execution.
        """
        if not self.team:
            self.setup_team()

        logger.info(f"🚀 Running task with '{workflow}' workflow")
        logger.info(f"📝 Task: {task[:120]}...")

        start_time = datetime.now()

        if workflow == "sequential":
            result = await sequential_workflow(task, self.team, stages)
        elif workflow == "handoff":
            result = await handoff_workflow(task, self.team)
        elif workflow == "group_chat":
            result = await group_chat_workflow(task, self.team)
        else:
            raise ValueError(
                f"Unknown workflow: {workflow}. "
                f"Available: sequential, handoff, group_chat"
            )

        elapsed = (datetime.now() - start_time).total_seconds()

        # Record session
        session_record = {
            "timestamp": start_time.isoformat(),
            "task": task,
            "workflow": workflow,
            "elapsed_seconds": elapsed,
            "results": result,
        }
        self.session_history.append(session_record)

        # Save output
        self._save_output(task, workflow, result, elapsed)

        logger.info(f"✅ Workflow complete in {elapsed:.1f}s")
        return result

    async def run_workflow_by_name(
        self, workflow_name: str, task: str
    ) -> dict[str, Any]:
        """Run a named workflow from the WORKFLOWS config.

        Args:
            workflow_name: Key from WORKFLOWS dict (e.g., 'full_cycle', 'design_sprint').
            task: Task description.

        Returns:
            Workflow results.
        """
        if workflow_name not in WORKFLOWS:
            available = list(WORKFLOWS.keys())
            raise ValueError(
                f"Unknown workflow '{workflow_name}'. Available: {available}"
            )

        wf_config = WORKFLOWS[workflow_name]
        logger.info(f"📋 Running named workflow: {wf_config['name']}")

        # Ensure required roles are in team
        required_roles = wf_config["roles"]
        for role in required_roles:
            if role not in self.team:
                self.team[role] = SEAgent(role_key=role)

        return await self.run(task, workflow="sequential", stages=required_roles)

    async def chat_with_agent(
        self, role_key: str, message: str
    ) -> str:
        """Have a direct conversation with a specific agent.

        Args:
            role_key: The agent's role.
            message: Your message.

        Returns:
            Agent's response.
        """
        agent = self.team.get(role_key)
        if agent is None:
            agent = SEAgent(role_key=role_key)
            self.team[role_key] = agent

        return await agent.chat(message)

    async def review_artifact(
        self,
        artifact: str,
        reviewers: list[str] | None = None,
    ) -> dict[str, str]:
        """Send an artifact for review by multiple team members.

        Args:
            artifact: Code, design, or document to review.
            reviewers: List of role keys to review. Default: code_reviewer + architect.

        Returns:
            Dictionary of reviewer -> feedback.
        """
        if reviewers is None:
            reviewers = ["code_reviewer", "architect"]

        results = {}
        for role_key in reviewers:
            agent = self.team.get(role_key)
            if agent is None:
                agent = SEAgent(role_key=role_key)
                self.team[role_key] = agent

            results[role_key] = await agent.review(
                artifact, criteria=f"Review as {ROLES[role_key].name}"
            )

        return results

    def print_team(self) -> None:
        """Display the current team composition."""
        if not self.team:
            print("📭 No team members configured. Run setup_team() first.")
            return

        print("\n" + "=" * 50)
        print("🎯 SOFTWARE ENGINEERING TEAM")
        print("=" * 50)
        for key, agent in self.team.items():
            print(f"  {agent.role.icon} {agent.role.name}")
            print(f"     Model: {agent.model}")
            print(f"     {agent.role.description}")
            print()
        print("=" * 50)

    def get_summary(self) -> str:
        """Get a summary of the current session.

        Returns:
            Session summary string.
        """
        if not self.session_history:
            return "No tasks have been run yet."

        lines = [f"📊 Session Summary: {len(self.session_history)} task(s)"]
        for i, session in enumerate(self.session_history, 1):
            lines.append(
                f"  {i}. [{session['workflow']}] {session['task'][:80]}..."
                f" ({session['elapsed_seconds']:.1f}s)"
            )
        return "\n".join(lines)

    def _save_output(
        self,
        task: str,
        workflow: str,
        result: dict[str, Any],
        elapsed: float,
    ) -> None:
        """Save workflow output to disk."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = "".join(c if c.isalnum() else "_" for c in task[:30])
        filename = f"{timestamp}_{workflow}_{safe_name}.json"

        output = {
            "task": task,
            "workflow": workflow,
            "elapsed_seconds": elapsed,
            "timestamp": datetime.now().isoformat(),
            "results": result,
        }

        filepath = self._output_dir / filename
        filepath.write_text(
            json.dumps(output, indent=2, ensure_ascii=False, default=str),
            encoding="utf-8",
        )
        logger.debug(f"  💾 Output saved: {filepath}")
