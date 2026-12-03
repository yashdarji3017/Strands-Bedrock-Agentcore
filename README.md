<h1 align="center">Strands Agent</h1>

<p align="center">
  A production-ready AI text generation and evaluation platform built with <strong>Strands Agents</strong>, powered by <strong>Amazon Bedrock</strong>, and deployable to <strong>Amazon Bedrock AgentCore Runtime</strong>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/Strands_Agents-1.65+-009688.svg" alt="Strands Agents">
  <img src="https://img.shields.io/badge/AWS_Bedrock-Supported-FF9900.svg" alt="AWS Bedrock">
  <img src="https://img.shields.io/badge/AgentCore-Runtime-232F3E.svg" alt="AgentCore">
  <img src="https://img.shields.io/badge/Strands_Evals-1.10+-646CFF.svg" alt="Strands Evals">
  <img src="https://img.shields.io/badge/uv-Package_Manager-purple.svg" alt="uv">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

---

## Overview

Strands Agent is a production-grade AI agent system consisting of:

- **Strands Framework Core** — Fast, model-driven text generation powered by Amazon Bedrock foundation models (Claude, Nova, Llama).
- **Interactive CLI & Chat** — Multi-turn interactive conversational session and single-query command-line execution.
- **Strands Evals SDK Integration** — Comprehensive evaluation engine measuring accuracy, correctness, conciseness, and keyword coverage.
- **Amazon Bedrock AgentCore Runtime** — Serverless microVM deployment ready with CDK synthesis and Docker containerization.

---

## Features

### 🤖 Intelligent Text Generation
- Powered by the open-source Strands Agents framework (`strands-agents`)
- Native Amazon Bedrock provider (`BedrockModel`) with SigV4 and Bearer token auth support
- Flexible model configuration supporting Anthropic Claude, Amazon Nova, and Meta Llama models
- Multi-turn conversation handling and dynamic temperature/token limits

### 🧪 Integrated Evaluation Engine (Strands Evals SDK)
- Built-in evaluation schemas (`EvaluationCase`, `SingleEvaluationResult`, `BenchmarkSummary`)
- Specialized `EvaluatedAgent` for on-the-fly output testing and batch benchmark execution
- Multi-dimensional evaluators:
  - **Factual Match** — Ground truth answer verification
  - **Keyword Coverage** — Multi-keyword presence analysis
  - **Conciseness & Format** — Output length and constraint validation
  - **LLM-as-a-Judge** — Semantic accuracy and helpfulness scoring

### 🚀 Amazon Bedrock AgentCore Deployment
- Fully compatible with Amazon Bedrock AgentCore Runtime (`bedrock-agentcore`)
- Official `@aws/agentcore` CLI support with `agentcore dev` and `agentcore deploy`
- Production-ready Docker container setup for AWS ECS, ECR, and App Runner
- Local testing server on port 8080 with OpenTelemetry trace collection

### 🔐 Secure Environment Configuration
- Automated credential resolution via `python-dotenv`
- Supports AWS IAM credentials (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`)
- Supports Amazon Bedrock API Key bearer token authentication (`AWS_BEARER_TOKEN_BEDROCK`)
- Regional auto-discovery with fallback defaults

---

## Tech Stack

### Frameworks & Libraries
| Technology | Purpose |
|---|---|
| Python 3.12+ | Execution runtime |
| Strands Agents | Primary AI agent orchestration framework |
| Amazon Bedrock | Foundation model provider |
| Boto3 / Botocore | AWS SDK for Bedrock Runtime & Control APIs |
| Bedrock AgentCore | Serverless agent hosting runtime |
| Strands Evals SDK | Agent testing, scoring, and benchmarking |
| Pydantic v2 | Schema definition and data validation |
| uv | Fast Python package and dependency manager |
| Docker | Container packaging for production deployment |

---

## Project Structure

```text
Strands_Agent/
├── agentcore/
│   ├── agentcore.json          # AgentCore project & runtime configuration
│   ├── aws-targets.json        # AWS target accounts & deployment regions
│   └── cdk/                    # AWS CDK infrastructure synthesis files
│       ├── bin/cdk.ts          # CDK entrypoint
│       ├── lib/cdk-stack.ts    # CloudFormation stack definition
│       └── package.json        # CDK dependencies
├── src/
│   └── strands_agent/
│       ├── __init__.py         # Package exports & CLI chat interface
│       ├── agent.py            # Base TextGenerationAgent & BedrockModel setup
│       ├── agentcore_app.py    # Bedrock AgentCore Runtime HTTP entrypoint
│       ├── evaluated_agent.py  # Specialized agent with integrated evaluation
│       ├── evaluation_schema.py# Evaluation schemas, test cases & benchmarks
│       └── eval_suite.py       # Evaluation CLI runner & benchmark suite
├── eval_example.py             # Evaluation demo script
├── example.py                  # Basic text generation demo script
├── Dockerfile                  # Container build file
├── .dockerignore               # Container file exclusions
├── .env.example                # Environment variables template
├── .gitignore                  # Git tracking rules
├── pyproject.toml              # Dependencies & CLI entrypoints
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.12+
- AWS Account with Bedrock model access
- uv (Python package manager)
- Node.js 18+ (optional, for AgentCore CLI)

Install **uv**:

```bash
pip install uv
```

---

## Setup & Configuration

### 1. Install Dependencies

```bash
uv sync
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

```env
# AWS IAM Credentials
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_REGION=ap-south-1

# Optional Bedrock Model ID
BEDROCK_MODEL_ID=apac.amazon.nova-lite-v1:0
```

---

## Usage

### 1. Interactive Chat Mode

```bash
uv run strands-agent
```

### 2. Single Query via CLI

```bash
uv run strands-agent "What is the capital of India?"
```

Specify a custom model and region dynamically:
```bash
uv run strands-agent --model "apac.amazon.nova-lite-v1:0" --region "ap-south-1" "Explain agent workflows"
```

### 3. Python Script

```bash
uv run python example.py
```

Programmatic implementation:
```python
from strands_agent import TextGenerationAgent

agent = TextGenerationAgent()
response = agent.generate("What is quantum computing?")
print(response)
```

---

## Running Evaluations

### 1. Full Benchmark Suite via CLI

```bash
uv run strands-eval
```

### 2. Single Query Evaluation via CLI

```bash
uv run strands-eval --query "What is the capital of India?" --expected "New Delhi"
```

### 3. Programmatic Evaluation

```python
from strands_agent import EvaluatedAgent, EvaluationCase

agent = EvaluatedAgent()

cases = [
    EvaluationCase(
        name="math_check",
        input="What is 15 + 27? Provide only the number.",
        expected_output="42",
    )
]

summary = agent.run_benchmark(cases=cases)
print(f"Accuracy: {summary.accuracy_percentage:.1f}%")
```

Run the evaluation demo:
```bash
uv run python eval_example.py
```

---

## Deployment to Bedrock AgentCore

### 1. Local Development Server

```bash
agentcore dev
```

Test with curl:
```bash
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello world!"}'
```

### 2. Deploy to AWS Cloud

```bash
agentcore deploy --region ap-south-1
```

### 3. Docker Container Deployment

```bash
# Build Docker image
docker build -t strands-agent:latest .

# Run container locally
docker run -p 8080:8080 --env-file .env strands-agent:latest
```

---

## Architecture

```
┌────────────────────────────────────────────────────────┐
│                      Client Layer                      │
│     (Interactive CLI, Python API, AgentCore HTTP)      │
└───────────────────────────┬────────────────────────────┘
                            │
┌───────────────────────────▼────────────────────────────┐
│                    Strands Agent Core                  │
│  ┌────────────────────────┐  ┌──────────────────────┐  │
│  │  TextGenerationAgent   │  │   EvaluatedAgent     │  │
│  │   (Prompt & Memory)    │  │  (Strands Evals SDK) │  │
│  └───────────┬────────────┘  └──────────┬───────────┘  │
│              └────────────┬─────────────┘              │
│                           │                            │
│              ┌────────────▼────────────┐               │
│              │      BedrockModel       │               │
│              │  (SigV4 / Bearer Auth)  │               │
│              └────────────┬────────────┘               │
└───────────────────────────┼────────────────────────────┘
                            │ ConverseStream / Converse
┌───────────────────────────▼────────────────────────────┐
│                    Amazon Bedrock                      │
│     (Claude 3.5 / Amazon Nova / Inference Profiles)    │
└────────────────────────────────────────────────────────┘
```
