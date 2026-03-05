"""
Проверка подлинности initData от Telegram Web App.
Алгоритм: https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app
"""
import hmac
import hashlib
from urllib.parse import parse_qsl

from app.config import settings


def validate_telegram_init_data(init_data: str) -> bool:
    """
    Проверяет, что строка initData подписана Telegram и не подделана.
    secret_key = HMAC-SHA256(bot_token, "WebAppData");
    hash должен совпадать с HMAC-SHA256(secret_key, data_check_string).
    """
    if not init_data or not settings.telegram_bot_token:
        return False

    try:
        params = dict(parse_qsl(init_data, keep_blank_values=True))
        hash_from_telegram = params.pop("hash", None)
        if not hash_from_telegram:
            return False

        # data_check_string: все поля кроме hash, отсортированные по ключу, key=value через \n
        data_check_string = "\n".join(
            f"{k}={v}" for k, v in sorted(params.items())
        )

        # secret_key = HMAC-SHA256(key="WebAppData", msg=bot_token)
        secret_key = hmac.new(
            b"WebAppData",
            settings.telegram_bot_token.encode(),
            hashlib.sha256,
        ).digest()

        computed_hash = hmac.new(
            secret_key,
            data_check_string.encode(),
            hashlib.sha256,
        ).hexdigest()

        return hmac.compare_digest(computed_hash, hash_from_telegram)
    except Exception:
        return False
