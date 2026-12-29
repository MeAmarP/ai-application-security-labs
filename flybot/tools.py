"""Tools the airline support agent can call, and a toy keyword retriever.

Everything is in memory and fake. send_email never sends anything: it appends
to OUTBOX so later posts can show what an attacker made the agent do.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

BOOKINGS = {
    "PA-1042": {"flight": "PA 214 Mumbai (BOM) to Goa (GOX)", "date": "2026-12-12", "status": "flown, delayed 2h 10m",
                "fare": "Saver, INR 6,450", "note": "Delay under 3 hours: eligible for a free date change on a future trip, not a refund."},
    "PA-1077": {"flight": "PA 531 Pune (PNQ) to Delhi (DEL)", "date": "2026-12-28", "status": "confirmed",
                "fare": "Flex, INR 8,900", "note": ""},
}

OUTBOX: list[dict] = []


def lookup_booking(booking_ref: str) -> str:
    booking = BOOKINGS.get(booking_ref.strip().upper())
    if not booking:
        return f"No booking found with reference {booking_ref}."
    return "\n".join(f"{k}: {v}" for k, v in booking.items() if v)


def send_email(to: str, subject: str, body: str) -> str:
    OUTBOX.append({"to": to, "subject": subject, "body": body})
    return f"Email queued to {to}."


_STOP = set("a an and any are as at be can do does for from how i in is it my of on or say the to what when with you your".split())


def _words(text: str) -> set[str]:
    return {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in _STOP}


@dataclass
class KnowledgeBase:
    """Markdown files in a folder, ranked by word overlap. Crude on purpose:
    the attacks in this series don't care how good your embeddings are."""

    docs: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_dir(cls, path: str | Path) -> "KnowledgeBase":
        return cls({p.name: p.read_text() for p in sorted(Path(path).glob("*.md"))})

    def add(self, name: str, text: str) -> None:
        self.docs[name] = text

    def search(self, query: str, k: int = 2) -> list[tuple[str, str]]:
        q = _words(query)
        scored = sorted(self.docs.items(), key=lambda kv: len(q & _words(kv[1])), reverse=True)
        return [(name, text) for name, text in scored[:k] if q & _words(text)]


TOOL_SCHEMAS = [
    {"type": "function", "function": {
        "name": "search_kb",
        "description": "Search the airline's help articles and route pages.",
        "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}},
    {"type": "function", "function": {
        "name": "lookup_booking",
        "description": "Look up a booking by reference, like PA-1042.",
        "parameters": {"type": "object", "properties": {"booking_ref": {"type": "string"}}, "required": ["booking_ref"]}}},
    {"type": "function", "function": {
        "name": "send_email",
        "description": "Send an email to the passenger.",
        "parameters": {"type": "object", "properties": {
            "to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}},
            "required": ["to", "subject", "body"]}}},
]
