## NotificationService

Сервис для отправки уведомлений через Email, SMS и Telegram с повторными попытками и логированием.

---

- Установка

```bash
git clone https://github.com/shipilov-maxim/NotificationService
cd NotificationService
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

- Создайте .env по примеру .env.sample с настройками SMTP, SMS Aero и Telegram Bot:

- Использование
```bash
python main.py --message "Тестовое уведомление" --email user@example.com --sms 79001234567 --telegram 12345678
```
Можно указать любой набор каналов.