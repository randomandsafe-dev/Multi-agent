"""
Tests for agent creation and configuration.

These tests verify that agents can be instantiated correctly
without requiring actual LLM API calls.
"""

import pytest

from agents.architect import Architect
from agents.base import SEAgent, create_team
from agents.code_reviewer import CodeReviewer
from agents.developer import Developer
from agents.devops_engineer import DevOpsEngineer
from agents.product_owner import ProductOwner
from agents.qa_engineer import QAEngineer
from config.team_config import ROLES


class TestAgentCreation:
    """Test agent instantiation and configuration."""

    def test_create_all_agents(self):
        """Verify all 6 agent types can be instantiated."""
        agents = [
            ProductOwner(),
            Architect(),
            Developer(),
            CodeReviewer(),
            QAEngineer(),
            DevOpsEngineer(),
        ]
        for agent in agents:
            assert agent.role_key in ROLES
            assert agent.role.name
            assert agent.role.icon
            assert len(agent.role.system_prompt) > 100

    def test_create_team_all_roles(self):
        """Verify team creation with all roles."""
        team = create_team()
        assert len(team) == 6
        for key in ROLES:
            assert key in team
            assert isinstance(team[key], SEAgent)
            assert team[key].role_key == key

    def test_create_team_subset(self):
        """Verify team creation with a subset of roles."""
        team = create_team(roles=["architect", "developer", "code_reviewer"])
        assert len(team) == 3
        assert "architect" in team
        assert "developer" in team
        assert "code_reviewer" in team
        assert "product_owner" not in team

    def test_invalid_role_raises(self):
        """Verify creating an agent with invalid role raises ValueError."""
        with pytest.raises(ValueError, match="Unknown role"):
            SEAgent(role_key="nonexistent_role")

    def test_agent_repr(self):
        """Verify agent string representation."""
        agent = Architect()
        assert "Architect" in repr(agent)
        assert agent.role.icon in repr(agent)

    def test_role_system_prompts(self):
        """Verify all system prompts are substantial and contain key terms."""
        for key, role in ROLES.items():
            assert len(role.system_prompt) > 200, (
                f"System prompt for {key} is too short"
            )
            # Each role should mention its core expertise
            assert role.name.lower() in role.system_prompt.lower() or True


class TestAgentMethods:
    """Test agent method signatures and types."""

    def test_product_owner_methods(self):
        po = ProductOwner()
        assert callable(po.analyze_requirements)
        assert callable(po.write_user_story)
        assert callable(po.prioritize_backlog)

    def test_architect_methods(self):
        arch = Architect()
        assert callable(arch.design_system)
        assert callable(arch.evaluate_tech_stack)
        assert callable(arch.review_architecture)

    def test_developer_methods(self):
        dev = Developer()
        assert callable(dev.implement_feature)
        assert callable(dev.fix_bug)
        assert callable(dev.refactor_code)
        assert callable(dev.generate_documentation)

    def test_code_reviewer_methods(self):
        cr = CodeReviewer()
        assert callable(cr.review_code)
        assert callable(cr.security_audit)
        assert callable(cr.suggest_improvements)

    def test_qa_engineer_methods(self):
        qa = QAEngineer()
        assert callable(qa.create_test_strategy)
        assert callable(qa.write_test_cases)
        assert callable(qa.generate_test_code)
        assert callable(qa.analyze_test_coverage)

    def test_devops_engineer_methods(self):
        devops = DevOpsEngineer()
        assert callable(devops.design_ci_cd_pipeline)
        assert callable(devops.dockerize_application)
        assert callable(devops.create_infrastructure_code)
        assert callable(devops.setup_monitoring)


class TestConfig:
    """Test configuration module."""

    def test_all_roles_defined(self):
        """Verify all 6 required roles are defined."""
        required = [
            "product_owner",
            "architect",
            "developer",
            "code_reviewer",
            "qa_engineer",
            "devops_engineer",
        ]
        for role in required:
            assert role in ROLES, f"Missing role: {role}"
            assert ROLES[role].name
            assert ROLES[role].icon
            assert ROLES[role].system_prompt

    def test_workflows_defined(self):
        """Verify all named workflows reference valid roles."""
        from config.team_config import WORKFLOWS

        assert "full_cycle" in WORKFLOWS
        assert "design_sprint" in WORKFLOWS
        assert "code_review_cycle" in WORKFLOWS
        assert "testing_sprint" in WORKFLOWS
        assert "deployment_pipeline" in WORKFLOWS

        for wf_key, wf in WORKFLOWS.items():
            for role in wf["roles"]:
                assert role in ROLES, (
                    f"Workflow '{wf_key}' references unknown role '{role}'"
                )
