import allure
from playwright.async_api import expect

from elements.base_element import BaseElement
from tools.logger import get_logger

logger = get_logger("BUTTON")


class Button(BaseElement):
    """
    """

    @property
    def type_of(self) -> str:
        """
        """
        return "button"

    async def check_enabled(self):
        """
        """
        allure.step(f'Checking that {self.type_of} is enabled')
        locator = self.get_locator()
        logger.info(f"Checking that {self.type_of} with locator{self.str_locator} is enabled")
        await expect(locator).to_be_enabled()

    async def check_disabled(self):
        """
        """
        allure.step(f'Checking that {self.type_of} is disabled')
        locator = self.get_locator()
        logger.info(f"Checking that {self.type_of} with locator{self.str_locator} is disabled")
        await expect(locator).to_be_disabled()