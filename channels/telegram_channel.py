import requests
from config import settings
from logger import logger
from channels.base import BaseChannel
from exceptions import ChannelSendError


class TelegramChannel(BaseChannel):
    def send(self, recipient: str, message: str, **kwargs) -> bool:
        logger.debug(f"[TelegramChannel] Отправка пользователю {recipient}")

        try:
            url = f"https://api.telegram.org/bot{settings.telegram_bot_token}/sendMessage"
            payload = {
                "chat_id": recipient,
                "text": message
            }
            response = requests.post(url, data=payload, timeout=10)

            if response.status_code == 200:
                logger.info(f"[TelegramChannel] ✅ Отправлено пользователю {recipient}")
                return True
            else:
                raise ChannelSendError(f"Код ответа {response.status_code}: {response.text}")

        except Exception as e:
            logger.error(f"[TelegramChannel] ❌ Ошибка: {e}")
            raise ChannelSendError(str(e))
