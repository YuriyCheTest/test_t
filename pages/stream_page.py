from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.stream import Stream
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("SearchResultsPage")


class StreamPage(BasePage):
    """
    Page of stream playing
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.bottom_menu = BottomMenuComponent(page)
        self.stream = Stream(page, 'video[playsinline]')
        self.uri = "/"

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Stream page"

    async def wait_for_stream_loaded(self):
        logger.info(f'{self.name} waiting for stream loaded')
        await self.page.wait_for_function("""
                    () => {
                        const video = document.querySelector('video');
                        if (video) {
                            return video.readyState >= 3; // HAVE_FUTURE_DATA or HAVE_ENOUGH_DATA
                        }
                        return false;
                    }
                """, timeout=30000)