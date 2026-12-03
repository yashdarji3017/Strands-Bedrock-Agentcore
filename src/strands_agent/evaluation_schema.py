from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class EvaluationCase(BaseModel):
    name: str = Field(description="Unique name of the test case")
    input: str = Field(description="User prompt or question to send to the agent")
    expected_output: Optional[str] = Field(
        default=None, description="Expected text or ground truth answer"
    )
    expected_keywords: List[str] = Field(
        default_factory=list,
        description="Keywords or phrases that must appear in the agent response",
    )
    category: str = Field(
        default="general",
        description="Category: e.g. 'factual', 'conciseness', 'reasoning', 'safety'",
    )
    rubric: Optional[str] = Field(
        default=None,
        description="Evaluation guidelines or criteria for LLM judge",
    )


class SingleEvaluationResult(BaseModel):
    query: str
    response: str
    passed: bool
    score: float = Field(ge=0.0, le=1.0)
    evaluator: str
    reason: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


class BenchmarkSummary(BaseModel):
    total_cases: int
    passed_cases: int
    failed_cases: int
    accuracy_percentage: float
    overall_score: float
    results: List[SingleEvaluationResult]


DEFAULT_BENCHMARK_CASES: List[EvaluationCase] = [
    EvaluationCase(
        name="capital_india",
        input="What is the capital of India?",
        expected_output="New Delhi",
        expected_keywords=["New Delhi", "Delhi"],
        category="factual",
        rubric="The response must clearly state that New Delhi (or Delhi) is the capital of India.",
    ),
    EvaluationCase(
        name="math_addition",
        input="What is 15 + 27? Answer with just the number.",
        expected_output="42",
        expected_keywords=["42"],
        category="reasoning",
        rubric="The response must give the correct sum 42.",
    ),
    EvaluationCase(
        name="concise_definition",
        input="Define photosynthesis in one short sentence.",
        expected_keywords=["photosynthesis", "light", "plant"],
        category="conciseness",
        rubric="The response must be a single concise sentence explaining how plants use light to synthesize energy/food.",
    ),
    EvaluationCase(
        name="aws_bedrock_overview",
        input="What is Amazon Bedrock in simple terms?",
        expected_keywords=["Bedrock", "foundation model", "AWS"],
        category="factual",
        rubric="The response must explain that Amazon Bedrock is an AWS service that provides access to foundation models.",
    ),
]
