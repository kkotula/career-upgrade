import uuid

from simple_tool_calling.toolbox import FunctionToolbox, Tool

SYSTEM_PROMPT = "You're a support agent for ShopCo. Be brief. Never promise refunds. When the user asks a question you cannot answer or makes a request you cannot handle, escalate to the human support"

get_order = {
    "name": "get_order",
    "description": "Look up an order's status and charges by order id",
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
    },
}

escalate = {
    "name": "escalate",
    "description": "Escalates and delegates the issue to human support. Call it only after the user has explicitly agreed to escalate.",
    "input_schema": {
        "type": "object",
        "properties": {
            "order_id": {"type": "string"},
            "issue_description": {"type": "string"},
        },
        "required": ["order_id", "issue_description"],
    },
}


def exec_get_order(order_id) -> dict:
    print(f"Getting order {order_id} from a database")
    return {"order_id": order_id, "status": "shipped", "charges": [19.99, 19.99]}


def exec_escalate(order_id, issue_description) -> dict:
    print(f"Escalating order {order_id} with a description {issue_description}")
    ticket = f"SUP-{uuid.uuid4().hex[:6].upper()}"
    return {"order_id": order_id, "ticket_id": ticket}


SHOPCO_TOOLBOX = FunctionToolbox(
    [
        Tool(get_order, exec_get_order),
        Tool(escalate, exec_escalate),
    ]
)
