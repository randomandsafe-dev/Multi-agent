"""
Developer Agent — Code implementation, algorithm design, feature development.
"""

from agents.base import SEAgent


class Developer(SEAgent):
    """Specialized agent for software development and implementation."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="developer", model=model)

    async def implement_feature(
        self,
        specification: str,
        language: str = "python",
        framework: str = "",
    ) -> str:
        """Implement a feature based on specifications.

        Args:
            specification: Feature specification (user story + acceptance criteria).
            language: Target programming language.
            framework: Target framework (optional).

        Returns:
            Implementation code with tests.
        """
        task = f"""Implement the following feature specification:

Specification:
{specification}

Target: {language}{f' with {framework}' if framework else ''}

Please provide:
1. **Implementation Code** — Clean, production-quality code with:
   - Proper error handling
   - Type hints (if applicable)
   - Docstrings and comments
   - Input validation
   - Logging where appropriate
2. **Unit Tests** — pytest (or equivalent) tests covering:
   - Happy path
   - Edge cases
   - Error conditions
3. **Integration Notes** — Any integration considerations
4. **Usage Example** — How to use the implemented feature"""
        return await self.run(task)

    async def fix_bug(
        self, bug_description: str, code_context: str = ""
    ) -> str:
        """Fix a reported bug.

        Args:
            bug_description: Description of the bug.
            code_context: Relevant code context.

        Returns:
            Bug fix with explanation.
        """
        task = f"""Fix the following bug:

Bug Report:
{bug_description}

Code Context:
{code_context or 'Not provided - please describe the likely fix approach'}

Provide:
1. **Root Cause Analysis** — Why this bug occurs
2. **Fix Implementation** — The corrected code
3. **Regression Test** — Test to prevent this bug from recurring
4. **Impact Assessment** — What other areas might be affected"""
        return await self.run(task)

    async def refactor_code(
        self, code: str, goals: str = "improve readability and maintainability"
    ) -> str:
        """Refactor existing code.

        Args:
            code: The code to refactor.
            goals: Refactoring goals.

        Returns:
            Refactored code with explanation.
        """
        task = f"""Refactor the following code:

Goals: {goals}

Original Code:
```
{code}
```

Provide:
1. **Refactored Code** — Improved implementation
2. **Changes Summary** — What changed and why
3. **Before/After Comparison** — Key improvements
4. **Verification** — How to verify the refactor is safe"""
        return await self.run(task)

    async def generate_documentation(self, code: str) -> str:
        """Generate documentation for code.

        Args:
            code: Code to document.

        Returns:
            Generated documentation.
        """
        task = f"""Write comprehensive documentation for this code:

```
{code}
```

Include:
- Module/class overview
- Function/method documentation
- Parameters and return values
- Usage examples
- Any caveats or edge cases"""
        return await self.run(task)
