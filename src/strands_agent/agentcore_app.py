from typing import Any
from bedrock_agentcore import BedrockAgentCoreApp
from strands_agent.agent import TextGenerationAgent

app = BedrockAgentCoreApp()
agent = TextGenerationAgent()


@app.entrypoint
def invoke(payload: Any, context: Any = None) -> dict[str, Any]:
    if isinstance(payload, dict):
        user_prompt = (
            payload.get("prompt")
            or payload.get("query")
            or payload.get("message")
            or ""
        )
    elif isinstance(payload, str):
        user_prompt = payload
    else:
        user_prompt = str(payload)

    response_text = agent.generate(user_prompt)
    return {
        "result": response_text,
    }


def run() -> None:
    app.run()


if __name__ == "__main__":
    run()
