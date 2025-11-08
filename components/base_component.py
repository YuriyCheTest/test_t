from typing import Pattern

import allure
from playwright.async_api import Page, expect

from tools.logger import get_logger

logger = get_logger("BASE_COMPONENT")


class BaseComponent:
    """
    """
    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """
        self.page = page
