import httpx
from config import settings
from logger import logger
from channels.base import BaseChannel
from exceptions import ChannelSendError


class SMSChannel(BaseChannel):
    def send(self, recipient: str, message: str, **kwargs) -> bool:
        logger.debug(f"[SMSChannel] Отправка на {recipient}")

        try:
            sms_url = settings.sms_aero_url
            body = {
                "number": recipient,
                "text": f"Уведомление - {message}",
                "sign": "SMS Aero"
            }
            with httpx.Client(timeout=10) as client:
                response = client.post(sms_url, json=body)
                if response.status_code == 200:
                    result = response.json()
                    if result.get("success", False):
                        logger.info(f"SMS успешно отправлено на {recipient}")
                        return True
                    else:
                        logger.error(f"Ошибка SMS Aero: {result}")
                        return False
                else:
                    logger.error(f"HTTP ошибка SMS Aero: {response.status_code} {response.text}")
                    return False

        except Exception as e:
            logger.error(f"[SMSChannel] ❌ Ошибка: {e}")
            raise ChannelSendError(str(e))
