import allure
from playwright.async_api import expect, Locator

from elements.base_element import BaseElement
from tools.logger import get_logger

logger = get_logger("INPUT")


class Input(BaseElement):
    """
    """

    @property
    def type_of(self) -> str:
        """
        """
        return "input"

    # def get_locator(self) -> Locator:
    #     """
    #     """
    #     return super().get_locator()

    async def fill(self, value: str):
        """
        """
        allure.step(f'Fill {self.type_of} to value "{value}"')
        locator = self.get_locator()
        logger.info(f"Filling {self.type_of} with locator{self.str_locator} with text {value}")
        await locator.fill(value)

    async def press(self, value: str):
        """
        """
        allure.step(f'Press in {self.type_of}  key "{value}"')
        locator = self.get_locator()
        logger.info(f"Press {value} for {self.type_of} with locator{self.str_locator}")
        await locator.press(value)

    async def check_have_value(self, value: str):
        """
        """
        allure.step(f'Checking that {self.type_of} has a value "{value}"')
        locator = self.get_locator()
        logger.info(f"Checking that {self.type_of} with locator{self.str_locator} has value {value}")
        await expect(locator).to_have_value(value)