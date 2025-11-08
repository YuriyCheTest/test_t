from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.image import Image
from elements.link import Link
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("KeepUsingWebPopup")


class KeepUsingWebPopup(BasePage):
    """
    Popup which can appear navigating to site
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.img_browser = Image(page, 'img[alt="Browser logo"]')
        self.link_open_app = Link(page, 'a[href*="https://twitch.tv/?"] svg')

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Keep Using Web popup"

    async def click_keep_using_web_img(self):
        """
        """
        logger.info(f'{self.name} will be close now with Keep Using Web')
        await self.img_browser.click()

    async def is_exists(self) -> bool:
        if await self.img_browser.wait(state="visible", timeout=1000):
            logger.info(f'{self.name} exists')
            return True
        else :
            logger.info(f'{self.name} does not exist')
            return False

