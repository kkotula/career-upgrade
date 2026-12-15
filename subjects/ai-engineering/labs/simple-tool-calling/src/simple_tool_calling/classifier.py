from typing import Literal

from anthropic import Anthropic
from pydantic import BaseModel

from simple_tool_calling import messages

MODEL = "claude-haiku-5-5"
MAX_TOKENS = 1024
SYSTEM_PROMPT = ""


class TicketTriage(BaseModel):
    category: Literal["BILLING", "TECHNICAL"]
    urgency: Literal["LOW", "MEDIUM", "HIGH"]


class Classifier:
    def __init__(self, anthropic: Anthropic) -> None:
        self._client = anthropic

    def triage(self, text: str) -> TicketTriage:
        response = self._client.messages.parse(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=SYSTEM_PROMPT,
            messages=[messages.user_message(text)],
            output_format=TicketTriage,
        )

        return response.parsed_output
