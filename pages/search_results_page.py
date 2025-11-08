from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.stream import Stream
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("SearchResultsPage")


class SearchResultsPage(BasePage):
    """
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.bottom_menu = BottomMenuComponent(page)  # Форма регистрации
        self.visible_streams = Stream(page, 'img.tw-image:visible')

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Search Results page"

    async def click_any_visible_stream(self):
        """
        """
        logger.info(f'{self.name} clicking stream')
        for i in range(3):
            visible_streams_elements = self.visible_streams.get_locator()
            count = await visible_streams_elements.count()
            if count <= 0 :
                self.page_scroll_down()
            else:
                break
        for i in range(count,0,-1):
            current_item = visible_streams_elements.nth(i)
            try:
                await current_item.click(timeout=5000)  # Adjust timeout as needed
                logger.info(f'Click on {current_item} - successful attempt')
            except TimeoutError:
                print(f"TimeoutError clicking on {current_item} attempt. ")
                continue
            except Exception as e:
                print(f"An unexpected error occurred clicking on {current_item} attempt. Error: {e}")
                continue
            break
