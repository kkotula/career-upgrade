"""Tools Claude can call: the Toolbox interface and a function-backed implementation."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class Tool:
    """One tool: the schema Claude sees, paired with the function that runs it."""

    schema: dict[str, Any]
    func: Callable[..., dict[str, Any]]

    @property
    def name(self) -> str:
        return self.schema["name"]


class Toolbox(Protocol):
    """Anything Conversation can use to offer tools to Claude and run them."""

    @property
    def schemas(self) -> list[dict[str, Any]]:
        """Tool definitions to send to the API."""
        ...

    def run(self, name: str, tool_input: dict[str, Any]) -> dict[str, Any]:
        """Run the named tool with Claude's input and return its result."""
        ...


class FunctionToolbox(Toolbox):
    """A toolbox backed by plain Python functions."""

    def __init__(self, tools: list[Tool]) -> None:
        self._tools = {tool.name: tool for tool in tools}

    @property
    def schemas(self) -> list[dict[str, Any]]:
        return [tool.schema for tool in self._tools.values()]

    def run(self, name: str, tool_input: dict[str, Any]) -> dict[str, Any]:
        if name not in self._tools:
            raise ValueError(f"unknown tool: {name}")
        return self._tools[name].func(**tool_input)
