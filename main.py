#!/usr/bin/env python3
"""
Multi-Agent Software Engineering Team — CLI Entry Point

A complete virtual software engineering team powered by Microsoft Agent Framework.

Usage:
    # Run a full development cycle
    python main.py run "Build a user authentication system"

    # Run a specific workflow
    python main.py run "Design a REST API" --workflow design_sprint

    # Interactive mode — chat with individual agents
    python main.py chat --agent architect

    # Review code
    python main.py review --file path/to/code.py

    # List team members
    python main.py team

Examples:
    python main.py run "Create a todo app with FastAPI and PostgreSQL"
    python main.py run "Design a microservices architecture for an e-commerce platform"
    python main.py chat --agent developer
    python main.py review --file src/main.py --reviewers code_reviewer,architect
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

import typer
from loguru import logger
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table

from config.team_config import ROLES, WORKFLOWS, TeamConfig, get_llm_config
from orchestrator.team_orchestrator import TeamOrchestrator

# ─── App Setup ───────────────────────────────────────────────────────

app = typer.Typer(
    name="se-team",
    help="Multi-Agent Software Engineering Team CLI",
    add_completion=False,
)

console = Console()
orchestrator = TeamOrchestrator()

# Configure logger
logger.remove()
logger.add(
    sys.stderr,
    level="INFO",
    format="<level>{level: <8}</level> | <level>{message}</level>",
    colorize=True,
)


# ─── Helper Functions ─────────────────────────────────────────────────

def _display_team_table() -> None:
    """Display team composition in a rich table."""
    table = Table(title="🎯 Software Engineering Team")
    table.add_column("Role", style="cyan")
    table.add_column("Icon", style="bold")
    table.add_column("Description", style="green")
    table.add_column("Status", style="yellow")

    for key, role in ROLES.items():
        status = "✅ Active" if key in orchestrator.team else "⏸️  Inactive"
        table.add_row(role.name, role.icon, role.description, status)

    console.print(table)


def _display_workflows_table() -> None:
    """Display available workflows."""
    table = Table(title="📋 Available Workflows")
    table.add_column("Key", style="cyan")
    table.add_column("Name", style="bold")
    table.add_column("Description", style="green")
    table.add_column("Team Size", style="yellow")

    for key, wf in WORKFLOWS.items():
        table.add_row(key, wf["name"], wf["description"], str(len(wf["roles"])))

    console.print(table)


def _display_result(result: dict, workflow: str) -> None:
    """Display workflow results nicely."""
    if workflow == "group_chat":
        console.print(Panel.fit("💬 Group Chat Results", style="bold blue"))
        if "final_synthesis" in result:
            console.print(Markdown(result["final_synthesis"]))
    else:
        for stage, output in result.items():
            role_info = ROLES.get(stage)
            icon = role_info.icon if role_info else "📄"
            name = role_info.name if role_info else stage

            console.print(
                Panel.fit(
                    Markdown(output[:2000]),
                    title=f"{icon} {name}",
                    border_style="blue",
                )
            )

            if len(output) > 2000:
                console.print(
                    f"  [dim](Output truncated: {len(output)} total chars)[/dim]"
                )


# ─── Commands ─────────────────────────────────────────────────────────


@app.command()
def run(
    task: str = typer.Argument(..., help="The task or requirement to process"),
    workflow: str = typer.Option(
        "sequential",
        "--workflow",
        "-w",
        help="Workflow pattern or named workflow key",
    ),
    roles: str = typer.Option(
        None,
        "--roles",
        "-r",
        help="Comma-separated role keys (e.g., 'architect,developer')",
    ),
    model: str = typer.Option(
        None,
        "--model",
        "-m",
        help="Model override for all agents",
    ),
    output: str = typer.Option(
        None,
        "--output",
        "-o",
        help="Save full output to file",
    ),
) -> None:
    """Run a task through the multi-agent team."""
    console.print(
        Panel.fit(f"🚀 Task: {task}", title="SE Team", border_style="green")
    )

    # Setup team
    active_roles = roles.split(",") if roles else None
    orchestrator.setup_team(roles=active_roles, model=model)
    _display_team_table()

    # Run workflow
    async def _run():
        # Check if it's a named workflow
        if workflow in WORKFLOWS:
            return await orchestrator.run_workflow_by_name(workflow, task)
        return await orchestrator.run(task, workflow=workflow)

    result = asyncio.run(_run())

    # Display results
    _display_result(result, workflow)

    # Save to file if requested
    if output:
        import json

        Path(output).write_text(
            json.dumps(result, indent=2, ensure_ascii=False, default=str),
            encoding="utf-8",
        )
        console.print(f"\n💾 Full output saved to: [bold]{output}[/bold]")

    # Show summary
    console.print(f"\n{orchestrator.get_summary()}")


@app.command()
def chat(
    agent: str = typer.Option(
        "architect",
        "--agent",
        "-a",
        help="Agent role to chat with",
    ),
    message: str = typer.Option(
        None,
        "--message",
        "-m",
        help="One-shot message (skip interactive mode)",
    ),
    model: str = typer.Option(
        None,
        "--model",
        help="Model override",
    ),
) -> None:
    """Chat directly with a specific team member."""
    if agent not in ROLES:
        console.print(f"❌ Unknown role: {agent}")
        console.print(f"Available: {', '.join(ROLES.keys())}")
        raise typer.Exit(1)

    role = ROLES[agent]
    console.print(
        Panel.fit(
            f"Chatting with {role.icon} [bold]{role.name}[/bold]\n"
            f"{role.description}",
            title="Direct Chat",
        )
    )

    # Setup single agent
    from agents.base import SEAgent

    se_agent = SEAgent(role_key=agent, model=model)

    if message:
        # One-shot mode
        console.print(f"\n[bold]You:[/bold] {message}\n")
        response = asyncio.run(se_agent.run(message))
        console.print(Panel.fit(Markdown(response), title=f"{role.icon} {role.name}"))
    else:
        # Interactive mode
        console.print("\n[dim]Type 'exit' to end the conversation.[/dim]\n")
        se_agent.create_session()

        while True:
            try:
                user_input = input("You: ").strip()
                if user_input.lower() in ("exit", "quit", "q"):
                    console.print("[dim]Chat ended.[/dim]")
                    break
                if not user_input:
                    continue

                response = asyncio.run(se_agent.chat(user_input))
                console.print(f"\n{role.icon} [bold]{role.name}:[/bold]")
                console.print(Markdown(response))
                console.print()
            except (KeyboardInterrupt, EOFError):
                console.print("\n[dim]Chat ended.[/dim]")
                break


@app.command()
def review(
    file: str = typer.Option(
        None,
        "--file",
        "-f",
        help="Path to file to review",
    ),
    code: str = typer.Option(
        None,
        "--code",
        "-c",
        help="Code snippet to review (inline)",
    ),
    reviewers: str = typer.Option(
        "code_reviewer,architect",
        "--reviewers",
        "-r",
        help="Comma-separated role keys for reviewers",
    ),
    focus: str = typer.Option(
        "all",
        "--focus",
        help="Review focus areas (security, performance, readability, etc.)",
    ),
    model: str = typer.Option(
        None,
        "--model",
        "-m",
        help="Model override",
    ),
) -> None:
    """Review code or an artifact with the team."""
    # Get the artifact to review
    if file:
        path = Path(file)
        if not path.exists():
            console.print(f"❌ File not found: {file}")
            raise typer.Exit(1)
        artifact = path.read_text(encoding="utf-8")
        console.print(f"📄 Reviewing file: [bold]{file}[/bold] ({len(artifact)} chars)")
    elif code:
        artifact = code
        console.print(f"📝 Reviewing inline code ({len(code)} chars)")
    else:
        console.print("❌ Please provide --file or --code")
        raise typer.Exit(1)

    # Setup reviewers
    reviewer_list = [r.strip() for r in reviewers.split(",")]
    orchestrator.setup_team(roles=reviewer_list, model=model)

    _display_team_table()

    # Run reviews
    console.print(f"\n🔍 Reviewing with: {', '.join(reviewer_list)}")
    console.print(f"🎯 Focus: {focus}\n")

    async def _review():
        results = {}
        for role_key in reviewer_list:
            if role_key in orchestrator.team:
                agent = orchestrator.team[role_key]
                console.print(
                    f"  ⏳ {ROLES[role_key].icon} {ROLES[role_key].name} reviewing..."
                )
                results[role_key] = await agent.review(
                    artifact, criteria=f"Focus on: {focus}"
                )
        return results

    reviews = asyncio.run(_review())

    # Display results
    for role_key, feedback in reviews.items():
        role = ROLES.get(role_key)
        icon = role.icon if role else "📄"
        name = role.name if role else role_key
        console.print(
            Panel.fit(
                Markdown(feedback),
                title=f"{icon} {name} — Review",
                border_style="yellow",
            )
        )


@app.command()
def team(
    roles: str = typer.Option(
        None,
        "--roles",
        "-r",
        help="Comma-separated role keys to activate",
    ),
    model: str = typer.Option(
        None,
        "--model",
        "-m",
        help="Model override",
    ),
) -> None:
    """Display or configure the team."""
    if roles:
        role_list = [r.strip() for r in roles.split(",")]
        orchestrator.setup_team(roles=role_list, model=model)
        console.print("✅ Team configured!")
    else:
        llm_config = get_llm_config()
        console.print(
            Panel.fit(
                f"Provider: {llm_config.provider}\n"
                f"Model: {llm_config.model}\n"
                f"Default Workflow: {orchestrator.config.default_workflow}",
                title="⚙️  Team Configuration",
            )
        )
        _display_team_table()
        console.print()
        _display_workflows_table()


@app.command()
def workflows() -> None:
    """List available workflows."""
    _display_workflows_table()

    console.print("\n[bold]Usage examples:[/bold]")
    console.print('  python main.py run "Build a login system" --workflow full_cycle')
    console.print('  python main.py run "Design a database schema" --workflow design_sprint')
    console.print('  python main.py run "Review this PR" --workflow code_review_cycle')


@app.command()
def version() -> None:
    """Show version information."""
    console.print(
        Panel.fit(
            "🔬 Multi-Agent Software Engineering Team v1.0.0\n"
            "Powered by Microsoft Agent Framework (MAF)\n"
            "Python 3.12+",
            title="Version",
        )
    )


# ─── Entry Point ──────────────────────────────────────────────────────

if __name__ == "__main__":
    app()
