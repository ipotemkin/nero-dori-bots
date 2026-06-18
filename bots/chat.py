"""Interactive console chat loop."""

from openai import OpenAI

from bots.config import MAX_CONTEXT_MESSAGES
from bots.memory.base import ChatMessage, MessageStore

EXIT_COMMAND = "exit"
CLEAR_COMMAND = "/clear"
USER_PROMPT = "🧑 "
BOT_PROMPT = "🤖 "


class ChatBot:
    """Console chat bot backed by OpenAI and optional memory."""

    def __init__(
        self,
        name: str,
        client: OpenAI,
        store: MessageStore,
        model: str,
    ) -> None:
        self._name = name
        self._client = client
        self._store = store
        self._model = model
        self._messages: list[ChatMessage] = (
            store.load() if store.keeps_context else []
        )

    def run(self) -> None:
        """Start the interactive chat session."""
        self._print_welcome()
        while True:
            user_input = self._read_user_input()
            if user_input is None:
                break
            if self._should_exit(user_input):
                break
            if self._handle_clear(user_input):
                continue
            self._handle_message(user_input)

    def _print_welcome(self) -> None:
        print(f"{self._name.capitalize()} bot started.")
        print(f"Type '{EXIT_COMMAND}' or press Ctrl-C to quit.")
        if self._store.keeps_context and self._messages:
            print("Previous conversation context restored.")
        if self._name == "nero":
            print(f"Type '{CLEAR_COMMAND}' to clear saved context.")

    def _read_user_input(self) -> str | None:
        try:
            return input(USER_PROMPT).strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            return None

    def _should_exit(self, user_input: str) -> bool:
        return user_input.lower() == EXIT_COMMAND

    def _handle_clear(self, user_input: str) -> bool:
        if user_input != CLEAR_COMMAND or not self._store.keeps_context:
            return False
        self._messages.clear()
        self._store.clear()
        print("Context cleared.")
        return True

    def _handle_message(self, user_input: str) -> None:
        if self._store.keeps_context:
            self._handle_with_context(user_input)
            return
        self._handle_stateless(user_input)

    def _handle_with_context(self, user_input: str) -> None:
        self._messages.append({"role": "user", "content": user_input})
        self._trim_messages()
        reply = self._request_reply(self._messages)
        print(f"{BOT_PROMPT}{reply}")
        self._messages.append({"role": "assistant", "content": reply})
        self._trim_messages()
        self._store.save(self._messages)

    def _handle_stateless(self, user_input: str) -> None:
        messages = [{"role": "user", "content": user_input}]
        reply = self._request_reply(messages)
        print(f"{BOT_PROMPT}{reply}")

    def _trim_messages(self) -> None:
        if len(self._messages) > MAX_CONTEXT_MESSAGES:
            self._messages = self._messages[-MAX_CONTEXT_MESSAGES:]

    def _request_reply(self, messages: list[ChatMessage]) -> str:
        response = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
        )
        content = response.choices[0].message.content
        return content or ""
