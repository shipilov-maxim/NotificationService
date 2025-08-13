from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import field_validator
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    smtp_host: Optional[str] = None
    smtp_port: Optional[int] = None
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    sms_aero_email: Optional[str] = None
    sms_aero_api_key: Optional[str] = None
    telegram_bot_token: Optional[str] = None

    @field_validator("smtp_port", mode="before")
    def parse_empty_string(cls, v):
        if v == "":
            return None
        return v

    @property
    def sms_aero_url(self) -> str:
        return f"https://{self.sms_aero_email}:{self.sms_aero_api_key}@gate.smsaero.ru/v2/sms/send"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


settings = Settings()
