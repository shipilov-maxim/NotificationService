class NotificationError(Exception):
    """Базовое исключение для ошибок уведомлений."""


class ChannelSendError(NotificationError):
    """Ошибка при отправке уведомления через канал."""
