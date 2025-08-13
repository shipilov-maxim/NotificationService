from abc import ABC, abstractmethod
from exceptions import ChannelSendError


class BaseChannel(ABC):
    """Абстрактный базовый канал отправки уведомлений."""

    @abstractmethod
    def send(self, recipient: str, message: str, **kwargs) -> bool:
        """Отправить сообщение. Должен вернуть True/False или бросить ChannelSendError."""
        raise NotImplementedError

    def _raise_error(self, recipient: str, error: Exception):
        raise ChannelSendError(f"Ошибка при отправке на {recipient}: {error}")
