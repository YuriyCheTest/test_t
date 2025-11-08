import allure
from playwright.async_api import Page, Locator, expect

from tools.logger import get_logger

logger = get_logger("BASE_ELEMENT")


class BaseElement:
    """
    Base element - super class for Buttons, Links, etc
    """
    def __init__(self, page: Page, locator: str) -> None:
        """
        init
        :param page: Playwright page
        :param locator: string to search element
        """
        self.page = page
        self.str_locator = locator

    @property
    def type_of(self) -> str:
        """
        Return type of element
        """
        return "base element"

    def get_locator(self) -> Locator:
        """
        """
        allure.step(f'Getting locator with "page.locator({self.str_locator})"')
        return self.page.locator(self.str_locator)

    async def click(self,  **kwargs):
        """
        """
        allure.step(f'Clicking {self.type_of} with locator"{self.str_locator}"')
        locator = self.get_locator()
        logger.info(f"Clicking {self.type_of} with locator{self.str_locator}")
        await locator.click(**kwargs)

    async def check_visible(self, **kwargs):
        """
        """
        allure.step(f'Checking that {self.type_of} with locator"{self.str_locator}" is visible')
        locator = self.get_locator()
        logger.info(f'Checking that {self.type_of} with locator"{self.str_locator}" is visible')
        await expect(locator).to_be_visible(**kwargs)

    async def check_have_text(self, text: str, **kwargs):
        """
        """
        allure.step(f'Checking that {self.type_of} with locator"{self.str_locator}" has text "{text}"')
        locator = self.get_locator()
        logger.info(f'Checking that {self.type_of} with locator"{self.str_locator}" has text "{text}"')
        await expect(locator).to_have_text(text, **kwargs)

    async def wait(self, state: str, **kwargs) -> bool:
        """
        """
        allure.step(f'Wait that {self.type_of} with locator"{self.str_locator}" is "{state}"')
        locator = self.get_locator()
        logger.info(f'Wait that {self.type_of} with locator"{self.str_locator}" is "{state}"')
        try:
            await expect(locator).to_be_visible(**kwargs)
        except TimeoutError as te:
            logger.info(f'TimeoutError during wait that {self.type_of} with locator"{self.str_locator}" is "{state}"'
                        f'Exception details: {te}')
            return False
        except Exception as e:
            logger.info(f'Exception during wait that {self.type_of} with locator"{self.str_locator}" is "{state}"'
                        f'Exception details: {e}')
            return False
        logger.info(f'Wait that {self.type_of} with locator"{self.str_locator}" is "{state}" was successful')
        return True
