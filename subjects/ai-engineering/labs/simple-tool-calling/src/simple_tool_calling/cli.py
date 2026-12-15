import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv

from simple_tool_calling.classifier import Classifier
from simple_tool_calling.conversation import Conversation
from simple_tool_calling.shopco import (
    SYSTEM_PROMPT,
    build_toolbox,
)


def main() -> None:

    load_dotenv(verbose=True)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Please set ANTHROPIC_API_KEY environment variable")

    client = Anthropic(api_key=api_key)

    classifier = Classifier(client)
    conversation = Conversation(
        client, "lab-user-1", build_toolbox(classifier), SYSTEM_PROMPT
    )
    while True:
        try:
            user_input = input("you > ").strip()
        except EOFError, KeyboardInterrupt:
            break

        if user_input.lower() in ("exit", "quit"):
            sys.exit("The user left the session")

        llm_response = conversation.send(user_input)
        print(f"LLM > {llm_response}")


if __name__ == "__main__":
    main()
