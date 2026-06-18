"""Conversation memory abstractions."""

from abc import ABC, abstractmethod
from typing import TypedDict


class ChatMessage(TypedDict):
    """OpenAI chat message."""

    role: str
    content: str


class MessageStore(ABC):
    """Storage for chat context."""

    @property
    @abstractmethod
    def keeps_context(self) -> bool:
        """Whether prior messages are sent to the model."""

    @abstractmethod
    def load(self) -> list[ChatMessage]:
        """Return stored messages in chronological order."""

    @abstractmethod
    def save(self, messages: list[ChatMessage]) -> None:
        """Replace stored messages with the given list."""

    @abstractmethod
    def clear(self) -> None:
        """Remove all stored messages."""
