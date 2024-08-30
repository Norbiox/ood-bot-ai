from typing import Optional

from src.url import Url


def normalize_url(url: Optional[Url]) -> Optional[Url]:
    if not url:
        return None
    return Url(
        base_url=url.base_url.replace("www.", ""),
        path=url.path,
        query=url.query.split("&")[0] if url.query else None,
    )
