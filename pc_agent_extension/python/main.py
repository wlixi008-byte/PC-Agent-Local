"""Main entry point for PC Agent."""

import argparse
from agent import PCAgent
from model import ModelConfig


def main():
    """Main function to run PC Agent."""
    parser = argparse.ArgumentParser(description="PC Agent - Personal Computer Management Agent")
    parser.add_argument("task", nargs="?", help="Task description")
    parser.add_argument("--base-url", default="http://localhost:8000/v1", help="Model API base URL")
    parser.add_argument("--api-key", help="Model API key")
    parser.add_argument("--model", default="gpt-3.5-turbo", help="Model name")
    parser.add_argument("--lang", default="cn", choices=["cn", "en"], help="Language")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    # Create model config
    model_config = ModelConfig(
        base_url=args.base_url,
        api_key=args.api_key,
        model=args.model,
    )

    # Create agent
    agent = PCAgent(model_config=model_config)

    # Run task
    if args.task:
        result = agent.run(args.task)
        print(f"\n🎉 {result}")
    else:
        print("PC Agent is ready. Please provide a task description.")


if __name__ == "__main__":
    main()