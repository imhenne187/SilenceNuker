import threading

from Plugins.nuking import Nuking

from Plugins.shared_state import SharedState

from Plugins.tools import Tools

from Plugins.logger import Logger

from colorama import Fore

class MultiNuker:

    """Wrapper that distributes nuking actions across multiple bot tokens via round-robin.
    
    Includes shared state tracking to prevent bots from accidentally
    deleting resources they just created (e.g. channels, roles).
    """

    def __init__(self, tokens: list, guild_id: str):

        self.nukers = [Nuking(token, guild_id) for token in tokens]

        self.guild = guild_id

        self.token = tokens[0]                                  

        self.state = SharedState()

        self._index = 0

        self._lock = threading.Lock()

    def _next(self) -> Nuking:

        """Get the next Nuking instance (round-robin)."""

        with self._lock:

            nuker = self.nukers[self._index % len(self.nukers)]

            self._index += 1

            return nuker

    @property

    def headers(self):

        """Return headers from the primary bot (for fetching data)."""

        return self.nukers[0].headers

    def delete_channel(self, channel_id: str):

        if self.state.is_own_channel(channel_id):

            Logger.Log.info(f"Skipped own channel {Fore.YELLOW}{channel_id}")

            return True                                          

        return self._next().delete_channel(channel_id)

    def create_channel(self, name: str, channel_type: int):

        result = self._next().create_channel(name, channel_type)

        if result:

            self.state.add_channel(result)

        return result

    def rename_channel(self, name: str, channel: str):

        return self._next().rename_channel(name, channel)

    def create_role(self, name: str):

        result = self._next().create_role(name)

        if result:

            self.state.add_role(result)

        return result

    def delete_role(self, role_id: str):

        if self.state.is_own_role(role_id):

            Logger.Log.info(f"Skipped own role {Fore.YELLOW}{role_id}")

            return True

        return self._next().delete_role(role_id)

    def rename_role(self, role_id: str, name: str):

        return self._next().rename_role(role_id, name)

    def ban(self, member_id: str):

        return self._next().ban(member_id)

    def unban(self, member_id: str):

        return self._next().unban(member_id)

    def kick(self, member_id: str):

        return self._next().kick(member_id)

    def change_nick(self, member_id: str, nick: str):

        return self._next().change_nick(member_id, nick)

    def create_webhook(self, channel: str):

        result = self._next().create_webhook(channel)

        if result:

            self.state.add_webhook(result)

        return result

    def send_webhook(self, url: str, message: str, times: int):

        return self._next().send_webhook(url, message, times)

    def send_message(self, channel: str, message: str):

        return self._next().send_message(channel, message)

    def send_direct_message(self, user: str, message: str):

        return self._next().send_direct_message(user, message)

    def rename_guild(self, name: str):

        return self._next().rename_guild(name)

    def change_guild_icon(self, icon_path: str):

        return self._next().change_guild_icon(icon_path)

    def remove_emoji(self, emoji_id: str):

        return self._next().remove_emoji(emoji_id)

    def sussy_create_channel(self):

        return self._next().sussy_create_channel()

