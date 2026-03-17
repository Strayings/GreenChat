from endstone import ColorFormat
from endstone.event import PlayerChatEvent, event_handler
from endstone.plugin import Plugin


class GreenChatPlugin(Plugin):
    api_version = "0.11"

    def on_load(self) -> None:
        self.logger.info("Loading Green Chat...")

    def on_enable(self) -> None:
        self.register_events(self)
        self.logger.info("Green Chat enabled.")

    def on_disable(self) -> None:
        self.logger.info("Green Chat disabled.")

    @event_handler
    def on_player_chat(self, event: PlayerChatEvent) -> None:
        if not event.message.startswith(">"):
            return

        colored_message_slot = f"{ColorFormat.GREEN}{{1}}{ColorFormat.RESET}"
        if "{1}" in event.format:
            event.format = event.format.replace("{1}", colored_message_slot, 1)
            return

        event.message = f"{ColorFormat.GREEN}{event.message}{ColorFormat.RESET}"
