"""
Tests for the orchestrator and workflow modules.
"""

import pytest

from config.team_config import ROLES, WORKFLOWS, TeamConfig
from orchestrator.team_orchestrator import TeamOrchestrator


class TestTeamOrchestrator:
    """Test the TeamOrchestrator class."""

    def test_initialization(self):
        """Test orchestrator creation with default config."""
        orchestrator = TeamOrchestrator()
        assert orchestrator.config is not None
        assert orchestrator.team == {}
        assert orchestrator.session_history == []

    def test_initialization_with_config(self):
        """Test orchestrator creation with custom config."""
        config = TeamConfig(
            active_roles=["architect", "developer"],
            default_workflow="handoff",
            max_rounds=5,
        )
        orchestrator = TeamOrchestrator(config=config)
        assert orchestrator.config.default_workflow == "handoff"
        assert orchestrator.config.max_rounds == 5

    def test_setup_team_all_roles(self):
        """Test setting up a complete team."""
        orchestrator = TeamOrchestrator()
        team = orchestrator.setup_team()
        assert len(team) == 6
        for key in ROLES:
            assert key in team

    def test_setup_team_subset(self):
        """Test setting up a partial team."""
        orchestrator = TeamOrchestrator()
        team = orchestrator.setup_team(
            roles=["product_owner", "developer"]
        )
        assert len(team) == 2
        assert "product_owner" in team
        assert "developer" in team
        assert "architect" not in team

    def test_get_agent(self):
        """Test retrieving an agent by role key."""
        orchestrator = TeamOrchestrator()
        orchestrator.setup_team(roles=["architect"])
        agent = orchestrator.get_agent("architect")
        assert agent is not None
        assert agent.role_key == "architect"

        agent = orchestrator.get_agent("nonexistent")
        assert agent is None

    def test_print_team_empty(self, capsys):
        """Test printing an empty team."""
        orchestrator = TeamOrchestrator()
        orchestrator.print_team()
        captured = capsys.readouterr()
        assert "No team members" in captured.out

    def test_print_team_populated(self, capsys):
        """Test printing a populated team."""
        orchestrator = TeamOrchestrator()
        orchestrator.setup_team(roles=["architect", "developer"])
        orchestrator.print_team()
        captured = capsys.readouterr()
        assert "Architect" in captured.out
        assert "Developer" in captured.out

    def test_get_summary_empty(self):
        """Test summary when no tasks have been run."""
        orchestrator = TeamOrchestrator()
        assert "No tasks" in orchestrator.get_summary()

    def test_run_invalid_workflow(self):
        """Test running with an invalid workflow name."""
        orchestrator = TeamOrchestrator()
        orchestrator.setup_team(roles=["architect"])

        with pytest.raises(ValueError, match="Unknown workflow"):
            import asyncio

            asyncio.run(
                orchestrator.run("test task", workflow="invalid_workflow")
            )

    def test_run_workflow_by_name_invalid(self):
        """Test running a nonexistent named workflow."""
        orchestrator = TeamOrchestrator()

        with pytest.raises(ValueError, match="Unknown workflow"):
            import asyncio

            asyncio.run(
                orchestrator.run_workflow_by_name(
                    "nonexistent", "test task"
                )
            )


class TestWorkflowConfigs:
    """Test workflow configurations are valid."""

    def test_all_workflow_roles_exist(self):
        """Verify all workflow stages reference defined roles."""
        for wf_key, wf in WORKFLOWS.items():
            for role in wf["roles"]:
                assert role in ROLES, (
                    f"Workflow '{wf_key}' references undefined role '{role}'"
                )

    def test_full_cycle_includes_all_roles(self):
        """Verify full_cycle workflow includes all 6 roles."""
        full_cycle = WORKFLOWS["full_cycle"]
        assert len(full_cycle["roles"]) == 6

    def test_workflow_stage_order(self):
        """Verify full_cycle has the correct stage order."""
        stages = WORKFLOWS["full_cycle"]["roles"]
        assert stages[0] == "product_owner"  # Requirements first
        assert stages[1] == "architect"  # Then design
        assert stages[-1] == "devops_engineer"  # Deployment last
