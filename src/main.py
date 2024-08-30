from bot import DiscordBot

from src.bot import AskAICommand, SummarizeCommand
from src.core.config import get_settings


def main() -> None:
    settings = get_settings()
    initialize = DiscordBot(settings, AskAICommand(), SummarizeCommand())
    initialize.register_commands()
    initialize()


if __name__ == "__main__":
    main()
