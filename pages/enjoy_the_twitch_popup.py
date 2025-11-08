from playwright.async_api import Page
from elements.link import Link
from elements.button import Button
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("EnjoyPopup")


class EnjoyPopup(BasePage):
    """
    Popup which can appear navigating to site
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.link_OpenApp = Link(page, 'a[href*="heavy_upsell_bottom"]')
        self.button_LogIn = Button(page, 'a[href*="heavy_upsell_bottom"]~button')

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Enjoy the Twitch popup"

    async def click_LogIn(self):
        """
        """
        logger.info(f'{self.name} clicking button Log In')
        await self.button_LogIn.click()

    async def is_exists(self) -> bool:
        if await self.button_LogIn.wait(state="visible", timeout=1000):
            logger.info(f'{self.name} exists')
            return True
        else:
            logger.info(f'{self.name} does not exist')
            return False
