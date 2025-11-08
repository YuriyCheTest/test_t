from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.input import Input
from pages.base_page import BasePage


class SearchPage(BasePage):
    """
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        super().__init__(page)
        self.bottom_menu = BottomMenuComponent(page)  # Форма регистрации
        self.search_input = Input(page, 'input[type="search"]')
        self.uri = "/search"

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Search page"

    async def perform_search(self, text: str):
        """
        """
        await self.search_input.fill(text)
        await self.search_input.press("Enter")
