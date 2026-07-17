# 🤖 Multi-Agent Software Engineering Team | 多智能体软件工程团队

[![CI](https://github.com/user/Multi-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/user/Multi-agent/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![MAF](https://img.shields.io/badge/Powered%20by-MAF-purple)](https://github.com/microsoft/agent-framework)

---

**English** | [中文](#-项目概述--project-overview)

---

## 📖 Table of Contents | 目录

- [Project Overview | 项目概述](#-project-overview--项目概述)
- [Architecture | 架构设计](#-architecture--架构设计)
- [Team Roles | 团队角色](#-team-roles--团队角色)
- [Workflow Patterns | 工作流模式](#-workflow-patterns--工作流模式)
- [Quick Start | 快速开始](#-quick-start--快速开始)
- [Configuration | 配置指南](#-configuration--配置指南)
- [CLI Usage | 命令行使用](#-cli-usage--命令行使用)
- [Programmatic API | 编程接口](#-programmatic-api--编程接口)
- [Project Structure | 项目结构](#-project-structure--项目结构)
- [Customization Guide | 自定义指南](#-customization-guide--自定义指南)
- [Testing | 测试](#-testing--测试)
- [Docker & Deployment | Docker 与部署](#-docker--deployment--docker-与部署)
- [FAQ | 常见问题](#-faq--常见问题)
- [References | 参考资料](#-references--参考资料)

---

## 🎯 Project Overview | 项目概述

### English

**Multi-Agent Software Engineering Team** is a complete virtual software engineering team powered by **Microsoft Agent Framework (MAF)**. It orchestrates **6 specialized AI agents** — Product Owner, Architect, Developer, Code Reviewer, QA Engineer, and DevOps Engineer — to collaboratively build software through structured workflows.

Each agent is powered by a large language model (LLM) and has:
- A **specialized role** with a system prompt encoding years of domain expertise
- Access to **shared tools** (file I/O, code search, test execution)
- The ability to **collaborate** via sequential pipelines, handoff routing, or group discussions

**Key Capabilities:**
- 🚀 End-to-end software development from requirements to deployment
- 🔄 Three workflow patterns: Sequential, Handoff, and Group Chat
- 🧩 Extensible agent architecture — add custom roles easily
- 🐳 Docker & CI/CD support out of the box
- 🌐 Multi-LLM support (OpenAI, Azure OpenAI, DeepSeek)
- 📊 Automatic output persistence with structured JSON

### 中文

**多智能体软件工程团队** 是一个基于 **微软智能体框架 (MAF)** 构建的完整虚拟软件工程团队。该系统协调 **6 个专业 AI 智能体**——产品负责人、架构师、开发者、代码审查员、QA 工程师和 DevOps 工程师——通过结构化工作流协作开发软件。

每个智能体由大语言模型 (LLM) 驱动，具备以下能力：
- **专业角色**：内置系统提示词，编码了多年的领域专业知识
- **共享工具**：文件读写、代码搜索、测试执行
- **协作能力**：通过串行流水线、任务交接或群组讨论进行协作

**核心能力：**
- 🚀 端到端软件开发：从需求到部署全覆盖
- 🔄 三种工作流模式：串行、交接、群聊
- 🧩 可扩展的智能体架构：轻松添加自定义角色
- 🐳 开箱即用的 Docker 和 CI/CD 支持
- 🌐 多 LLM 支持（OpenAI、Azure OpenAI、DeepSeek）
- 📊 结构化 JSON 输出自动持久化

---

## 🏗️ Architecture | 架构设计

### English — High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         🌐 CLI Entry Point (main.py)                         │
│                         Typer + Rich Console                                │
└───────────────────────────────────┬─────────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼─────────────────────────────────────────┐
│                     🎯 Team Orchestrator (team_orchestrator.py)              │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                      Workflow Engine (workflows.py)                   │  │
│  │                                                                       │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────────────┐  │  │
│  │  │   Sequential    │  │     Handoff      │  │     Group Chat       │  │  │
│  │  │     Pipeline    │  │     Routing      │  │     Discussion       │  │  │
│  │  │  (Linear SDLC)  │  │  (Dynamic Task)  │  │  (Multi-Agent Chat)  │  │  │
│  │  └─────────────────┘  └─────────────────┘  └──────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                        👥 Agent Team                                  │  │
│  │                                                                       │  │
│  │  ┌──────────┐     ┌──────────┐     ┌──────────┐                      │  │
│  │  │  📋 PO   │ ──▶ │  🏗️ Arch │ ──▶ │  💻 Dev  │                      │  │
│  │  └──────────┘     └──────────┘     └────┬─────┘                      │  │
│  │                                          │                            │  │
│  │                                          ▼                            │  │
│  │  ┌──────────┐     ┌──────────┐     ┌──────────┐                      │  │
│  │  │  🚀 DevOps│ ◀── │  🧪 QA   │ ◀── │  🔍 Rev  │                      │  │
│  │  └──────────┘     └──────────┘     └──────────┘                      │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                     🛠️ Shared Tools Layer                            │  │
│  │  read_file │ write_file │ list_directory │ search_code │ run_tests  │  │
│  │  count_lines_of_code │ analyze_project_structure                     │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                     ⚙️ LLM Backend                                   │  │
│  │  OpenAI │ Azure OpenAI │ DeepSeek (configurable via .env)            │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 中文 — 架构说明

该系统采用**分层架构**设计，从上到下依次为：

| 层级 | 组件 | 说明 |
|------|------|------|
| **入口层** | `main.py` | 基于 Typer + Rich 的命令行界面，提供运行任务、聊天、代码审查等功能 |
| **编排层** | `TeamOrchestrator` | 团队调度中心，负责智能体创建、工作流执行、会话管理 |
| **工作流引擎** | `Sequential / Handoff / Group Chat` | 三种协作模式，适应不同场景需求 |
| **智能体层** | 6 个专业智能体 | 各自封装领域专业知识，具备独立执行任务的能力 |
| **工具层** | 文件 I/O、代码搜索、测试执行 | 所有智能体共享的工具函数集 |
| **LLM 后端** | OpenAI / Azure / DeepSeek | 通过环境变量配置，灵活切换 |

**数据流（以 Sequential 工作流为例）：**

```
用户输入需求
    │
    ▼
📋 Product Owner ──▶ 用户故事 + 验收标准
    │
    ▼
🏗️ Architect ──▶ 系统架构设计 + 技术选型
    │
    ▼
💻 Developer ──▶ 代码实现 + 单元测试
    │
    ▼
🔍 Code Reviewer ──▶ 代码审查 + 安全审计
    │
    ▼
🧪 QA Engineer ──▶ 测试策略 + 测试用例
    │
    ▼
🚀 DevOps Engineer ──▶ CI/CD + 容器化 + 部署
    │
    ▼
📦 结构化 JSON 输出 (team_outputs/)
```

---

## 👥 Team Roles | 团队角色

### English

| Role | Icon | Responsibility | Expertise |
|------|------|----------------|-----------|
| **Product Owner** | 📋 | Requirements analysis, user story creation, backlog prioritization | MoSCoW/RICE/Kano frameworks, Gherkin acceptance criteria, MVP scoping |
| **Architect** | 🏗️ | System design, technology selection, architectural decisions | Microservices, Event-Driven, CQRS, API design, database modeling, cloud architecture |
| **Developer** | 💻 | Code implementation, algorithm design, feature development | TDD/BDD, multi-language (Python/TS/Go/Rust/Java), frameworks, refactoring |
| **Code Reviewer** | 🔍 | Code quality assurance, bug detection, best practices enforcement | OWASP Top 10, code smells, performance bottlenecks, SOLID principles |
| **QA Engineer** | 🧪 | Test strategy, test case design, quality assurance automation | Testing pyramid, boundary value analysis, automation frameworks, performance testing |
| **DevOps Engineer** | 🚀 | CI/CD pipeline, infrastructure as code, deployment automation | Docker/K8s, Terraform, GitHub Actions, observability, secret management |

### 中文

| 角色 | 图标 | 职责 | 专长领域 |
|------|------|------|----------|
| **产品负责人** | 📋 | 需求分析、用户故事编写、待办事项优先级排序 | MoSCoW/RICE/Kano 框架、Gherkin 验收标准、MVP 范围界定 |
| **架构师** | 🏗️ | 系统设计、技术选型、架构决策 | 微服务、事件驱动、CQRS、API 设计、数据库建模、云架构 |
| **开发者** | 💻 | 代码实现、算法设计、功能开发 | TDD/BDD、多语言开发、框架应用、代码重构 |
| **代码审查员** | 🔍 | 代码质量保障、缺陷检测、最佳实践执行 | OWASP Top 10、代码坏味、性能瓶颈、SOLID 原则 |
| **QA 工程师** | 🧪 | 测试策略、测试用例设计、质量保证自动化 | 测试金字塔、边界值分析、自动化框架、性能测试 |
| **DevOps 工程师** | 🚀 | CI/CD 流水线、基础设施即代码、部署自动化 | Docker/K8s、Terraform、GitHub Actions、可观测性、密钥管理 |

---

## 🔄 Workflow Patterns | 工作流模式

### English

Three collaboration patterns are supported, each suited to different scenarios:

| Pattern | Description | Best For |
|---------|-------------|----------|
| **Sequential** 🏭 | Linear pipeline: each stage feeds its output to the next. PO → Arch → Dev → Review → QA → DevOps | Full development cycles, well-defined requirements |
| **Handoff** 🤝 | Agents route tasks dynamically. The Product Owner starts, then each subsequent agent decides who should handle the next step | Exploratory work, unclear requirements, bug fixing |
| **Group Chat** 💬 | All agents discuss collaboratively with a moderator (Architect by default). Multiple rounds of discussion with final synthesis | Design decisions, brainstorming, trade-off analysis |

#### Named Workflows (Pre-configured Sequential Pipelines)

| Workflow Key | Stages | Use Case |
|-------------|--------|----------|
| `full_cycle` | All 6 roles | End-to-end feature development |
| `design_sprint` | PO + Architect | Requirements → Architecture design |
| `code_review_cycle` | Developer + Reviewer | Code → Review → Fixes (iterative) |
| `testing_sprint` | QA + Developer | Test strategy → Test implementation |
| `deployment_pipeline` | DevOps + Architect | Containerization → CI/CD → Monitoring |

### 中文

系统支持三种协作模式，适用于不同场景：

| 模式 | 说明 | 适用场景 |
|------|------|----------|
| **串行模式** 🏭 | 线性流水线：每个阶段的输出作为下一阶段的输入。PO → Arch → Dev → Review → QA → DevOps | 完整的开发周期、明确的需求 |
| **交接模式** 🤝 | 智能体动态路由任务。由产品负责人启动，每个智能体根据输出内容判断下一步由谁处理 | 探索性工作、需求不明确、Bug 修复 |
| **群聊模式** 💬 | 所有智能体在主持人（默认为架构师）协调下进行多轮讨论，最终形成综合方案 | 设计决策、头脑风暴、方案权衡分析 |

#### 命名工作流（预配置的串行流水线）

| 工作流键 | 参与角色 | 适用场景 |
|----------|----------|----------|
| `full_cycle` | 全部 6 个角色 | 端到端功能开发 |
| `design_sprint` | PO + 架构师 | 需求分析 → 架构设计 |
| `code_review_cycle` | 开发者 + 审查员 | 编码 → 审查 → 修复（迭代） |
| `testing_sprint` | QA + 开发者 | 测试策略 → 测试实现 |
| `deployment_pipeline` | DevOps + 架构师 | 容器化 → CI/CD → 监控 |

---

## 🚀 Quick Start | 快速开始

### English

#### Prerequisites

- **Python 3.12+**
- **An LLM API key** — OpenAI, Azure OpenAI, or DeepSeek
- **Git** (for version control)

#### Installation

```bash
# Step 1: Clone or navigate to the project
cd Multi-agent

# Step 2: Create and activate a virtual environment
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Step 3: Install dependencies
pip install -r requirements.txt

# Step 4: Configure your LLM provider
cp .env.example .env
# Edit .env with your API key (see Configuration section below)

# Step 5: Verify installation
python main.py team
```

#### First Run — One Command

```bash
# Run a full development cycle
python main.py run "Build a user authentication system with JWT token support"
```

That single command will:
1. 📋 **PO** analyzes requirements → generates user stories
2. 🏗️ **Architect** designs the system architecture
3. 💻 **Developer** writes the implementation
4. 🔍 **Code Reviewer** reviews and provides feedback
5. 🧪 **QA Engineer** creates test strategy and test cases
6. 🚀 **DevOps Engineer** designs CI/CD and Docker setup

All outputs are saved to `team_outputs/` as structured JSON files.

### 中文

#### 环境要求

- **Python 3.12+**
- **LLM API 密钥** — OpenAI、Azure OpenAI 或 DeepSeek
- **Git**（版本控制）

#### 安装步骤

```bash
# 第一步：进入项目目录
cd Multi-agent

# 第二步：创建并激活虚拟环境
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# 第三步：安装依赖
pip install -r requirements.txt

# 第四步：配置 LLM 提供商
cp .env.example .env
# 编辑 .env 文件，填入你的 API 密钥

# 第五步：验证安装
python main.py team
```

#### 首次运行——一行命令

```bash
# 运行完整的开发周期
python main.py run "构建一个带有 JWT 令牌支持的用户认证系统"
```

这一条命令将依次执行：
1. 📋 **产品负责人** 分析需求 → 生成用户故事
2. 🏗️ **架构师** 设计系统架构
3. 💻 **开发者** 编写实现代码
4. 🔍 **代码审查员** 审查并提供反馈
5. 🧪 **QA 工程师** 创建测试策略和测试用例
6. 🚀 **DevOps 工程师** 设计 CI/CD 和 Docker 配置

所有输出将保存到 `team_outputs/` 目录下的结构化 JSON 文件中。

---

## ⚙️ Configuration | 配置指南

### English

#### Environment Variables (`.env`)

Choose one of three LLM providers:

**Option 1: OpenAI (Recommended)**
```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4o
```

**Option 2: Azure OpenAI**

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

**Option 3: DeepSeek**

```env
DEEPSEEK_API_KEY=your-api-key-here
DEEPSEEK_MODEL=deepseek-chat
DEEPSEEK_ENDPOINT=https://api.deepseek.com/v1
```

**Optional Settings:**
```env
# Logging
LOG_LEVEL=INFO           # DEBUG, INFO, WARNING, ERROR
LOG_FILE=logs/team.log   # Log file path (optional)
```

#### Provider Detection Priority

The system auto-detects your LLM provider in this order:
1. Azure OpenAI (if `AZURE_OPENAI_ENDPOINT` is set)
2. DeepSeek (if `DEEPSEEK_API_KEY` is set)
3. OpenAI (default fallback)

#### Team Configuration (`config/team_config.py`)

Key settings you can customize:

```python
# Active roles (all 6 by default)
active_roles = [
    "product_owner",
    "architect",
    "developer",
    "code_reviewer",
    "qa_engineer",
    "devops_engineer",
]

# Default workflow
default_workflow = "sequential"  # sequential | handoff | group_chat

# Agent settings
max_rounds = 10                  # Max conversation rounds
handoff_temperature = 0.3        # Lower temp for routing decisions
require_consensus = False        # Require team consensus
allow_parallel_execution = True  # Parallel execution in group chat
```

### 中文

#### 环境变量配置 (`.env`)

选择以下三种 LLM 提供商之一：

**选项 1：OpenAI（推荐）**
```env
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4o
```

**选项 2：Azure OpenAI**
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

**选项 3：DeepSeek**
```env
DEEPSEEK_API_KEY=your-api-key-here
DEEPSEEK_MODEL=deepseek-chat
DEEPSEEK_ENDPOINT=https://api.deepseek.com/v1
```

**可选配置：**
```env
# 日志配置
LOG_LEVEL=INFO           # DEBUG, INFO, WARNING, ERROR
LOG_FILE=logs/team.log   # 日志文件路径（可选）
```

#### 提供商检测优先级

系统按以下顺序自动检测 LLM 提供商：
1. Azure OpenAI（如果设置了 `AZURE_OPENAI_ENDPOINT`）
2. DeepSeek（如果设置了 `DEEPSEEK_API_KEY`）
3. OpenAI（默认回退）

#### 团队配置 (`config/team_config.py`)

可自定义的关键设置：

```python
# 激活的角色（默认全部 6 个）
active_roles = [
    "product_owner",
    "architect",
    "developer",
    "code_reviewer",
    "qa_engineer",
    "devops_engineer",
]

# 默认工作流
default_workflow = "sequential"  # sequential | handoff | group_chat

# 智能体设置
max_rounds = 10                    # 最大对话轮数
handoff_temperature = 0.3          # 路由决策的较低温度
require_consensus = False          # 是否需要团队共识
allow_parallel_execution = True    # 群聊模式下允许并行执行
```

---

## 💻 CLI Usage | 命令行使用

### English

The CLI is built with [Typer](https://typer.tiangolo.com/) and [Rich](https://rich.readthedocs.io/), providing a polished terminal experience.

#### `run` — Execute a Task Through the Team

```bash
# Run full development cycle (default: sequential workflow)
python main.py run "Build a REST API for a bookmark manager"

# Run a specific named workflow
python main.py run "Design a microservices architecture" --workflow design_sprint

# Run with specific roles only
python main.py run "Review the database schema" --roles architect,code_reviewer,developer

# Override the LLM model for all agents
python main.py run "Create a React dashboard" --model gpt-4-turbo

# Save output to a specific file
python main.py run "Build a CLI tool" --output results.json

# Use handoff workflow for exploratory tasks
python main.py run "Investigate why the API is slow" --workflow handoff

# Use group chat for design discussions
python main.py run "Should we use PostgreSQL or MongoDB?" --workflow group_chat
```

#### `chat` — Direct Conversation with a Specific Agent

```bash
# Interactive chat with the architect
python main.py chat --agent architect

# One-shot question to the developer
python main.py chat --agent developer --message "What's the best way to implement caching in FastAPI?"

# Chat with QA engineer
python main.py chat --agent qa_engineer -m "Design a test strategy for a payment system"
```

#### `review` — Review Code or Artifacts

```bash
# Review a file with default reviewers (code_reviewer + architect)
python main.py review --file src/main.py

# Review with specific reviewers and focus
python main.py review --file src/auth.py --reviewers code_reviewer,qa_engineer --focus security

# Review inline code
python main.py review --code "def add(a,b): return a+b" --reviewers developer,architect
```

#### `team` — View Team Configuration

```bash
# Show current team and workflow info
python main.py team

# Configure a specific subset of roles
python main.py team --roles architect,developer,devops_engineer
```

#### `workflows` — List All Workflows

```bash
python main.py workflows
```

#### `version` — Version Info

```bash
python main.py version
```

### 中文

CLI 基于 [Typer](https://typer.tiangolo.com/) 和 [Rich](https://rich.readthedocs.io/) 构建，提供精美的终端体验。

#### `run` — 通过团队执行任务

```bash
# 运行完整开发周期（默认：串行工作流）
python main.py run "为书签管理器构建 REST API"

# 运行特定的命名工作流
python main.py run "设计微服务架构" --workflow design_sprint

# 仅使用特定角色
python main.py run "审查数据库 schema" --roles architect,code_reviewer,developer

# 为所有智能体覆盖 LLM 模型
python main.py run "创建 React 仪表盘" --model gpt-4-turbo

# 保存输出到指定文件
python main.py run "构建 CLI 工具" --output results.json

# 使用交接模式处理探索性任务
python main.py run "调查 API 响应慢的原因" --workflow handoff

# 使用群聊模式进行设计讨论
python main.py run "应该使用 PostgreSQL 还是 MongoDB？" --workflow group_chat
```

#### `chat` — 与指定智能体直接对话

```bash
# 与架构师交互式聊天
python main.py chat --agent architect

# 向开发者一次性提问
python main.py chat --agent developer --message "在 FastAPI 中实现缓存的最佳方式是什么？"

# 与 QA 工程师聊天
python main.py chat --agent qa_engineer -m "为支付系统设计测试策略"
```

#### `review` — 审查代码或制品

```bash
# 使用默认审查者审查文件（代码审查员 + 架构师）
python main.py review --file src/main.py

# 指定审查者和关注点
python main.py review --file src/auth.py --reviewers code_reviewer,qa_engineer --focus security

# 审查内联代码
python main.py review --code "def add(a,b): return a+b" --reviewers developer,architect
```

#### `team` — 查看团队配置

```bash
# 显示当前团队和工作流信息
python main.py team

# 配置特定的角色子集
python main.py team --roles architect,developer,devops_engineer
```

#### `workflows` — 列出所有工作流

```bash
python main.py workflows
```

#### `version` — 版本信息

```bash
python main.py version
```

---

## 📖 Programmatic API | 编程接口

### English

Use the multi-agent team directly in your Python code for integration into larger applications.

#### Basic Usage — Full Orchestrator

```python
import asyncio
from orchestrator.team_orchestrator import TeamOrchestrator

async def main():
    # Create orchestrator (manages the full team)
    orchestrator = TeamOrchestrator()

    # Setup a custom team (default: all 6 roles)
    orchestrator.setup_team(
        roles=["product_owner", "architect", "developer", "code_reviewer"]
    )

    # ── Sequential Workflow ──────────────────────────────────
    result = await orchestrator.run(
        "Build a REST API for managing bookmarks",
        workflow="sequential"
    )
    print(result["architect"][:500])  # First 500 chars of architecture output

    # ── Named Workflow ───────────────────────────────────────
    design = await orchestrator.run_workflow_by_name(
        "design_sprint",
        "Design a payment processing system"
    )

    # ── Group Chat ───────────────────────────────────────────
    discussion = await orchestrator.run(
        "Should we use REST or GraphQL for our API?",
        workflow="group_chat"
    )
    print(discussion["final_synthesis"])

    # ── Review Artifact ──────────────────────────────────────
    reviews = await orchestrator.review_artifact(
        artifact=open("design.md").read(),
        reviewers=["code_reviewer", "architect", "qa_engineer"]
    )

    # ── Chat with Individual Agent ───────────────────────────
    response = await orchestrator.chat_with_agent(
        "architect",
        "What are the trade-offs of serverless vs containers?"
    )

    # ── Session Summary ──────────────────────────────────────
    print(orchestrator.get_summary())

asyncio.run(main())
```

#### Working with Individual Agents

```python
import asyncio
from agents.product_owner import ProductOwner
from agents.architect import Architect
from agents.developer import Developer

async def custom_pipeline():
    po = ProductOwner()
    arch = Architect()
    dev = Developer()

    # Step 1: Analyze requirements → User stories
    stories = await po.analyze_requirements(
        "Users need to upload and share photos with friends in albums"
    )
    print("📋 Stories generated:", len(stories), "chars")

    # Step 2: Design architecture based on stories
    design = await arch.design_system(stories)
    print("🏗️  Architecture designed:", len(design), "chars")

    # Step 3: Implement the feature
    code = await dev.implement_feature(
        specification=stories,
        language="python",
        framework="FastAPI"
    )
    print("💻 Implementation:", len(code), "chars")
    print(code)

asyncio.run(custom_pipeline())
```

#### Using the Agent Factory

```python
from agents.base import create_team

# Create all 6 agents at once
team = create_team(model="gpt-4o")

# Create a subset
team = create_team(
    roles=["product_owner", "architect", "developer"],
    model="gpt-4-turbo"
)

# Access individual agents
architect = team["architect"]
```

#### Custom Workflow Orchestration

```python
import asyncio
from orchestrator.workflows import sequential_workflow, handoff_workflow, group_chat_workflow
from agents.base import create_team

async def custom_flow():
    team = create_team(roles=["product_owner", "developer", "qa_engineer"])

    # Run sequential with custom stage order
    result = await sequential_workflow(
        task="Build a login system",
        team=team,
        stages=["product_owner", "developer", "qa_engineer"]
    )

    # Or use handoff for dynamic routing
    result = await handoff_workflow(
        task="Fix the memory leak in the upload service",
        team=team,
        max_handoffs=5
    )

asyncio.run(custom_flow())
```

### 中文

将多智能体团队直接集成到你的 Python 应用中。

#### 基本用法——完整编排器

```python
import asyncio
from orchestrator.team_orchestrator import TeamOrchestrator

async def main():
    # 创建编排器（管理整个团队）
    orchestrator = TeamOrchestrator()

    # 设置自定义团队（默认使用全部 6 个角色）
    orchestrator.setup_team(
        roles=["product_owner", "architect", "developer", "code_reviewer"]
    )

    # ── 串行工作流 ───────────────────────────────────────────
    result = await orchestrator.run(
        "为书签管理器构建 REST API",
        workflow="sequential"
    )
    print(result["architect"][:500])  # 打印架构设计的前 500 个字符

    # ── 命名工作流 ───────────────────────────────────────────
    design = await orchestrator.run_workflow_by_name(
        "design_sprint",
        "设计一个支付处理系统"
    )

    # ── 群聊模式 ─────────────────────────────────────────────
    discussion = await orchestrator.run(
        "我们的 API 应该用 REST 还是 GraphQL？",
        workflow="group_chat"
    )
    print(discussion["final_synthesis"])

    # ── 审查制品 ─────────────────────────────────────────────
    reviews = await orchestrator.review_artifact(
        artifact=open("design.md").read(),
        reviewers=["code_reviewer", "architect", "qa_engineer"]
    )

    # ── 与单个智能体聊天 ─────────────────────────────────────
    response = await orchestrator.chat_with_agent(
        "architect",
        "Serverless 和容器方案各有什么权衡？"
    )

    # ── 会话摘要 ─────────────────────────────────────────────
    print(orchestrator.get_summary())

asyncio.run(main())
```

#### 使用单个智能体

```python
import asyncio
from agents.product_owner import ProductOwner
from agents.architect import Architect
from agents.developer import Developer

async def custom_pipeline():
    po = ProductOwner()
    arch = Architect()
    dev = Developer()

    # 第一步：分析需求 → 用户故事
    stories = await po.analyze_requirements(
        "用户需要上传照片并与朋友在相册中分享"
    )
    print("📋 用户故事已生成：", len(stories), "字符")

    # 第二步：基于故事设计架构
    design = await arch.design_system(stories)
    print("🏗️ 架构设计完成：", len(design), "字符")

    # 第三步：实现功能
    code = await dev.implement_feature(
        specification=stories,
        language="python",
        framework="FastAPI"
    )
    print("💻 代码实现完成：", len(code), "字符")

asyncio.run(custom_pipeline())
```

#### 使用智能体工厂

```python
from agents.base import create_team

# 一次创建全部 6 个智能体
team = create_team(model="gpt-4o")

# 创建子集
team = create_team(
    roles=["product_owner", "architect", "developer"],
    model="gpt-4-turbo"
)

# 访问单个智能体
architect = team["architect"]
```

#### 自定义工作流编排

```python
import asyncio
from orchestrator.workflows import sequential_workflow, handoff_workflow, group_chat_workflow
from agents.base import create_team

async def custom_flow():
    team = create_team(roles=["product_owner", "developer", "qa_engineer"])

    # 使用自定义阶段顺序运行串行工作流
    result = await sequential_workflow(
        task="构建登录系统",
        team=team,
        stages=["product_owner", "developer", "qa_engineer"]
    )

    # 或者使用交接模式进行动态路由
    result = await handoff_workflow(
        task="修复上传服务的内存泄漏",
        team=team,
        max_handoffs=5
    )

asyncio.run(custom_flow())
```

---

## 📁 Project Structure | 项目结构

### English

```
Multi-agent/                          # Project root
├── main.py                           # 🚀 CLI entry point (Typer + Rich)
│                                     #   Commands: run, chat, review, team, workflows, version
│
├── requirements.txt                  # Python dependencies
├── .env.example                      # Environment configuration template
├── .env                              # Your local environment config (git-ignored)
├── README.md                         # This file
├── Makefile                          # Developer commands (test, lint, build, etc.)
├── cliff.toml                        # Changelog generator config (git-cliff)
├── Dockerfile                        # Multi-stage Docker build
├── docker-compose.yml                # Docker Compose (app + test + lint + security)
├── docker-entrypoint.sh              # Docker container entrypoint
├── .pre-commit-config.yaml           # Pre-commit hooks (ruff, mypy, bandit)
│
├── config/
│   ├── __init__.py
│   └── team_config.py                # 🎯 Core config: ROLES, WORKFLOWS, LLM settings
│                                     #   - AgentRole definitions with system prompts
│                                     #   - LLMConfig provider detection
│                                     #   - TeamConfig orchestration settings
│                                     #   - Named workflow definitions
│
├── agents/
│   ├── __init__.py
│   ├── base.py                       # 🔧 SEAgent base class (MAF wrapper)
│   │                                 #   - Agent creation with LLM client
│   │                                 #   - run(), chat(), review(), create_session()
│   │                                 #   - create_team() factory function
│   ├── product_owner.py              # 📋 Requirements → User stories → Backlog
│   │                                 #   Methods: analyze_requirements(), write_user_story(),
│   │                                 #            prioritize_backlog()
│   ├── architect.py                  # 🏗️ System design → Architecture → Tech stack
│   │                                 #   Methods: design_system(), evaluate_tech_stack(),
│   │                                 #            review_architecture()
│   ├── developer.py                  # 💻 Specs → Code → Tests → Docs
│   │                                 #   Methods: implement_feature(), fix_bug(),
│   │                                 #            refactor_code(), generate_documentation()
│   ├── code_reviewer.py              # 🔍 Code → Security audit → Improvements
│   │                                 #   Methods: review_code(), security_audit(),
│   │                                 #            suggest_improvements()
│   ├── qa_engineer.py                # 🧪 Test strategy → Test cases → Automation
│   │                                 #   Methods: create_test_strategy(), write_test_cases(),
│   │                                 #            generate_test_code(), analyze_test_coverage()
│   └── devops_engineer.py            # 🚀 CI/CD → Docker → IaC → Monitoring
│                                     #   Methods: design_ci_cd_pipeline(), dockerize_application(),
│                                     #            create_infrastructure_code(), setup_monitoring()
│
├── orchestrator/
│   ├── __init__.py
│   ├── workflows.py                  # 🔄 Three workflow pattern implementations
│   │                                 #   - sequential_workflow() — linear pipeline
│   │                                 #   - handoff_workflow() — dynamic routing
│   │                                 #   - group_chat_workflow() — multi-agent discussion
│   └── team_orchestrator.py          # 🎯 Central coordinator API
│                                     #   - setup_team(), run(), run_workflow_by_name()
│                                     #   - chat_with_agent(), review_artifact()
│                                     #   - get_summary(), print_team()
│                                     #   - Session history & output persistence
│
├── tools/
│   ├── __init__.py                   # 🛠️ Shared tools for all agents
│   │   - read_file()                 # Read file contents
│   │   - write_file()                # Write content to file
│   │   - list_directory()            # List directory contents
│   │   - search_code()              # Regex-based code search
│   │   - run_tests()                 # Execute pytest suite
│   │   - count_lines_of_code()      # LOC counting
│   │   - analyze_project_structure() # Project structure analysis
│   │   - TOOL_DEFINITIONS            # MAF FunctionTool registry
│   │   - TOOL_HANDLERS              # Backward-compatible handler map
│
├── tests/
│   ├── __init__.py
│   ├── test_agents.py                # Agent creation, methods, config verification
│   ├── test_orchestrator.py          # Orchestrator initialization, workflow configs
│   └── test_tools.py                 # File I/O, code analysis, project analysis
│
├── team_outputs/                     # 📊 Auto-generated workflow outputs (JSON)
│   └── 20250101_120000_sequential_build_a_rest_api.json
│
├── scripts/
│   └── build.sh                      # Cross-platform PyInstaller build script
│
├── terraform/                        # ☁️ Infrastructure as Code (AWS ECS Fargate)
│   ├── main.tf                       #   VPC, ECS cluster, task def, service, ALB
│   ├── outputs.tf                    #   Deployment outputs (DNS, cluster, logs)
│   └── terraform.tfvars.example      #   Example variables file
│
└── .github/                          # 🔧 GitHub Configuration
    ├── dependabot.yml                #   Automated dependency updates
    └── workflows/
        ├── ci.yml                    #   Main CI: lint → test → coverage → security → build
        ├── pr-checks.yml             #   PR checks: static analysis, tests, dependency audit
        └── release.yml               #   CD release: verify → build → container → release → smoke test
```

### 中文

```
Multi-agent/                          # 项目根目录
├── main.py                           # 🚀 CLI 入口（Typer + Rich）
├── requirements.txt                  # Python 依赖清单
├── .env.example                      # 环境变量配置模板
├── .env                              # 本地环境配置（已加入 gitignore）
├── README.md                         # 本文件
├── Makefile                          # 开发者命令（test, lint, build 等）
├── cliff.toml                        # 变更日志生成器配置
├── Dockerfile                        # 多阶段 Docker 构建
├── docker-compose.yml                # Docker Compose 配置
├── docker-entrypoint.sh              # Docker 容器入口
├── .pre-commit-config.yaml           # 预提交钩子
│
├── config/
│   ├── __init__.py
│   └── team_config.py                # 🎯 核心配置：角色定义、工作流、LLM 设置
│
├── agents/
│   ├── __init__.py
│   ├── base.py                       # 🔧 SEAgent 基类（MAF 封装）
│   ├── product_owner.py              # 📋 产品负责人：需求分析、用户故事、待办事项管理
│   ├── architect.py                  # 🏗️ 架构师：系统设计、技术选型
│   ├── developer.py                  # 💻 开发者：代码实现、功能开发
│   ├── code_reviewer.py              # 🔍 代码审查员：代码质量、安全审计
│   ├── qa_engineer.py                # 🧪 QA 工程师：测试策略、测试用例
│   └── devops_engineer.py            # 🚀 DevOps 工程师：CI/CD、基础设施
│
├── orchestrator/
│   ├── __init__.py
│   ├── workflows.py                  # 🔄 三种工作流模式实现
│   └── team_orchestrator.py          # 🎯 中央协调器 API
│
├── tools/
│   └── __init__.py                   # 🛠️ 共享工具函数
│
├── tests/
│   ├── test_agents.py                # 智能体创建与方法测试
│   ├── test_orchestrator.py          # 编排器测试
│   └── test_tools.py                 # 工具函数测试
│
├── team_outputs/                     # 📊 自动生成的工作流输出（JSON）
├── scripts/                          # 构建脚本
├── terraform/                        # ☁️ 基础设施即代码（AWS ECS）
└── .github/                          # 🔧 GitHub CI/CD 配置
```

---

## 🔧 Customization Guide | 自定义指南

### English

#### 1. Adding a New Agent Role

**Step 1: Define the role in `config/team_config.py`**

```python
# Add to the ROLES dictionary
"data_engineer": AgentRole(
    name="Data Engineer",
    icon="📊",
    description="Data pipeline design and ETL implementation",
    system_prompt="""You are a Senior Data Engineer with 10+ years of experience.
Your expertise includes:
- Designing scalable data pipelines (batch & streaming)
- ETL/ELT processes with Apache Spark, Airflow, dbt
- Data warehouse modeling (Star Schema, Data Vault)
- SQL optimization and query tuning
- Data quality frameworks and monitoring

For every task, provide:
1. Architecture overview with data flow
2. Pipeline code or configuration
3. Data quality checks
4. Performance optimization recommendations
""",
)
```

2. Create the agent class in `agents/`:
```python
"""
Data Engineer Agent — Data pipeline design and ETL implementation.
"""

from agents.base import SEAgent


class DataEngineer(SEAgent):
    """Specialized agent for data engineering tasks."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="data_engineer", model=model)

    async def design_pipeline(self, requirements: str) -> str:
        """Design a data pipeline based on requirements."""
        task = f"""Design a complete data pipeline:

Requirements:
{requirements}

Provide:
1. Pipeline Architecture — Source → Processing → Storage → Consumption
2. Technology Selection with rationale
3. Data model and schema design
4. Orchestration and scheduling
5. Monitoring and alerting setup
6. Cost estimation"""
        return await self.run(task)

    async def create_etl(self, source: str, target: str) -> str:
        """Create ETL code for a specific source-to-target transformation."""
        task = f"""Create ETL code:

Source: {source}
Target: {target}

Provide production-ready ETL code with error handling, logging, and monitoring."""
        return await self.run(task)
```

**Step 3: Update `agents/__init__.py`**

```python
from agents.data_engineer import DataEngineer
```

**Step 4: Register in workflows (optional)**

```python
# In config/team_config.py
WORKFLOWS = {
    # ... existing workflows ...
    "data_pipeline": {
        "name": "Data Pipeline Design",
        "description": "Requirements → Data Architecture → ETL Implementation → Testing",
        "roles": ["product_owner", "data_engineer", "qa_engineer"],
    },
}
```

#### 2. Adding a New Workflow Pattern

Add your pattern to `orchestrator/workflows.py`:

```python
async def parallel_workflow(
    task: str,
    team: dict[str, SEAgent],
    parallel_groups: list[list[str]] | None = None,
) -> dict[str, Any]:
    """Execute multiple stages in parallel."""
    import asyncio

    if parallel_groups is None:
        # Default: Dev + QA work in parallel after Architecture
        parallel_groups = [
            ["product_owner"],
            ["architect"],
            ["developer", "qa_engineer"],  # Parallel
            ["code_reviewer", "devops_engineer"],  # Parallel
        ]

    results = {}
    for group in parallel_groups:
        # Run all agents in this group concurrently
        tasks = []
        for role_key in group:
            if role_key in team:
                tasks.append(team[role_key].run(task))
        group_results = await asyncio.gather(*tasks)
        for role_key, output in zip(group, group_results):
            results[role_key] = output

    return results
```

Then register it in `orchestrator/team_orchestrator.py`:

```python
from orchestrator.workflows import parallel_workflow  # Add import

class TeamOrchestrator:
    async def run(self, task, workflow="sequential", ...):
        # ... existing code ...
        elif workflow == "parallel":
            result = await parallel_workflow(task, self.team)
```

#### 3. Adding Custom Tools

Edit `tools/__init__.py`:

```python
def analyze_dependencies(path: str = ".") -> str:
    """Analyze project dependencies."""
    import subprocess
    result = subprocess.run(
        ["pipdeptree", "-p", path],
        capture_output=True, text=True, timeout=30
    )
    return result.stdout

# Register in TOOL_DEFINITIONS
TOOL_DEFINITIONS.append(
    FunctionTool(
        name="analyze_dependencies",
        description="Analyze project dependency tree",
        func=analyze_dependencies,
        input_model={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Project path"},
            },
            "required": [],
        },
    )
)
```

#### 4. Customizing System Prompts

Edit individual agent prompts in `config/team_config.py` or override at runtime:

```python
from agents.developer import Developer

# Custom model and temperature
dev = Developer(model="gpt-4-turbo")

# Override the system prompt at runtime (bypassing config)
dev.agent.instructions = """You are a Senior Rust Developer...
[Your custom prompt here]"""
```

### 中文

#### 1. 添加新的智能体角色

**第一步：在 `config/team_config.py` 中定义角色**

```python
# 在 ROLES 字典中添加
"data_engineer": AgentRole(
    name="数据工程师",
    icon="📊",
    description="数据管道设计和 ETL 实现",
    system_prompt="""你是一位拥有 10 年以上经验的高级数据工程师。
你的专长包括：
- 设计可扩展的数据管道（批处理和流处理）
- 使用 Apache Spark、Airflow、dbt 进行 ETL/ELT 开发
- 数据仓库建模（星型模型、Data Vault）
- SQL 优化和查询调优
- 数据质量框架和监控

对每个任务提供：
1. 包含数据流的架构概览
2. 管道代码或配置
3. 数据质量检查
4. 性能优化建议
""",
)
```

**第二步：在 `agents/data_engineer.py` 中创建智能体类**

```python
"""
Data Engineer Agent — Data pipeline design and ETL implementation.
"""

from agents.base import SEAgent


class DataEngineer(SEAgent):
    """Specialized agent for data engineering tasks."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__(role_key="data_engineer", model=model)

    async def design_pipeline(self, requirements: str) -> str:
        """Design a data pipeline based on requirements."""
        task = f"""Design a complete data pipeline:

Requirements:
{requirements}

Provide:
1. Pipeline Architecture — Source → Processing → Storage → Consumption
2. Technology Selection with rationale
3. Data model and schema design
4. Orchestration and scheduling
5. Monitoring and alerting setup
6. Cost estimation"""
        return await self.run(task)

    async def create_etl(self, source: str, target: str) -> str:
        """Create ETL code for a specific source-to-target transformation."""
        task = f"""Create ETL code:

Source: {source}
Target: {target}

Provide production-ready ETL code with error handling, logging, and monitoring."""
        return await self.run(task)
```

**Step 3: Update `agents/__init__.py`**

```python
from agents.data_engineer import DataEngineer
```

**Step 4: Register in workflows (optional)**

```python
# In config/team_config.py
WORKFLOWS = {
    # ... existing workflows ...
    "data_pipeline": {
        "name": "Data Pipeline Design",
        "description": "Requirements → Data Architecture → ETL Implementation → Testing",
        "roles": ["product_owner", "data_engineer", "qa_engineer"],
    },
}
```

#### 2. Adding a New Workflow Pattern

Add your pattern to `orchestrator/workflows.py`:

```python
async def parallel_workflow(
    task: str,
    team: dict[str, SEAgent],
    parallel_groups: list[list[str]] | None = None,
) -> dict[str, Any]:
    """Execute multiple stages in parallel."""
    import asyncio

    if parallel_groups is None:
        # Default: Dev + QA work in parallel after Architecture
        parallel_groups = [
            ["product_owner"],
            ["architect"],
            ["developer", "qa_engineer"],  # Parallel
            ["code_reviewer", "devops_engineer"],  # Parallel
        ]

    results = {}
    for group in parallel_groups:
        # Run all agents in this group concurrently
        tasks = []
        for role_key in group:
            if role_key in team:
                tasks.append(team[role_key].run(task))
        group_results = await asyncio.gather(*tasks)
        for role_key, output in zip(group, group_results):
            results[role_key] = output

    return results
```

Then register it in `orchestrator/team_orchestrator.py`:

```python
from orchestrator.workflows import parallel_workflow  # Add import

class TeamOrchestrator:
    async def run(self, task, workflow="sequential", ...):
        # ... existing code ...
        elif workflow == "parallel":
            result = await parallel_workflow(task, self.team)
```

#### 3. Adding Custom Tools

Edit `tools/__init__.py`:

```python
def analyze_dependencies(path: str = ".") -> str:
    """Analyze project dependencies."""
    import subprocess
    result = subprocess.run(
        ["pipdeptree", "-p", path],
        capture_output=True, text=True, timeout=30
    )
    return result.stdout

# Register in TOOL_DEFINITIONS
TOOL_DEFINITIONS.append(
    FunctionTool(
        name="analyze_dependencies",
        description="Analyze project dependency tree",
        func=analyze_dependencies,
        input_model={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Project path"},
            },
            "required": [],
        },
    )
)
```

#### 4. Customizing System Prompts

Edit individual agent prompts in `config/team_config.py` or override at runtime:

```python
from agents.developer import Developer

# Custom model and temperature
dev = Developer(model="gpt-4-turbo")

# Override the system prompt at runtime (bypassing config)
dev.agent.instructions = """You are a Senior Rust Developer...
[Your custom prompt here]"""
```

### 中文

#### 1. 添加新的智能体角色

**第一步：在 `config/team_config.py` 中定义角色**

```python
# 在 ROLES 字典中添加
"data_engineer": AgentRole(
    name="数据工程师",
    icon="📊",
    description="数据管道设计和 ETL 实现",
    system_prompt="""你是一位拥有 10 年以上经验的高级数据工程师。
你的专长包括：
- 设计可扩展的数据管道（批处理和流处理）
- 使用 Apache Spark、Airflow、dbt 进行 ETL/ELT 开发
- 数据仓库建模（星型模型、Data Vault）
- SQL 优化和查询调优
- 数据质量框架和监控

对每个任务提供：
1. 包含数据流的架构概览
2. 管道代码或配置
3. 数据质量检查
4. 性能优化建议
""",
)
```

**第二步：在 `agents/data_engineer.py` 中创建智能体类**

```python
from agents.base import SEAgent

class DataEngineer(SEAgent):
    def __init__(self, model=None):
        super().__init__(role_key="data_engineer", model=model)

    async def design_pipeline(self, requirements: str) -> str:
        task = f"""根据需求设计完整的数据管道：\n\n{requirements}"""
        return await self.run(task)
```

**第三步：更新 `agents/__init__.py`**，导出新类

**第四步：在 WORKFLOWS 中注册（可选）**

#### 2. 添加新的工作流模式

在 `orchestrator/workflows.py` 中添加你的工作流实现，然后在 `team_orchestrator.py` 中注册。

#### 3. 添加自定义工具

在 `tools/__init__.py` 中添加函数并注册到 `TOOL_DEFINITIONS` 列表中。

#### 4. 自定义系统提示词

直接在 `config/team_config.py` 中编辑各角色的 `system_prompt`，或在运行时覆盖：

```python
dev = Developer(model="gpt-4-turbo")
dev.agent.instructions = "你是高级 Rust 开发者...[自定义提示词]"
```

---

## 🧪 Testing | 测试

### English

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=. --cov-report=term-missing

# Run specific test categories
pytest tests/test_agents.py -v        # Agent tests only
pytest tests/test_orchestrator.py -v  # Orchestrator tests only
pytest tests/test_tools.py -v         # Tool tests only

# Run with Makefile
make test        # All tests
make lint        # Lint checking
make security    # Security scanning
```

### 中文

```bash
# 安装测试依赖
pip install pytest pytest-asyncio

# 运行所有测试
pytest tests/ -v

# 带覆盖率运行
pytest tests/ -v --cov=. --cov-report=term-missing

# 运行特定测试类别
pytest tests/test_agents.py -v        # 仅智能体测试
pytest tests/test_orchestrator.py -v  # 仅编排器测试
pytest tests/test_tools.py -v         # 仅工具测试

# 使用 Makefile
make test        # 全部测试
make lint        # 代码检查
make security    # 安全扫描
```

---

## 🐳 Docker & Deployment | Docker 与部署

### English

```bash
# Build Docker image
docker build -t multi-agent-team .

# Run CLI in Docker
docker run --rm -it \
    -v "$(pwd)/.env:/app/.env" \
    multi-agent-team \
    python main.py run "Build a login system"

# Using Docker Compose
docker compose run --rm calculator --cli -c "2+3*4"

# Run tests in Docker
docker compose run --rm test

# Infrastructure as Code (AWS ECS Fargate)
cd terraform
terraform init
terraform plan -var="image_tag=v1.0.0"
terraform apply -var="image_tag=v1.0.0"
```

### 中文

```bash
# 构建 Docker 镜像
docker build -t multi-agent-team .

# 在 Docker 中运行 CLI
docker run --rm -it \
    -v "$(pwd)/.env:/app/.env" \
    multi-agent-team \
    python main.py run "构建登录系统"

# 使用 Docker Compose
docker compose run --rm calculator --cli -c "2+3*4"

# 在 Docker 中运行测试
docker compose run --rm test

# 基础设施即代码（AWS ECS Fargate）
cd terraform
terraform init
terraform plan -var="image_tag=v1.0.0"
terraform apply -var="image_tag=v1.0.0"
```

---

## 📊 Output Format | 输出格式

### English

All workflow results are automatically saved to `team_outputs/` as JSON files:

```json
{
  "task": "Build a user authentication system with JWT",
  "workflow": "sequential",
  "elapsed_seconds": 45.3,
  "timestamp": "2025-01-01T12:00:00",
  "results": {
    "product_owner": "## User Stories\n\n**Story 1: User Registration**\nAs a new user, I want to...\n\n### Acceptance Criteria\n```gherkin\nGiven a new user...\n```",
    "architect": "## System Architecture\n\n```\n┌─────────┐     ┌──────────┐\n│ Client  │────▶│ Auth API │\n└─────────┘     └──────────┘\n```\n\n### Technology Stack\n- **Runtime**: Python 3.12 + FastAPI\n- **Auth**: JWT (PyJWT) + bcrypt\n- **Database**: PostgreSQL...",
    "developer": "```python\n# main.py\nfrom fastapi import FastAPI, Depends, HTTPException\nfrom pydantic import BaseModel\n...\n```",
    "code_reviewer": "## Code Review Results\n\n### Score: 8/10\n\n### Findings\n- 🟡 **Warning**: Hardcoded JWT secret...\n- 🔵 **Suggestion**: Add rate limiting...",
    "qa_engineer": "## Test Strategy\n\n### Testing Pyramid\n- Unit Tests: 70%\n- Integration Tests: 20%\n- E2E Tests: 10%...",
    "devops_engineer": "## CI/CD Pipeline\n\n```yaml\nname: CI\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n...\n```"
  }
}
```

### 中文

所有工作流结果会自动保存到 `team_outputs/` 目录下的 JSON 文件中：

```json
{
  "task": "构建带 JWT 的用户认证系统",
  "workflow": "sequential",
  "elapsed_seconds": 45.3,
  "timestamp": "2025-01-01T12:00:00",
  "results": {
    "product_owner": "## 用户故事\n\n**故事 1：用户注册**\n作为新用户，我想要...",
    "architect": "## 系统架构\n\n```\n┌─────────┐     ┌──────────┐\n│ 客户端  │────▶│ 认证 API │\n└─────────┘     └──────────┘\n```",
    "developer": "```python\n# main.py\nfrom fastapi import FastAPI...\n```",
    "code_reviewer": "## 代码审查结果\n\n### 评分：8/10\n\n### 发现的问题\n- 🟡 **警告**：硬编码的 JWT 密钥...",
    "qa_engineer": "## 测试策略\n\n### 测试金字塔\n- 单元测试：70%\n- 集成测试：20%\n- E2E 测试：10%...",
    "devops_engineer": "## CI/CD 流水线\n\n```yaml\nname: CI\non: [push]\n...\n```"
  }
}
```

---

## ⚠️ Important Notes | 重要提示

### English

| Note | Description |
|------|-------------|
| 💰 **API Costs** | Each workflow run makes multiple LLM calls. A full cycle with all 6 agents makes 6+ calls. Monitor your API usage. |
| 🎯 **Model Quality** | Output quality depends heavily on the underlying LLM. GPT-4o or Claude Opus 4.x is recommended for production use. |
| 📏 **Context Limits** | Very large tasks may exceed model context windows. The system includes automatic truncation for inter-agent context passing, but very large codebases may need chunking. |
| ⏱️ **Rate Limits** | Group chat runs agents in parallel, making concurrent API calls. Ensure your API tier supports this. |
| 🔑 **API Keys** | Never commit your `.env` file. It is already in `.gitignore`. Use a secrets manager for team deployments. |
| 🧪 **Testing** | The tests verify code structure without making API calls. They are fast and safe to run anytime. |

### 中文

| 注意点 | 说明 |
|--------|------|
| 💰 **API 费用** | 每次工作流运行会多次调用 LLM。完整周期的 6 个智能体会产生 6 次以上的调用。请监控 API 使用量。 |
| 🎯 **模型质量** | 输出质量高度依赖底层 LLM。生产环境推荐使用 GPT-4o 或 Claude Opus 4.x。 |
| 📏 **上下文限制** | 超大任务可能超出模型上下文窗口。系统包含自动截断机制，但超大代码库可能需要分块处理。 |
| ⏱️ **速率限制** | 群聊模式并行运行智能体，会同时发起多个 API 调用。请确保你的 API 套餐支持并发。 |
| 🔑 **API 密钥** | 切勿提交 `.env` 文件。它已在 `.gitignore` 中。团队部署请使用密钥管理器。 |
| 🧪 **测试** | 测试只验证代码结构，不调用 API。可以随时安全运行。 |

---

## 🤝 Contributing | 贡献指南

### English

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`make test && make lint && make security`)
5. Commit using conventional commit messages (`feat:`, `fix:`, `docs:`, etc.)
6. Push and create a Pull Request

### 中文

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 进行修改
4. 运行测试 (`make test && make lint && make security`)
5. 使用约定式提交信息提交 (`feat:`, `fix:`, `docs:` 等)
6. 推送并创建 Pull Request

---

## 📚 References | 参考资料

### English

- [Microsoft Agent Framework (MAF)](https://github.com/microsoft/agent-framework) — The underlying framework for AI agent orchestration
- [MAF Python SDK Documentation](https://github.com/microsoft/agent-framework) — Agent creation, tool binding, session management
- [OpenAI API Documentation](https://platform.openai.com/docs/) — For OpenAI provider setup
- [Azure OpenAI Service](https://learn.microsoft.com/en-us/azure/ai-services/openai/) — For Azure provider setup
- [DeepSeek API](https://platform.deepseek.com/) — For DeepSeek provider setup
- [Typer](https://typer.tiangolo.com/) — CLI framework used in `main.py`
- [Rich](https://rich.readthedocs.io/) — Terminal formatting and display
- [Pydantic](https://docs.pydantic.dev/) — Data validation and settings management

### 中文

- [微软智能体框架 (MAF)](https://github.com/microsoft/agent-framework) — AI 智能体编排的底层框架
- [MAF Python SDK 文档](https://github.com/microsoft/agent-framework) — 智能体创建、工具绑定、会话管理
- [OpenAI API 文档](https://platform.openai.com/docs/) — OpenAI 提供商配置
- [Azure OpenAI 服务](https://learn.microsoft.com/zh-cn/azure/ai-services/openai/) — Azure 提供商配置
- [DeepSeek API](https://platform.deepseek.com/) — DeepSeek 提供商配置
- [Typer](https://typer.tiangolo.com/) — CLI 框架
- [Rich](https://rich.readthedocs.io/) — 终端格式化与展示
- [Pydantic](https://docs.pydantic.dev/) — 数据验证和设置管理

---

## 📄 License | 许可证

**MIT** — See [LICENSE](LICENSE) for details.

---

<div align="center">
  <p><strong>Built with ❤️ using Microsoft Agent Framework</strong></p>
  <p>
    <a href="https://github.com/microsoft/agent-framework">MAF</a> •
    <a href="#-project-overview--项目概述">English</a> •
    <a href="#-项目概述--project-overview">中文</a>
  </p>
</div>
