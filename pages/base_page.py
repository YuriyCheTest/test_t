import os
import allure
import time
from playwright.async_api import Page, expect

from tools.logger import get_logger

logger = get_logger("BASE_PAGE")


class BasePage:
    """
    Base class for all pages
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        self.page = page
        self.url = "https://m.twitch.tv"
        self.uri = "/"

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Base page"

    async def visit(self):
        """
        """
        allure.step(f'Opening the url "{self.url+self.uri}"')
        logger.info(f'Opening the url "{self.url+self.uri}"')
        await self.page.goto(self.url+self.uri, wait_until='networkidle')

    async def reload(self):
        """
        """
        allure.step(f'Reloading page with url "{self.url + self.uri}"')
        logger.info(f'Reloading page with url "{self.url + self.uri}"')
        await self.page.reload(wait_until='domcontentloaded')

    async def page_scroll_down(self, number: int = 1):
        for _ in range(number):
            allure.step(f'{self.name} performing scrolling down')
            logger.info(f"{self.name} performing scrolling down")
            await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    async def take_screenshot(self, file_name: str):
        logger.info(f"{self.name} performing take screenshot")
        allure.attach("Screenshot of "+self.name,
        await self.page.screenshot(path=os.path.join(
            'screenshots', file_name+"_stream"+time.strftime("%H_%M_%S")+".png"), full_page=True),
        allure.attachment_type.PNG)

    async def wait_for_load(self):
        logger.info(f"{self.name} waiting for load")
        await self.page.wait_for_load_state('networkidle')
