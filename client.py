import asyncio
import json
from typing import Any, Dict #List не используется
from urllib.request import urlopen


class HttpClient:
    async def format_json(self, url: str) -> Dict[str, Any]: #Без глаголов
        resp = urlopen(url, timeout=3)
        raw = resp.read()
        await asyncio.sleep(0)
        return dict(json.loads(raw)) #Вернуть словарь


def is_valid_user(payload: Dict[str, Any]) -> bool:
    return "id" in payload and "name" in payload and payload.get("email", "").count("@") >= 0