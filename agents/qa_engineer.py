"""
QA Engineer Agent — Test strategy, test case design, quality assurance.
"""

from agents.base import SEAgent


class QAEngineer(SEAgent):
    """Specialized agent for quality assurance and testing."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="qa_engineer", model=model)

    async def create_test_strategy(
        self, requirements: str, architecture: str = ""
    ) -> str:
        """Create a comprehensive test strategy.

        Args:
            requirements: User stories and acceptance criteria.
            architecture: System architecture (optional).

        Returns:
            Test strategy document.
        """
        task = f"""Create a comprehensive test strategy:

Requirements:
{requirements}

Architecture:
{architecture or 'Not provided'}

Include:
1. **Testing Pyramid** — Unit / Integration / E2E breakdown with percentages
2. **Test Environments** — Required environments and configurations
3. **Test Data Strategy** — How to generate and manage test data
4. **Test Types** —
   - Functional testing
   - Integration testing
   - Performance testing
   - Security testing
   - Accessibility testing
   - Regression testing
5. **Test Automation** — Framework recommendations and coverage targets
6. **Risk-Based Testing** — High-risk areas and mitigation
7. **Quality Gates** — Criteria for promoting builds
8. **Metrics** — What to measure (coverage, defect density, MTTR, etc.)"""
        return await self.run(task)

    async def write_test_cases(
        self, feature: str, acceptance_criteria: str = ""
    ) -> str:
        """Write detailed test cases for a feature.

        Args:
            feature: Feature description or user story.
            acceptance_criteria: Gherkin acceptance criteria.

        Returns:
            Test cases with steps and expected results.
        """
        task = f"""Write comprehensive test cases for:

Feature: {feature}

Acceptance Criteria:
{acceptance_criteria or 'Not provided - derive from feature description'}

Provide test cases covering:
1. **Happy Path** — Normal expected usage
2. **Edge Cases** — Boundary values, empty inputs, max lengths
3. **Error Cases** — Invalid inputs, system failures, timeouts
4. **Security Cases** — Auth, authorization, input injection
5. **Performance Cases** — Load thresholds, response time expectations

For each test case:
- Test ID (TC-XXX)
- Category
- Preconditions
- Test Steps (numbered)
- Expected Results
- Test Data Required
- Priority (High/Medium/Low)
- Automation Feasibility (Easy/Moderate/Hard)"""
        return await self.run(task)

    async def generate_test_code(
        self,
        test_cases: str,
        framework: str = "pytest",
        language: str = "python",
    ) -> str:
        """Generate automated test code from test cases.

        Args:
            test_cases: Test case descriptions.
            framework: Test framework to use.
            language: Programming language.

        Returns:
            Executable test code.
        """
        task = f"""Generate automated test code:

Test Cases:
{test_cases}

Framework: {framework}
Language: {language}

Requirements:
- Use fixtures/conftest for shared setup
- Parametrize tests where appropriate
- Include proper assertions with meaningful messages
- Add docstrings explaining what each test verifies
- Include setup and teardown logic
- Mock external dependencies appropriately
- Follow AAA pattern (Arrange, Act, Assert)"""
        return await self.run(task)

    async def analyze_test_coverage(self, test_results: str) -> str:
        """Analyze test results and suggest coverage improvements.

        Args:
            test_results: Test execution output or coverage report.

        Returns:
            Coverage analysis and recommendations.
        """
        task = f"""Analyze these test results and identify coverage gaps:

{test_results}

Provide:
1. **Coverage Summary** — What's covered well, what's missing
2. **Risk Areas** — Untested critical paths
3. **Additional Tests Needed** — Specific test cases to add
4. **Test Quality Assessment** — Are existing tests valuable?
5. **Recommendations** — Prioritized list of testing improvements"""
        return await self.run(task)
