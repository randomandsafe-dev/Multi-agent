"""
Architect Agent — System design, technology selection, architectural decisions.
"""

from agents.base import SEAgent


class Architect(SEAgent):
    """Specialized agent for software architecture and system design."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="architect", model=model)

    async def design_system(self, requirements: str) -> str:
        """Design a system architecture from requirements.

        Args:
            requirements: User stories and requirements from Product Owner.

        Returns:
            Architecture design document.
        """
        task = f"""Design a complete system architecture based on these requirements:

{requirements}

Provide:
1. **Architecture Overview** — ASCII diagram of the system
2. **Architecture Style** — Monolith, Microservices, Event-Driven, etc. with rationale
3. **Component Design** — Each component with its responsibility
4. **Data Flow** — How data moves through the system
5. **API Design** — Key endpoints/contracts (REST/GraphQL/gRPC)
6. **Data Model** — Core entities and relationships
7. **Technology Stack** — Recommended technologies with version and rationale
8. **Non-Functional Requirements** — Scalability, security, reliability strategy
9. **Trade-offs & Risks** — What we're trading off and how to mitigate"""
        return await self.run(task)

    async def evaluate_tech_stack(self, options: str, constraints: str = "") -> str:
        """Evaluate and recommend a technology stack.

        Args:
            options: Tech options to evaluate.
            constraints: Project constraints (budget, team skills, timeline).

        Returns:
            Technology recommendation with trade-off analysis.
        """
        task = f"""Evaluate the following technology options:

Options:
{options}

Constraints:
{constraints or 'Standard startup/enterprise context'}

For each option provide:
- Pros and Cons
- Learning curve assessment
- Community and ecosystem health
- Performance characteristics
- Cost estimation
- Recommendation with confidence level"""
        return await self.run(task)

    async def review_architecture(
        self, design: str, requirements: str = ""
    ) -> str:
        """Review an existing architecture design.

        Args:
            design: The architecture design to review.
            requirements: Original requirements for comparison.

        Returns:
            Architecture review with findings.
        """
        task = f"""Review the following architecture design:

{design}

Original Requirements:
{requirements or 'Not provided'}

Evaluate against:
- SOLID principles
- Design patterns appropriateness
- Scalability and fault tolerance
- Security considerations
- Cost efficiency
- Operational complexity
- Alignment with requirements

Provide specific recommendations for improvement."""
        return await self.run(task)
