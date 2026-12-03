import os
from typing import Optional
import boto3
from dotenv import load_dotenv
from strands import Agent
from strands.models.bedrock import BedrockModel

load_dotenv()

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, accurate, and concise AI assistant. "
    "Provide clear and direct answers to user queries."
)


def create_text_agent(
    model_id: Optional[str] = None,
    region_name: Optional[str] = None,
    system_prompt: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    access_key_id: Optional[str] = None,
    secret_access_key: Optional[str] = None,
    session_token: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Agent:
    resolved_access_key = (
        access_key_id
        or os.getenv("AWS_ACCESS_KEY_ID")
        or os.getenv("AWS_ACCESS_KEY")
    )
    resolved_secret_key = (
        secret_access_key
        or os.getenv("AWS_SECRET_ACCESS_KEY")
        or os.getenv("AWS_SECRET_KEY")
    )
    resolved_session_token = (
        session_token
        or os.getenv("AWS_SESSION_TOKEN")
    )
    resolved_api_key = (
        api_key
        or os.getenv("AWS_BEARER_TOKEN_BEDROCK")
        or os.getenv("BEDROCK_API_KEY")
    )

    resolved_region = (
        region_name
        or os.getenv("AWS_REGION")
        or os.getenv("AWS_DEFAULT_REGION")
        or "us-west-2"
    )

    resolved_model_id = (
        model_id
        or os.getenv("BEDROCK_MODEL_ID")
        or os.getenv("MODEL_ID")
        or os.getenv("AWS_BEDROCK_MODEL_ID")
    )

    session_kwargs = {"region_name": resolved_region}
    if resolved_access_key and resolved_secret_key:
        session_kwargs["aws_access_key_id"] = resolved_access_key
        session_kwargs["aws_secret_access_key"] = resolved_secret_key
        if resolved_session_token:
            session_kwargs["aws_session_token"] = resolved_session_token

    boto_session = boto3.Session(**session_kwargs)

    model_kwargs = {}
    if resolved_model_id:
        model_kwargs["model_id"] = resolved_model_id
    if temperature is not None:
        model_kwargs["temperature"] = temperature
    if max_tokens is not None:
        model_kwargs["max_tokens"] = max_tokens

    bedrock_model = BedrockModel(
        boto_session=boto_session,
        api_key=resolved_api_key,
        **model_kwargs,
    )

    agent = Agent(
        model=bedrock_model,
        system_prompt=system_prompt or DEFAULT_SYSTEM_PROMPT,
    )
    return agent


class TextGenerationAgent:
    def __init__(
        self,
        model_id: Optional[str] = None,
        region_name: Optional[str] = None,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        access_key_id: Optional[str] = None,
        secret_access_key: Optional[str] = None,
        session_token: Optional[str] = None,
        api_key: Optional[str] = None,
    ) -> None:
        self.agent = create_text_agent(
            model_id=model_id,
            region_name=region_name,
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            access_key_id=access_key_id,
            secret_access_key=secret_access_key,
            session_token=session_token,
            api_key=api_key,
        )

    def generate(self, query: str) -> str:
        if not query or not query.strip():
            return "Please provide a valid non-empty query."

        try:
            result = self.agent(query.strip())
            return str(result).strip()
        except Exception as exc:
            err_msg = str(exc)
            if "Operation not allowed" in err_msg:
                active_model = self.agent.model.config.get("model_id")
                active_region = self.agent.model.client.meta.region_name
                return (
                    f"AWS Bedrock Error (Operation not allowed):\n\n"
                    f"Bedrock returned 'Operation not allowed' for model '{active_model}' in region '{active_region}'.\n\n"
                    "Common reasons and solutions:\n"
                    "1. Model Access Not Granted: In the AWS Console, open Amazon Bedrock -> 'Model access' (in your region), "
                    "click 'Modify model access' and enable the model (e.g., Claude or Amazon Nova).\n"
                    "2. Explicit Model ID: Set BEDROCK_MODEL_ID in your .env file to a model you have enabled in your account.\n"
                    "3. New AWS Account: Brand-new AWS accounts often require account verification before Bedrock foundation model invocations are permitted."
                )
            if "AccessDeniedException" in err_msg or "Authentication failed" in err_msg:
                return (
                    f"AWS Bedrock Authentication Error: {exc}\n\n"
                    "Please check that your AWS credentials (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY) "
                    "or Bedrock API key (AWS_BEARER_TOKEN_BEDROCK) in your environment are valid, "
                    "and that model access is enabled in the specified region (AWS_REGION)."
                )
            raise
