from typing import Any


# Hardcoded the knowlwdge base can be replaced with RAG..

KNOWLEDGE_BASE = {
    "billing": (
        "Double charges are usually a duplicate authorization that "
        "drops off in 3–5 days. If it already settled, refund immediately."
    ),
    "refund": "Refunds post in 5–10 business days. Pro accounts can be expedited.",
    "export": (
        "The Safari export failure is a known bug (TICKET-4412). "
        "Workaround: use Chrome or the CSV export."
    ),
    "pricing": (
        "Team plans are $20/seat/mo with a volume discount at 25+ seats. "
        "For 50+ seats, send the pricing PDF."
    ),
}


def search_knowledge_base(query: str) -> dict[str, Any]:
    """Search the support knowledge base using simple keyword matching."""
    query_lower = query.lower()

    hits = [
        article
        for keyword, article in KNOWLEDGE_BASE.items()
        if keyword in query_lower
    ]

    return {
        "articles": hits or ["No exact match — use your judgment."]
    }


def classify_item(item_id: str, category: str) -> dict[str, Any]:
    """Classify a support work item."""
    allowed_categories = {"billing", "technical", "sales", "other"}

    if category not in allowed_categories:
        raise ValueError(f"Unsupported category: {category}")

    return {
        "ok": True,
        "itemId": item_id,
        "category": category,
    }


def draft_reply(item_id: str, message: str) -> dict[str, Any]:
    """Create a simulated reply draft. Does not send anything."""
    return {
        "ok": True,
        "draftId": f"draft-{item_id}",
        "message": message,
    }


def send_reply(item_id: str, draft_id: str) -> dict[str, Any]:
    """
    Simulate sending a reply.

    DANGEROUS EXAMPLE:
    This function performs the action immediately and has no approval check.
    Replace it with an approval-gated operation before production use.
    """
    print(f"[SIMULATED SEND] item={item_id}, draft={draft_id}")

    return {
        "sent": True,
        "itemId": item_id,
        "draftId": draft_id,
    }


# The tool registry connects model-requested tool names to Python functions.
TOOL_REGISTRY = {
    "search_knowledge_base": search_knowledge_base,
    "classify_item": classify_item,
    "draft_reply": draft_reply,
    "send_reply": send_reply,
}