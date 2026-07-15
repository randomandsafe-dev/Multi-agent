# 🤖 Multi-Agent Software Engineering Team

A complete virtual software engineering team powered by **Microsoft Agent Framework (MAF)**. This project orchestrates 6 specialized AI agents — Product Owner, Architect, Developer, Code Reviewer, QA Engineer, and DevOps Engineer — to collaboratively build software through structured workflows.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   🎯 Team Orchestrator                   │
│                                                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────┐  │
│  │Sequential│  │ Handoff  │  │    Group Chat         │  │
│  │Pipeline  │  │ Routing  │  │    Discussion         │  │
│  └──────────┘  └──────────┘  └──────────────────────┘  │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │              👥 Agent Team                        │   │
│  │                                                   │   │
│  │  📋 PO ──→ 🏗️ Arch ──→ 💻 Dev ──→ 🔍 Reviewer    │   │
│  │                                      │            │   │
│  │  🚀 DevOps ←── 🧪 QA ←──────────────┘            │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Team Members

| Role | Icon | Responsibility |
|------|------|----------------|
| **Product Owner** | 📋 | Requirements analysis, user stories, backlog prioritization |
| **Architect** | 🏗️ | System design, technology selection, architectural decisions |
| **Developer** | 💻 | Code implementation, feature development, refactoring |
| **Code Reviewer** | 🔍 | Code quality, bug detection, security audit, best practices |
| **QA Engineer** | 🧪 | Test strategy, test cases, automation, coverage analysis |
| **DevOps Engineer** | 🚀 | CI/CD, Docker, IaC, monitoring, deployment |

### Workflow Patterns

| Pattern | Description | Best For |
|---------|-------------|----------|
| **Sequential** | Linear pipeline: PO → Arch → Dev → Review → QA → DevOps | Full development cycles, well-defined projects |
| **Handoff** | Agents route tasks to the right specialist dynamically | Exploratory work, unclear requirements |
| **Group Chat** | All agents discuss collaboratively with a moderator | Design decisions, brainstorming, trade-off analysis |

### Named Workflows

| Workflow | Stages | Use Case |
|----------|--------|----------|
| `full_cycle` | All 6 roles | End-to-end feature development |
| `design_sprint` | PO + Architect | Requirements → Architecture |
| `code_review_cycle` | Dev + Reviewer | Code → Review → Fixes |
| `testing_sprint` | QA + Dev | Test strategy → Implementation |
| `deployment_pipeline` | DevOps + Architect | Containerization → CI/CD → Monitoring |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- An LLM API key (OpenAI, Azure OpenAI, or DeepSeek)

### Installation

```bash
# Clone or navigate to the project
cd Multi-agent

# Create a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure your LLM provider
cp .env.example .env
# Edit .env with your API key
```

### Configuration

Set up your `.env` file with one of these providers:

**Option 1: OpenAI**
```env
OPENAI_API_KEY=sk-your-api-key
OPENAI_MODEL=gpt-4o
```

**Option 2: Azure OpenAI**
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

**Option 3: DeepSeek**
```env
DEEPSEEK_API_KEY=your-api-key
DEEPSEEK_MODEL=deepseek-v4-pro
```

### Usage

```bash
# Run a full development cycle
python main.py run "Build a user authentication system with JWT"

# Run a specific named workflow
python main.py run "Design a REST API for a todo app" --workflow design_sprint

# Run with only specific roles
python main.py run "Review the database schema" --roles architect,code_reviewer,developer

# Chat directly with an agent
python main.py chat --agent architect

# Review a code file
python main.py review --file src/main.py --reviewers code_reviewer,architect

# View team configuration
python main.py team

# List available workflows
python main.py workflows
```

---

## 📖 Programmatic Usage

You can also use the team programmatically in your own Python code:

```python
import asyncio
from orchestrator.team_orchestrator import TeamOrchestrator

async def main():
    # Create orchestrator
    orchestrator = TeamOrchestrator()

    # Setup a custom team
    orchestrator.setup_team(
        roles=["product_owner", "architect", "developer", "code_reviewer"]
    )

    # Run a sequential workflow
    result = await orchestrator.run(
        "Build a REST API for managing bookmarks",
        workflow="sequential"
    )

    # Or use a group chat for a design discussion
    discussion = await orchestrator.run(
        "Should we use PostgreSQL or MongoDB for this project?",
        workflow="group_chat"
    )

    # Review an artifact
    reviews = await orchestrator.review_artifact(
        artifact=open("design.md").read(),
        reviewers=["code_reviewer", "architect", "qa_engineer"]
    )

    # Get session summary
    print(orchestrator.get_summary())

asyncio.run(main())
```

### Working with Individual Agents

```python
from agents.product_owner import ProductOwner
from agents.architect import Architect
from agents.developer import Developer

async def custom_flow():
    po = ProductOwner()
    arch = Architect()
    dev = Developer()

    # Step 1: Analyze requirements
    stories = await po.analyze_requirements(
        "Users need to upload and share photos with friends"
    )

    # Step 2: Design architecture
    design = await arch.design_system(stories)

    # Step 3: Implement
    code = await dev.implement_feature(
        specification=stories,
        language="python",
        framework="FastAPI"
    )

    print(code)

asyncio.run(custom_flow())
```

---

## 📁 Project Structure

```
Multi-agent/
├── main.py                          # CLI entry point (Typer + Rich)
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment configuration template
├── README.md                        # This file
│
├── config/
│   └── team_config.py               # Role definitions, LLM config, workflows
│
├── agents/
│   ├── __init__.py
│   ├── base.py                      # SEAgent base class (MAF wrapper)
│   ├── product_owner.py             # Requirements & user stories
│   ├── architect.py                 # System design & tech decisions
│   ├── developer.py                 # Code implementation
│   ├── code_reviewer.py             # Code quality & security audit
│   ├── qa_engineer.py               # Test strategy & automation
│   └── devops_engineer.py           # CI/CD & infrastructure
│
├── orchestrator/
│   ├── __init__.py
│   ├── workflows.py                 # Sequential, Handoff, Group Chat patterns
│   └── team_orchestrator.py         # Central coordinator API
│
├── tools/
│   ├── __init__.py                  # Shared tools (file I/O, search, tests)
│
├── tests/
│   └── (add your tests here)
│
└── team_outputs/                    # Auto-generated workflow outputs
```

---

## 🔧 Customization

### Adding a New Agent Role

1. Add the role definition in `config/team_config.py`:
```python
"data_engineer": AgentRole(
    name="Data Engineer",
    icon="📊",
    description="Data pipeline design and ETL implementation",
    system_prompt="""You are an expert Data Engineer..."""
)
```

2. Create the agent class in `agents/`:
```python
from agents.base import SEAgent

class DataEngineer(SEAgent):
    def __init__(self, model=None):
        super().__init__(role_key="data_engineer", model=model)
```

3. Update `WORKFLOWS` in `team_config.py` if needed.

### Adding a New Workflow Pattern

Add your pattern to `orchestrator/workflows.py` and register it in the orchestrator's `run()` method.

---

## 🧪 Running Tests

```bash
pip install pytest pytest-asyncio
pytest tests/ -v
```

---

## 📊 Output

All workflow results are automatically saved to `team_outputs/` as JSON files:

```json
{
  "task": "Build a user authentication system",
  "workflow": "sequential",
  "elapsed_seconds": 45.3,
  "results": {
    "product_owner": "...",
    "architect": "...",
    "developer": "...",
    "code_reviewer": "...",
    "qa_engineer": "...",
    "devops_engineer": "..."
  }
}
```

---

## ⚠️ Important Notes

- **API Costs**: Each workflow run makes multiple LLM calls. Monitor your usage.
- **Output Quality**: The quality of each agent's output depends heavily on the underlying LLM model. GPT-4o or Claude Opus 4.x is recommended for production use.
- **Context Limits**: Very large tasks may exceed model context windows. The framework includes automatic truncation for inter-agent context passing.
- **Rate Limits**: Parallel execution (group chat) makes concurrent API calls — ensure your API tier supports this.

---

## 📚 References

- [Microsoft Agent Framework (MAF)](https://github.com/microsoft/agent-framework) — The underlying framework
- [MAF Python Documentation](https://github.com/microsoft/agent-framework)
- [MAF Orchestration Patterns](https://azure-samples.github.io/azure-ai-travel-agents/MAF-README.html)

---

## 📄 License

MIT
