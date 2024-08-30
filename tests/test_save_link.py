import pytest

from src.url.save_link import Storage, prepare_normalized_url, save_link


@pytest.mark.asyncio
async def tests_should_save_url() -> None:
    url = "https://www.youtube.com/watch?v=6v2L2UGZJAM"
    storage = Storage()
    normalized_url = prepare_normalized_url(url)
    assert normalized_url is not None
    await save_link(storage, normalized_url, 1, 2)
    assert await storage.get(normalized_url.hash()) == (1, 2)


@pytest.mark.asyncio
async def test_should_save_url_ending_with_html() -> None:
    url = "https://www.finsmes.com/2024/08/codeium-raises-150m-in-series-c-funding-reaches-1-25b-valuation.html"
    storage = Storage()
    normalized_url = prepare_normalized_url(url)
    assert normalized_url is not None
    await save_link(storage, normalized_url, 1, 2)
    assert await storage.get(normalized_url.hash()) == (1, 2)
