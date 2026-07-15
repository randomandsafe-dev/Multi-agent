"""
Code Reviewer Agent — Code quality, bug detection, best practices enforcement.
"""

from agents.base import SEAgent


class CodeReviewer(SEAgent):
    """Specialized agent for code review and quality assurance."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="code_reviewer", model=model)

    async def review_code(
        self,
        code: str,
        focus_areas: str = "all",
        context: str = "",
    ) -> str:
        """Perform a comprehensive code review.

        Args:
            code: The code to review.
            focus_areas: Comma-separated focus areas (security, performance, readability, etc.).
            context: Additional context (feature requirements, design decisions).

        Returns:
            Detailed code review with findings and recommendations.
        """
        task = f"""Perform a thorough code review:

Focus Areas: {focus_areas}

Context:
{context or 'No additional context provided'}

Code to Review:
```
{code}
```

Please review across these dimensions:
1. **🔴 Correctness** — Logic errors, off-by-one, null handling, race conditions
2. **🔒 Security** — Injection risks, hardcoded secrets, input validation, auth bypass
3. **⚡ Performance** — Algorithmic complexity, N+1 queries, memory usage, unnecessary allocations
4. **📖 Readability** — Naming, structure, comments, code style consistency
5. **🧪 Testability** — Can this be tested easily? Are edge cases handled?
6. **🔧 Maintainability** — Coupling, cohesion, SOLID, DRY, design patterns

For each finding:
- Severity: 🔴 Critical / 🟡 Warning / 🔵 Suggestion
- Location: File and line reference
- Issue description
- Concrete fix with code example
- Why it matters

End with:
- **Overall Score** (1-10)
- **Summary** of key issues
- **Action Items** prioritized"""
        return await self.run(task)

    async def security_audit(self, code: str) -> str:
        """Perform a focused security audit.

        Args:
            code: Code to audit for security vulnerabilities.

        Returns:
            Security audit report.
        """
        task = f"""Perform a security-focused audit of this code:

```
{code}
```

Check against OWASP Top 10:
1. Broken Access Control
2. Cryptographic Failures
3. Injection (SQL, NoSQL, Command, LDAP)
4. Insecure Design
5. Security Misconfiguration
6. Vulnerable and Outdated Components
7. Identification and Authentication Failures
8. Software and Data Integrity Failures
9. Security Logging and Monitoring Failures
10. Server-Side Request Forgery (SSRF)

For each finding:
- Vulnerability classification
- Severity level (CVSS-style: Critical/High/Medium/Low)
- Exploitation scenario
- Remediation code
- Prevention strategy"""
        return await self.run(task)

    async def suggest_improvements(self, code: str) -> str:
        """Suggest improvements for code quality.

        Args:
            code: Code to improve.

        Returns:
            Improvement suggestions.
        """
        task = f"""Review this code and suggest concrete improvements:

```
{code}
```

Focus on:
1. Simplification — Can this be made simpler?
2. Reusability — Can parts be extracted for reuse?
3. Modern patterns — Are there more modern approaches?
4. Error handling — Is error handling robust and user-friendly?
5. Performance — Any obvious bottlenecks?

Provide specific "before → after" examples for each suggestion."""
        return await self.run(task)
