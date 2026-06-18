"""Command-line interface for Nero and Dori bots."""

import argparse
import sys

from bots.chat import ChatBot
from bots.client import create_openai_client
from bots.config import load_settings
from bots.memory import NullMessageStore, SQLiteMessageStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI AI chat bots powered by OpenAI via ProxyAPI.",
    )
    parser.add_argument(
        "-b",
        "--bot",
        choices=["nero", "dori"],
        required=True,
        help="Bot to run: nero (with memory) or dori (stateless).",
    )
    return parser


def create_chat_bot(bot_name: str) -> ChatBot:
    settings = load_settings()
    client = create_openai_client(settings)
    store = _create_store(bot_name, settings.db_path)
    return ChatBot(
        name=bot_name,
        client=client,
        store=store,
        model=settings.model,
    )


def _create_store(bot_name: str, db_path):
    if bot_name == "nero":
        return SQLiteMessageStore(db_path)
    return NullMessageStore()


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    try:
        bot = create_chat_bot(args.bot)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

    bot.run()


if __name__ == "__main__":
    main()
