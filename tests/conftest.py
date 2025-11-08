import pytest
import pytest_asyncio
from playwright.async_api import async_playwright


# @pytest_asyncio.fixture(scope="function")
# async def page():
#     async with (async_playwright() as pl):
#         br = await pl.chromium.launch(channel="chrome", headless=False)
#         mob_dev = pl.devices["Pixel 7"]
#         context = await br.new_context(**mob_dev)
#         page = await context.new_page()
#         yield page
#         await page.close()
#         await context.close()
#         await br.close()