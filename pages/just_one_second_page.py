from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.button import Button
from elements.link import Link
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("JustOneSecondPage")


class JustOneSecondPage(BasePage):
    """
    Modal page which can appear after typing to stream
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.start_watching = Button(page, 'button[data-a-target*="start-watching-button"]')
        self.go_home = Link(page, 'a[href="/"]')

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Just One Second modal page"

    async def click_start_watching(self):
        """
        """
        logger.info(f'{self.name} clicking button Start Watching')
        await self.start_watching.click()

    async def click_go_home(self):
        """
        """
        logger.info(f'{self.name} clicking link Go Home')
        await self.go_home.click()

    async def is_exists(self) -> bool:
        if await self.start_watching.wait(state="visible", timeout=1000):
            logger.info(f'{self.name} exists')
            return True
        else:
            logger.info(f'{self.name} does not exist')
            return False

    async def handle_popups_if_exist(self):
        if await self.is_exists():
            logger.info(f'{self.name} will be close with Start Watching now')
            await self.start_watching.click()
