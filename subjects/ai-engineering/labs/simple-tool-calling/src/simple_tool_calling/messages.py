import json
from typing import Any

USER_ROLE = "user"


def user_message(content: Any) -> dict[str, Any]:
    return {"role": USER_ROLE, "content": content}


def tool_result_message(tool_use_id: str, output: dict[str, str]) -> dict[str, str]:
    return {
        "type": "tool_result",
        "tool_use_id": tool_use_id,
        "content": json.dumps(output),
    }


def assistant_message(content: str) -> dict[str, str]:
    return {"role": "assistant", "content": content}
