from typing import Optional

from src.storage import Storage
from src.url.normalizer import normalize_url
from src.url.parser import Url, parse_url


def prepare_normalized_url(url: str) -> Optional[Url]:
    return normalize_url(parse_url(url))


async def save_link(storage: Storage, normalized_url: Url, message_id: int, channel_id: int) -> None:
    await storage.upsert(normalized_url.hash(), (message_id, channel_id))
