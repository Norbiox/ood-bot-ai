import urllib.error
from typing import Optional
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from src.url import Url

HTTP_OK = 200


def match_url_domain(base_url: str) -> Optional[str]:
    try:
        parsed_url = urlparse(base_url)
        return parsed_url.netloc  # noqa: TRY300
    except ValueError:
        return None


def parse_url(url: str) -> Optional[Url]:
    req_url = url
    if not url.startswith(("http://", "https://", "www.")):
        return None
    agent = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11"
    hdr = {
        "User-Agent": agent,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Charset": "ISO-8859-1,utf-8;q=0.7,*;q=0.3",
        "Accept-Encoding": "none",
        "Accept-Language": "en-US,en;q=0.8",
        "Connection": "keep-alive",
    }
    request = Request(url, headers=hdr)  # noqa: S310
    try:
        with urlopen(request) as response:  # noqa: S310
            if response.status != HTTP_OK:
                return None
            req_url = response.geturl()
    except urllib.error.HTTPError:
        return None
    parsed_url = urlparse(req_url)
    return Url(
        base_url=parsed_url.netloc,
        path=parsed_url.path,
        query=parsed_url.query,
    )
