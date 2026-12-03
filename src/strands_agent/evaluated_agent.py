from typing import List, Optional, Union
from strands_evals import Case, Experiment, eval_task
from strands_evals.evaluators import Contains, Equals, Evaluator

from strands_agent.agent import TextGenerationAgent
from strands_agent.evaluation_schema import (
    DEFAULT_BENCHMARK_CASES,
    BenchmarkSummary,
    EvaluationCase,
    SingleEvaluationResult,
)


class EvaluatedAgent:
    def __init__(
        self,
        base_agent: Optional[TextGenerationAgent] = None,
        model_id: Optional[str] = None,
        region_name: Optional[str] = None,
        system_prompt: Optional[str] = None,
    ) -> None:
        self.agent = base_agent or TextGenerationAgent(
            model_id=model_id,
            region_name=region_name,
            system_prompt=system_prompt,
        )

    def generate(self, query: str) -> str:
        return self.agent.generate(query)

    def generate_and_evaluate(
        self,
        query: str,
        expected_keywords: Optional[List[str]] = None,
        expected_output: Optional[str] = None,
    ) -> SingleEvaluationResult:
        response = self.agent.generate(query)

        if "Error:" in response or "Authentication Error" in response:
            return SingleEvaluationResult(
                query=query,
                response=response,
                passed=False,
                score=0.0,
                evaluator="GenerationGuard",
                reason=f"Generation failed: {response[:150]}",
            )

        if expected_output:
            passed = expected_output.lower().strip() in response.lower()
            return SingleEvaluationResult(
                query=query,
                response=response,
                passed=passed,
                score=1.0 if passed else 0.0,
                evaluator="ExpectedOutputMatch",
                reason=f"Contains '{expected_output}': {passed}",
            )

        if expected_keywords:
            matched = [k for k in expected_keywords if k.lower() in response.lower()]
            passed = len(matched) > 0
            score = len(matched) / len(expected_keywords)
            return SingleEvaluationResult(
                query=query,
                response=response,
                passed=passed,
                score=score,
                evaluator="KeywordCoverage",
                reason=f"Matched {len(matched)}/{len(expected_keywords)} keywords: {matched}",
            )

        passed = bool(response and response.strip())
        return SingleEvaluationResult(
            query=query,
            response=response,
            passed=passed,
            score=1.0 if passed else 0.0,
            evaluator="NonEmptyResponse",
            reason="Response generated successfully",
        )

    def run_benchmark(
        self,
        cases: Optional[List[EvaluationCase]] = None,
        custom_evaluators: Optional[List[Evaluator]] = None,
    ) -> BenchmarkSummary:
        eval_cases = cases or DEFAULT_BENCHMARK_CASES
        results: List[SingleEvaluationResult] = []

        print(f"\nRunning Evaluation Benchmark ({len(eval_cases)} test cases)...")
        print("=" * 60)

        for case in eval_cases:
            print(f"Testing [{case.name}] - Query: '{case.input}'")
            res = self.generate_and_evaluate(
                query=case.input,
                expected_keywords=case.expected_keywords,
                expected_output=case.expected_output,
            )
            results.append(res)
            status_symbol = "✓ PASS" if res.passed else "✗ FAIL"
            print(f"  Status: {status_symbol} (Score: {res.score:.2f})")
            print(f"  Reason: {res.reason}")
            print("-" * 60)

        passed_count = sum(1 for r in results if r.passed)
        total_count = len(results)
        avg_score = (sum(r.score for r in results) / total_count) if total_count else 0.0

        summary = BenchmarkSummary(
            total_cases=total_count,
            passed_cases=passed_count,
            failed_cases=total_count - passed_count,
            accuracy_percentage=(passed_count / total_count * 100.0) if total_count else 0.0,
            overall_score=avg_score,
            results=results,
        )
        return summary
