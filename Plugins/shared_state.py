import threading

class SharedState:

    """Thread-safe shared state tracker for multi-bot coordination.
    
    Tracks resources created during the current session so bots
    don't accidentally delete their own freshly created resources.
    """

    def __init__(self):

        self._lock = threading.Lock()

        self._created_channels = set()

        self._created_roles = set()

        self._created_webhooks = set()

    def add_channel(self, channel_id: str):

        with self._lock:

            self._created_channels.add(str(channel_id))

    def is_own_channel(self, channel_id: str) -> bool:

        with self._lock:

            return str(channel_id) in self._created_channels

    def remove_channel(self, channel_id: str):

        with self._lock:

            self._created_channels.discard(str(channel_id))

    def add_role(self, role_id: str):

        with self._lock:

            self._created_roles.add(str(role_id))

    def is_own_role(self, role_id: str) -> bool:

        with self._lock:

            return str(role_id) in self._created_roles

    def remove_role(self, role_id: str):

        with self._lock:

            self._created_roles.discard(str(role_id))

    def add_webhook(self, webhook_url: str):

        with self._lock:

            self._created_webhooks.add(webhook_url)

    def is_own_webhook(self, webhook_url: str) -> bool:

        with self._lock:

            return webhook_url in self._created_webhooks

    def stats(self) -> dict:

        with self._lock:

            return {

                "channels": len(self._created_channels),

                "roles": len(self._created_roles),

                "webhooks": len(self._created_webhooks),

            }

    def clear(self):

        with self._lock:

            self._created_channels.clear()

            self._created_roles.clear()

            self._created_webhooks.clear()

