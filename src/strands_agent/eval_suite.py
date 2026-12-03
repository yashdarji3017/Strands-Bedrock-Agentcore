import argparse
import sys
from strands_evals import Case, Experiment, eval_task
from strands_evals.evaluators import Contains, Equals

from strands_agent.evaluated_agent import EvaluatedAgent
from strands_agent.evaluation_schema import DEFAULT_BENCHMARK_CASES


def run_experiment_suite(agent: EvaluatedAgent) -> None:
    print("\nRunning Strands Evals SDK Experiment Suite...")
    print("=" * 60)

    eval_cases = [
        Case(
            name=c.name,
            input=c.input,
            expected_output=c.expected_output or (c.expected_keywords[0] if c.expected_keywords else ""),
        )
        for c in DEFAULT_BENCHMARK_CASES
    ]

    @eval_task()
    def agent_task(case: Case) -> str:
        prompt = case.input if isinstance(case.input, str) else str(case.input)
        return agent.generate(prompt)

    evaluators = [
        Contains(value="Delhi", name="contains_delhi"),
    ]

    exp = Experiment(cases=eval_cases[:1], evaluators=evaluators)
    report = exp.run_evaluations(agent_task)

    print("\nStrands Evals Report:")
    print(f"Overall Score: {report.overall_score}")
    print(f"Test Passes: {report.test_passes}")
    print(f"Reasons: {report.reasons}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run evaluation benchmarks on the Strands Agent using Strands Evals SDK"
    )
    parser.add_argument(
        "--query",
        "-q",
        default=None,
        help="Evaluate a single ad-hoc query",
    )
    parser.add_argument(
        "--expected",
        "-e",
        default=None,
        help="Expected answer or keyword for the single query",
    )
    parser.add_argument(
        "--model",
        "-m",
        default=None,
        help="Bedrock model ID override",
    )
    parser.add_argument(
        "--region",
        "-r",
        default=None,
        help="AWS region override",
    )

    args = parser.parse_args()

    print("Initializing Evaluated Strands Agent...")
    try:
        agent = EvaluatedAgent(
            model_id=args.model_id,
            region_name=args.region_name,
        )
    except Exception as e:
        print(f"Error initializing agent: {e}", file=sys.stderr)
        sys.exit(1)

    if args.query:
        print(f"\nEvaluating Query: '{args.query}'")
        expected_kw = [args.expected] if args.expected else None
        result = agent.generate_and_evaluate(
            query=args.query,
            expected_keywords=expected_kw,
            expected_output=args.expected,
        )
        print(f"Response:\n{result.response}\n")
        print(f"Passed: {result.passed} | Score: {result.score:.2f}")
        print(f"Evaluator: {result.evaluator}")
        print(f"Reason: {result.reason}")
        return

    summary = agent.run_benchmark()
    print("\n" + "=" * 60)
    print("BENCHMARK SUMMARY")
    print("=" * 60)
    print(f"Total Cases:     {summary.total_cases}")
    print(f"Passed Cases:    {summary.passed_cases}")
    print(f"Failed Cases:    {summary.failed_cases}")
    print(f"Accuracy:        {summary.accuracy_percentage:.1f}%")
    print(f"Overall Score:   {summary.overall_score:.2f}")
    print("=" * 60)


if __name__ == "__main__":
    main()
