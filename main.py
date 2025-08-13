import argparse
from service import NotificationService

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Сервис уведомлений")
    parser.add_argument("--message", required=True, help="Текст уведомления")
    parser.add_argument("--email", help="Email получателя")
    parser.add_argument("--sms", help="Номер телефона для SMS")
    parser.add_argument("--telegram", help="ID пользователя Telegram")
    args = parser.parse_args()

    recipients = {
        "EmailChannel": args.email,
        "SMSChannel": args.sms,
        "TelegramChannel": args.telegram
    }

    service = NotificationService()
    service.send_notification(recipients, args.message)
