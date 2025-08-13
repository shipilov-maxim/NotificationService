import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import settings
from logger import logger
from channels.base import BaseChannel
from exceptions import ChannelSendError


class EmailChannel(BaseChannel):
    def send(self, recipient: str, message: str, subject: str = "Уведомление") -> bool:
        logger.debug(f"[EmailChannel] Отправка на {recipient}")

        try:
            msg = MIMEMultipart("alternative")
            msg["From"] = settings.smtp_user
            msg["To"] = recipient
            msg["Subject"] = subject
            msg.attach(MIMEText(message, "html"))

            if settings.smtp_port == 465:
                server = smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port)
            else:
                server = smtplib.SMTP(settings.smtp_host, settings.smtp_port)
                server.starttls()

            with server:
                if settings.smtp_user and settings.smtp_password:
                    server.login(settings.smtp_user, settings.smtp_password)
                server.send_message(msg)

            logger.info(f"[EmailChannel] ✅ Отправлено на {recipient}")
            return True

        except Exception as e:
            logger.error(f"[EmailChannel] ❌ Ошибка: {e}")
            raise ChannelSendError(str(e))
