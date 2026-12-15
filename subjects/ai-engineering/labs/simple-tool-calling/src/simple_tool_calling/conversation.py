import json

from anthropic import Anthropic

from simple_tool_calling.messages import assistant_message, user_message
from simple_tool_calling.toolbox import Toolbox

MODEL = "claude-haiku-5-5"
MAX_TOKENS = 2000


class Conversation:
    def __init__(
        self, client: Anthropic, user_id: str, toolbox: Toolbox, system_prompt: str
    ) -> None:
        self._client: Anthropic = client
        self._history: list = []
        self._user_id: str = user_id
        self._toolbox: Toolbox = toolbox
        self._metadata: dict[str, str] = {"user_id": user_id}
        self._system_prompt: str = system_prompt

    def send(self, text: str) -> str:
        self._history.append({"role": "user", "content": text})

        while True:
            response = self._client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=self._system_prompt,
                tools=self._toolbox.schemas,
                messages=self._history,
                metadata=self._metadata,
            )

            self._history.append(assistant_message(response.content))

            if response.stop_reason != "tool_use":
                parts: list[str] = []
                for block in response.content:
                    if block.type == "text":
                        parts.append(block.text)
                return "\n".join(parts)

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = self._toolbox.run(block.name, block.input)
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": json.dumps(result),
                        }
                    )
            self._history.append(user_message(tool_results))
