import asyncio
asyncio.set_event_loop_policy(asyncio.DefaultEventLoopPolicy())
import pytest_asyncio
from playwright.async_api import async_playwright
import pytest
import allure

from pages.main_page import MainPage
from pages.search_page import SearchPage
from pages.search_results_page import SearchResultsPage
from pages.stream_page import StreamPage
from pages.just_one_second_page import JustOneSecondPage
from tools.logger import get_logger

logger = get_logger("Test_get_stream")

@allure.epic("Assigment")
@allure.feature("Get stream")
@allure.story("Use at mobile")
@pytest.mark.asyncio()
@pytest.mark.parametrize("search_text, device", [("StarCraft II", "Pixel 7")])
async def test_stream_view000(request, search_text, device):
        logger.info(f"Test {request.node.name} is started")
        async with (async_playwright() as pl):
                br = await pl.chromium.launch(channel="chrome", headless=False)
                mob_dev = pl.devices[device]
                context = await br.new_context(**mob_dev)
                page = await context.new_page()
                main_page = MainPage(page)
                await main_page.visit()
                await main_page.handle_popups_if_exist()
                await main_page.click_browse_button()
                search_page = SearchPage(page)
                await search_page.perform_search(search_text)
                search_results_page = SearchResultsPage(page)
                await search_results_page.wait_for_load()
                await search_results_page.page_scroll_down(number=2)
                await search_results_page.click_any_visible_stream()
                just_one_second_page = JustOneSecondPage(page)
                await just_one_second_page.handle_popups_if_exist()
                stream_page = StreamPage(page)
                await stream_page.wait_for_stream_loaded()
                await stream_page.take_screenshot(search_text)
                logger.info(f"Test {request.node.name} is completed")
