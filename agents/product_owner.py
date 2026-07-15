"""
Product Owner Agent — Requirements analysis, user stories, backlog management.
"""

from agents.base import SEAgent


class ProductOwner(SEAgent):
    """Specialized agent for product management and requirements analysis."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="product_owner", model=model)

    async def analyze_requirements(self, description: str) -> str:
        """Analyze a high-level requirement into detailed user stories.

        Args:
            description: A natural language description of what's needed.

        Returns:
            Structured user stories with acceptance criteria.
        """
        task = f"""Analyze the following requirement and produce a structured backlog:

Requirement:
{description}

Please provide:
1. **Epic Summary** — One sentence describing the overall goal
2. **User Stories** — At least 3-5 stories in "As a [role], I want [action], so that [value]" format
3. **Acceptance Criteria** — Gherkin scenarios (Given/When/Then) for each story
4. **Prioritization** — MoSCoW classification (Must/Should/Could/Won't have)
5. **MVP Scope** — What's the minimum viable product?
6. **Dependencies & Assumptions** — What do we need? What are we assuming?
7. **Success Metrics** — How do we measure success?"""
        return await self.run(task)

    async def write_user_story(
        self, feature: str, persona: str = "user"
    ) -> str:
        """Write a detailed user story for a specific feature.

        Args:
            feature: Feature description.
            persona: Target user persona.

        Returns:
            Detailed user story with acceptance criteria.
        """
        task = f"""Write a comprehensive user story for:

Feature: {feature}
Persona: {persona}

Include:
- User Story in standard format
- Detailed acceptance criteria (Gherkin)
- UI/UX considerations
- Edge cases to consider
- Technical notes for the development team"""
        return await self.run(task)

    async def prioritize_backlog(self, stories: str) -> str:
        """Prioritize a list of user stories.

        Args:
            stories: List of user stories to prioritize.

        Returns:
            Prioritized backlog with rationale.
        """
        task = f"""Prioritize the following backlog items using the RICE framework
(Reach, Impact, Confidence, Effort):

{stories}

For each item provide:
- RICE score breakdown
- Priority rank
- Rationale for the ranking"""
        return await self.run(task)
