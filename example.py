from strands_agent import TextGenerationAgent

def main():
    agent = TextGenerationAgent(
        system_prompt="You are a helpful and concise assistant.",
    )

    query = "What are the key benefits of using AWS Bedrock for generative AI?"
    print(f"User: {query}\n")

    response = agent.generate(query)
    print(f"Agent Response:\n{response}")

if __name__ == "__main__":
    main()
