import argparse
import sys
from strands_agent.agent import TextGenerationAgent, create_text_agent
from strands_agent.agentcore_app import app as agentcore_app
from strands_agent.evaluated_agent import EvaluatedAgent
from strands_agent.evaluation_schema import (
    DEFAULT_BENCHMARK_CASES,
    BenchmarkSummary,
    EvaluationCase,
    SingleEvaluationResult,
)

__all__ = [
    "TextGenerationAgent",
    "create_text_agent",
    "agentcore_app",
    "EvaluatedAgent",
    "EvaluationCase",
    "SingleEvaluationResult",
    "BenchmarkSummary",
    "DEFAULT_BENCHMARK_CASES",
    "main",
]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Text Generation Agent powered by Strands Agents and AWS Bedrock"
    )
    parser.add_argument(
        "query",
        nargs="*",
        help="User query to answer. If omitted, starts an interactive chat session.",
    )
    parser.add_argument(
        "--model",
        "-m",
        dest="model_id",
        default=None,
        help="AWS Bedrock model ID (e.g. 'us.anthropic.claude-3-5-sonnet-20241022-v2:0')",
    )
    parser.add_argument(
        "--region",
        "-r",
        dest="region_name",
        default=None,
        help="AWS region (e.g. 'us-east-1', 'us-west-2')",
    )
    parser.add_argument(
        "--system-prompt",
        "-s",
        dest="system_prompt",
        default=None,
        help="Custom system prompt to guide agent behavior",
    )
    parser.add_argument(
        "--temperature",
        "-t",
        type=float,
        default=None,
        help="Sampling temperature (e.g. 0.7)",
    )

    args = parser.parse_args()

    print("Initializing Strands Agent with AWS Bedrock...")
    try:
        agent = TextGenerationAgent(
            model_id=args.model_id,
            region_name=args.region_name,
            system_prompt=args.system_prompt,
            temperature=args.temperature,
        )
        active_model = agent.agent.model.config.get("model_id")
        active_region = agent.agent.model.client.meta.region_name
        print(f"Connected to Bedrock [Region: {active_region} | Model: {active_model}]")
    except Exception as e:
        print(f"Error initializing agent: {e}", file=sys.stderr)
        sys.exit(1)

    if args.query:
        query_text = " ".join(args.query)
        print(f"\nUser Query: {query_text}\n")
        try:
            response = agent.generate(query_text)
            print("Response:")
            print(response)
        except Exception as e:
            print(f"Error generating response: {e}", file=sys.stderr)
            sys.exit(1)
        return

    print("Agent is ready! (Type 'exit' or 'quit' to quit)\n" + "-" * 50)
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in {"exit", "quit", "q"}:
                print("Goodbye!")
                break

            response = agent.generate(user_input)
            print(f"\nAgent:\n{response}")
        except (KeyboardInterrupt, EOFError):
            print("\nSession ended.")
            break
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
