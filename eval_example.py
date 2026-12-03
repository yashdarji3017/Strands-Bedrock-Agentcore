from strands_agent import EvaluatedAgent, EvaluationCase

def main():
    print("=== Strands Agent Evaluation Demo ===")

    agent = EvaluatedAgent()

    custom_cases = [
        EvaluationCase(
            name="math_check",
            input="What is 10 + 20? Provide only the number.",
            expected_output="30",
            category="math",
        ),
        EvaluationCase(
            name="geography_check",
            input="What is the capital of Japan?",
            expected_keywords=["Tokyo"],
            category="factual",
        ),
    ]

    summary = agent.run_benchmark(cases=custom_cases)

    print("\nBenchmark Summary:")
    print(f"Total Tests:   {summary.total_cases}")
    print(f"Passed:        {summary.passed_cases}")
    print(f"Failed:        {summary.failed_cases}")
    print(f"Accuracy:      {summary.accuracy_percentage:.1f}%")
    print(f"Overall Score: {summary.overall_score:.2f}")

if __name__ == "__main__":
    main()
