from playwright.async_api import Page
from elements.link import Link
from elements.button import Button
from pages.base_page import BasePage
from tools.logger import get_logger

logger = get_logger("LogInTwitchPopup")


class LogInTwitchPopup(BasePage):
    """
    """

    def __init__(self, page: Page):
        """
        """
        super().__init__(page)
        self.button_cross = Button(page, 'button[aria-label="Close modal"]')

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Logi In Twitch popup"

    async def close_popup(self):
        """
        """
        logger.info(f'{self.name} will be close now')
        await self.button_cross.click()

    async def is_exists(self) -> bool:
        if await self.button_cross.wait(state="visible", timeout=1000):
            logger.info(f'{self.name} exists')
            return True
        else:
            logger.info(f'{self.name} does not exist')
            return False
