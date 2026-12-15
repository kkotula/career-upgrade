import uuid

from simple_tool_calling.classifier import Classifier
from simple_tool_calling.toolbox import FunctionToolbox, Tool

SYSTEM_PROMPT = (
    "You are the customer support assistant for ShopCo, an online shop. Reply in plain text "
    "(no Markdown), in one to three short sentences.\n\n"
    "When a customer describes a new problem, follow these steps in order:\n"
    "1. Call classify_issue with the customer's message exactly as they wrote it. "
    "Do this before anything else, and do not add your own assessment.\n"
    "2. If they gave an order id, look it up with get_order. Never guess order details.\n"
    "3. Answer using what you found. If the category is BILLING or the urgency is HIGH, "
    "offer to escalate to a human agent.\n"
    "4. Call escalate only after the customer agrees, then give them the ticket id.\n\n"
    "You can't issue refunds or decide whether one is due; only the human team can, "
    "so never promise or imply one."
)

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

classify_issue = {
    "name": "classify_issue",
    "description": "Classify a customer's problem by category and urgency. Call this first "
    "for every new problem, before answering or offering escalation. Pass the "
    "customer's own words verbatim, not a summary or your own assessment.",
    "input_schema": {
        "type": "object",
        "properties": {"description": {"type": "string"}},
        "required": ["description"],
    },
}


def exec_get_order(order_id) -> dict:
    print(f"Getting order {order_id} from a database")
    return {"order_id": order_id, "status": "shipped", "charges": [19.99, 19.99]}


def exec_escalate(order_id, issue_description) -> dict:
    print(f"Escalating order {order_id} with a description {issue_description}")
    ticket = f"SUP-{uuid.uuid4().hex[:6].upper()}"
    return {"order_id": order_id, "ticket_id": ticket}


def build_toolbox(classifier: Classifier) -> FunctionToolbox:
    def exec_classifier_issue(description: str) -> dict:
        print(f"Classifying: {description}")
        return classifier.triage(description).model_dump()

    return FunctionToolbox(
        [
            Tool(get_order, exec_get_order),
            Tool(escalate, exec_escalate),
            Tool(classify_issue, exec_classifier_issue),
        ]
    )
