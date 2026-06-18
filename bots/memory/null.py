"""Stateless memory for bots without context."""

from bots.memory.base import ChatMessage, MessageStore


class NullMessageStore(MessageStore):
    """Memory store that keeps no conversation history."""

    @property
    def keeps_context(self) -> bool:
        return False

    def load(self) -> list[ChatMessage]:
        return []

    def save(self, messages: list[ChatMessage]) -> None:
        pass

    def clear(self) -> None:
        pass
