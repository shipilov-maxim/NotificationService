import time
from logger import logger
from config import settings
from channels.email_channel import EmailChannel
from channels.sms_channel import SMSChannel
from channels.telegram_channel import TelegramChannel
from exceptions import ChannelSendError


class NotificationService:
    def __init__(self, max_retries: int = 3, retry_delay: float = 1.5):
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.channels = {}
        self._setup_channels()

    def _setup_channels(self):
        """Создаёт доступные каналы на основе настроек и env-переменных"""
        if settings.smtp_host and settings.smtp_port and settings.smtp_user and settings.smtp_password:
            self.channels["EmailChannel"] = EmailChannel()
        else:
            logger.warning("[Config] Канал Email недоступен — отсутствуют настройки SMTP")

        if settings.sms_aero_email and settings.sms_aero_api_key:
            self.channels["SMSChannel"] = SMSChannel()
        else:
            logger.warning("[Config] Канал SMS недоступен — отсутствуют API-данные SMS Aero")

        if settings.telegram_bot_token:
            self.channels["TelegramChannel"] = TelegramChannel()
        else:
            logger.warning("[Config] Канал Telegram недоступен — отсутствует BOT TOKEN")

    def send_notification(self, recipient_data: dict, message: str) -> bool:
        """Пытается отправить уведомление через все доступные каналы."""
        used_channels = {
            ch_name: ch_instance
            for ch_name, ch_instance in self.channels.items()
            if recipient_data.get(ch_name)
        }

        if not used_channels:
            logger.error("[Service] ❌ Нет доступных каналов для отправки")
            return False

        logger.info("Будут использованы каналы:")
        for ch_name in used_channels:
            logger.info(f"  - {ch_name.replace('Channel', '')}")

        for attempt in range(1, self.max_retries + 1):
            logger.info(f"=== Попытка {attempt}/{self.max_retries} ===")

            for ch_name, ch_instance in list(used_channels.items()):
                recipient = recipient_data.get(ch_name)
                logger.info(f"[Service] Попытка {attempt} через {ch_name.replace('Channel', '')}...")

                try:
                    success = ch_instance.send(recipient, message)
                    if success:
                        logger.success(f"[Service] ✅ Доставлено через {ch_name.replace('Channel', '')} ({recipient})")
                        return True
                    else:
                        logger.warning(f"[Service] ❌ Не удалось через {ch_name.replace('Channel', '')} ({recipient})")
                except ChannelSendError as e:
                    logger.warning(f"[Service] ❌ Не удалось через {ch_name.replace('Channel', '')} ({recipient}) — {e}")

                time.sleep(self.retry_delay)

        logger.error("[Service] ❌ Все попытки доставки провалились")
        return False
