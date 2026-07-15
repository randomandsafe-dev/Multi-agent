"""
DevOps Engineer Agent — CI/CD pipeline, IaC, deployment automation.
"""

from agents.base import SEAgent


class DevOpsEngineer(SEAgent):
    """Specialized agent for DevOps, CI/CD, and infrastructure."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="devops_engineer", model=model)

    async def design_ci_cd_pipeline(
        self,
        project_info: str,
        platform: str = "github_actions",
    ) -> str:
        """Design a CI/CD pipeline for a project.

        Args:
            project_info: Project details (language, framework, deployment target).
            platform: CI/CD platform (github_actions, gitlab_ci, azure_devops).

        Returns:
            Pipeline configuration and documentation.
        """
        task = f"""Design a CI/CD pipeline:

Project Info:
{project_info}

Platform: {platform}

Provide:
1. **Pipeline Architecture** — ASCII diagram of the pipeline stages
2. **Pipeline Configuration** — Complete YAML configuration
3. **Stages** —
   - Build & Compile
   - Lint & Static Analysis
   - Unit Tests
   - Integration Tests
   - Security Scan (SAST, dependency scanning)
   - Container Build & Push
   - Deployment (with strategy: blue-green/canary/rolling)
   - Smoke Tests
   - Monitoring Setup
4. **Environment Strategy** — Dev / Staging / Production
5. **Secret Management** — How to handle secrets securely
6. **Rollback Strategy** — Automated rollback conditions
7. **Notifications** — Slack/Teams/Email integration"""
        return await self.run(task)

    async def dockerize_application(
        self, app_description: str, language: str = "python"
    ) -> str:
        """Create Docker configuration for an application.

        Args:
            app_description: Application details.
            language: Programming language.

        Returns:
            Dockerfile and docker-compose configuration.
        """
        task = f"""Create Docker configuration:

Application:
{app_description}
Language: {language}

Provide:
1. **Dockerfile** — Multi-stage build, optimized layers, non-root user
2. **docker-compose.yml** — App + dependencies (DB, cache, etc.)
3. **.dockerignore** — Appropriate exclusions
4. **Build & Run Instructions** — Step-by-step commands
5. **Best Practices Applied** —
   - Layer caching optimization
   - Minimal base image
   - Health checks
   - Resource limits
   - Secrets handling"""
        return await self.run(task)

    async def create_infrastructure_code(
        self,
        architecture: str,
        iac_tool: str = "terraform",
        cloud: str = "aws",
    ) -> str:
        """Create Infrastructure as Code configuration.

        Args:
            architecture: Architecture description.
            iac_tool: IaC tool (terraform, pulumi, bicep).
            cloud: Cloud provider (aws, azure, gcp).

        Returns:
            IaC configuration files.
        """
        task = f"""Create Infrastructure as Code:

Architecture:
{architecture}

Tool: {iac_tool}
Cloud: {cloud}

Provide:
1. **Infrastructure Diagram** — ASCII representation
2. **Main Configuration** — Complete {iac_tool} configuration
3. **Network Design** — VPC, subnets, security groups
4. **Compute Resources** — With auto-scaling configuration
5. **Database Configuration** — With backup and HA setup
6. **Monitoring & Logging** — CloudWatch/Datadog/Prometheus setup
7. **Cost Estimates** — Approximate monthly costs
8. **Security** — IAM roles, least privilege, encryption at rest/transit"""
        return await self.run(task)

    async def setup_monitoring(
        self, stack_description: str
    ) -> str:
        """Design monitoring and observability setup.

        Args:
            stack_description: Tech stack and architecture description.

        Returns:
            Monitoring configuration.
        """
        task = f"""Design a monitoring and observability stack:

Stack:
{stack_description}

Provide:
1. **Observability Architecture** — Metrics, Logs, Traces (OpenTelemetry)
2. **Key Metrics** — RED (Rate, Errors, Duration) + Business KPIs
3. **Alerting Rules** — Thresholds and escalation policies
4. **Dashboard Design** — Key dashboards to create
5. **Log Aggregation** — Structure and retention policy
6. **SLO/SLI Definition** — Service Level Objectives
7. **Incident Response** — Runbook template and on-call rotation"""
        return await self.run(task)
