
import fastapi
from fastapi.responses import FileResponse

import smtplib
from email.mime.text import MIMEText
app = fastapi.FastAPI()

SMTP_HOST = "smtp.gmail.com"      # или smtp.yandex.ru, smtp.mail.ru
SMTP_PORT = 587                   # для TLS
SMTP_USER = "your@gmail.com"      # твоя почта
SMTP_PASSWORD = "app-password"    # пароль приложения, НЕ обычный!

# @celery.task
def send_email(to_email: str, subject: str, message: str):
    msg = MIMEText(message, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = to_email

    try:
        server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        raise fastapi.HTTPException(500, f"Email send failed: {e}")


@app.post("/send-email")
async def api_send_email(to: str, subject: str, text: str):
    send_email.delay(to, subject, text)
    return {"status": "sent"}
