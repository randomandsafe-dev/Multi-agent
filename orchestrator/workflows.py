"""
Workflow orchestration patterns for the multi-agent SE team.

Supports three patterns:
1. Sequential — Linear pipeline: Requirements → Architecture → ... → Deployment
2. Handoff — Agents route tasks to the right specialist based on context
3. Group Chat — All agents discuss collaboratively with a manager
"""

from __future__ import annotations

import asyncio
from typing import Any

from loguru import logger

from agents.architect import Architect
from agents.base import SEAgent
from agents.code_reviewer import CodeReviewer
from agents.developer import Developer
from agents.devops_engineer import DevOpsEngineer
from agents.product_owner import ProductOwner
from agents.qa_engineer import QAEngineer


# ─── Sequential Workflow ──────────────────────────────────────────────

async def sequential_workflow(
    task: str,
    team: dict[str, SEAgent],
    stages: list[str] | None = None,
) -> dict[str, str]:
    """Execute a sequential pipeline: each stage feeds its output to the next.

    Args:
        task: The initial task/requirement.
        team: Dictionary of role_key -> SEAgent.
        stages: Ordered list of role keys. Default: full SDLC.

    Returns:
        Dictionary of stage_name -> output.
    """
    if stages is None:
        stages = [
            "product_owner",
            "architect",
            "developer",
            "code_reviewer",
            "qa_engineer",
            "devops_engineer",
        ]

    results: dict[str, str] = {}
    context = ""

    logger.info(f"🚀 Starting sequential workflow with {len(stages)} stages")

    for i, stage in enumerate(stages, 1):
        if stage not in team:
            logger.warning(f"  ⏭️ Skipping {stage}: not in team")
            continue

        agent = team[stage]
        logger.info(f"  📍 Stage {i}/{len(stages)}: {agent.role.icon} {agent.role.name}")

        # Build stage-specific task
        stage_task = _build_stage_task(stage, task, context, results)

        try:
            output = await agent.run(stage_task, context=context)
            results[stage] = output
            context = output  # Feed forward
            logger.info(f"  ✅ {agent.role.name} complete ({len(output)} chars)")
        except Exception as e:
            logger.error(f"  ❌ {agent.role.name} failed: {e}")
            results[stage] = f"ERROR: {str(e)}"

    return results


def _build_stage_task(
    stage: str,
    original_task: str,
    previous_output: str,
    all_results: dict[str, str],
) -> str:
    """Build the appropriate prompt for each pipeline stage."""
    if stage == "product_owner":
        return (
            f"Analyze this requirement and create a structured product backlog:\n\n"
            f"{original_task}"
        )
    elif stage == "architect":
        return (
            f"Design the system architecture based on these requirements:\n\n"
            f"{previous_output}"
        )
    elif stage == "developer":
        arch = all_results.get("architect", "")
        po = all_results.get("product_owner", "")
        return (
            f"Implement the feature based on these specifications:\n\n"
            f"## Requirements\n{po}\n\n## Architecture\n{arch}"
        )
    elif stage == "code_reviewer":
        dev = all_results.get("developer", "")
        return (
            f"Review this implementation thoroughly:\n\n{dev}"
        )
    elif stage == "qa_engineer":
        dev = all_results.get("developer", "")
        review = all_results.get("code_reviewer", "")
        return (
            f"Create test strategy and test cases for:\n\n"
            f"## Implementation\n{dev}\n\n## Review Notes\n{review}"
        )
    elif stage == "devops_engineer":
        all_prev = "\n\n---\n\n".join(
            f"### {k}\n{v[:1000]}..." if len(v) > 1000 else f"### {k}\n{v}"
            for k, v in all_results.items()
        )
        return (
            f"Design CI/CD pipeline and deployment strategy for this project:\n\n"
            f"{all_prev}"
        )
    return original_task


# ─── Handoff Workflow ─────────────────────────────────────────────────

async def handoff_workflow(
    task: str,
    team: dict[str, SEAgent],
    max_handoffs: int = 5,
) -> dict[str, str]:
    """Execute a handoff-based workflow where agents route tasks to each other.

    An initial triage agent determines the first specialist, who can then
    hand off to another specialist based on the work needed.

    Args:
        task: The task to process.
        team: Dictionary of role_key -> SEAgent.
        max_handoffs: Maximum number of handoffs before stopping.

    Returns:
        Dictionary of agent_name -> output.
    """
    results: dict[str, str] = {}
    handoff_count = 0

    # Triage: Product Owner always starts
    triage = team.get("product_owner")
    if triage is None:
        triage = next(iter(team.values()))

    logger.info("🔄 Starting handoff workflow")

    current_agent = triage
    current_task = task
    context = ""

    while handoff_count < max_handoffs:
        logger.info(
            f"  🤝 Handoff {handoff_count + 1}: "
            f"{current_agent.role.icon} {current_agent.role.name}"
        )

        try:
            output = await current_agent.run(current_task, context=context)
            results[current_agent.role_key] = output[:3000]  # Truncate for context
        except Exception as e:
            logger.error(f"  ❌ {current_agent.role.name} failed: {e}")
            break

        handoff_count += 1
        context = output

        # Determine next agent based on the output
        next_role = _determine_next_agent(output, team, results)
        if next_role is None:
            logger.info("  🏁 No further handoff needed — workflow complete")
            break

        current_task = _build_handoff_task(next_role, output, task)
        current_agent = team[next_role]

    return results


def _determine_next_agent(
    output: str,
    team: dict[str, SEAgent],
    completed: dict[str, str],
) -> str | None:
    """Determine which agent should handle the next step based on output analysis."""
    output_lower = output.lower()

    # Simple keyword-based routing (in production, use an LLM for this)
    routing_rules = [
        (
            ["implement", "code", "develop", "build", "function", "class", "api"],
            "developer",
        ),
        (
            ["review", "check code", "audit code", "code quality", "bug", "vulnerability"],
            "code_reviewer",
        ),
        (
            ["test", "qa", "quality", "coverage", "test case", "acceptance"],
            "qa_engineer",
        ),
        (
            ["deploy", "ci/cd", "pipeline", "docker", "kubernetes", "infrastructure", "monitor"],
            "devops_engineer",
        ),
        (
            ["design", "architecture", "system", "component", "api design", "database"],
            "architect",
        ),
        (
            ["requirement", "user story", "backlog", "epic", "feature request"],
            "product_owner",
        ),
    ]

    for keywords, role_key in routing_rules:
        if role_key not in completed and role_key in team:
            if any(kw in output_lower for kw in keywords):
                return role_key

    # If all have been visited, check if any role hasn't contributed yet
    for role_key in team:
        if role_key not in completed:
            return role_key

    return None


def _build_handoff_task(
    next_role: str, previous_output: str, original_task: str
) -> str:
    """Build the handoff task for the next agent."""
    return (
        f"## Original Task\n{original_task}\n\n"
        f"## Previous Work\n{previous_output[:2000]}\n\n"
        f"Based on the above, please continue with your specialized work."
    )


# ─── Group Chat Workflow ──────────────────────────────────────────────

async def group_chat_workflow(
    task: str,
    team: dict[str, SEAgent],
    rounds: int = 3,
    moderator_key: str = "architect",
) -> dict[str, Any]:
    """Execute a group chat where all agents discuss collaboratively.

    The moderator (Architect by default) manages the discussion,
    asking each specialist for input and synthesizing responses.

    Args:
        task: The topic to discuss.
        team: Dictionary of role_key -> SEAgent.
        rounds: Number of discussion rounds.
        moderator_key: Role key of the moderator.

    Returns:
        Dictionary with discussion transcript and final synthesis.
    """
    logger.info(f"💬 Starting group chat: {rounds} rounds")

    moderator = team.get(moderator_key)
    if moderator is None:
        moderator = next(iter(team.values()))
        logger.warning(
            f"  Moderator '{moderator_key}' not found, "
            f"using {moderator.role.name}"
        )

    transcript: list[dict[str, str]] = []
    discussion_summary = ""

    for round_num in range(1, rounds + 1):
        logger.info(f"  🔄 Round {round_num}/{rounds}")

        # Each agent contributes their perspective
        round_contributions = await asyncio.gather(
            *[
                _contribute_to_discussion(
                    agent, task, discussion_summary, round_num
                )
                for key, agent in team.items()
                if key != moderator_key
            ],
            return_exceptions=True,
        )

        for contribution in round_contributions:
            if isinstance(contribution, dict):
                transcript.append(contribution)
            elif isinstance(contribution, Exception):
                logger.error(f"  ❌ Agent error: {contribution}")

        # Moderator synthesizes the round
        all_inputs = "\n\n".join(
            f"**{c['role']}**: {c['content'][:500]}"
            for c in transcript[-len(round_contributions):]
            if isinstance(c, dict)
        )

        synthesis = await moderator.run(
            f"""As the discussion moderator, synthesize these team contributions:

Topic: {task}

Team Inputs (Round {round_num}):
{all_inputs}

Please:
1. Identify points of agreement
2. Identify points of disagreement
3. Propose next steps or decisions needed
4. Summarize key takeaways""",
        )

        discussion_summary = synthesis
        transcript.append(
            {"role": f"{moderator.role.name} (Moderator)", "content": synthesis}
        )

    # Final synthesis
    final = await moderator.run(
        f"""Produce the final team decision/synthesis based on this discussion:

Topic: {task}

Full Discussion:
{chr(10).join(f"**{t['role']}**: {t['content'][:300]}" for t in transcript)}

Provide:
1. **Final Decision/Recommendation**
2. **Action Items** with owners
3. **Open Questions** for further investigation
4. **Risks & Mitigations**"""
    )

    return {
        "topic": task,
        "rounds": rounds,
        "transcript": transcript,
        "final_synthesis": final,
    }


async def _contribute_to_discussion(
    agent: SEAgent,
    topic: str,
    previous_summary: str,
    round_num: int,
) -> dict[str, str]:
    """Have a single agent contribute to the group discussion."""
    prompt = f"""Participate in this team discussion:

Topic: {topic}

Previous Discussion Summary:
{previous_summary or 'This is the first round.'}

Round: {round_num}

From your perspective as {agent.role.name}, provide:
1. Your analysis of the topic
2. Specific recommendations
3. Any concerns or risks you see
4. What you need from other team members"""

    output = await agent.run(prompt)
    return {"role": agent.role.name, "content": output}
