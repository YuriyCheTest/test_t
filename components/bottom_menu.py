import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.link import Link


class BottomMenuComponent(BaseComponent):
    """
    """

    def __init__(self, page: Page):
        """
        init
        :param page: Playwright page
        """

        super().__init__(page)

        self.home_link = Link(page, 'div.tw-transition a[href="/"]')
        self.browse_link = Link(page, 'div.tw-transition a[href="/directory"]')
        self.activity_link = Link(page, 'div.tw-transition a[href="/activity"]')
        self.profile_link = Link(page, 'div.tw-transition a[href="/home"]')

    @allure.step("Click home link")
    async def click_home(self):
        """
        """
        await self.home_link.click()

    @allure.step("Click browse(search) link")
    async def click_browse(self):
        """
        """
        await self.browse_link.click()

    @allure.step("Click activity link")
    async def click_activity(self):
        """
        """
        await self.activity_link.click()

    @allure.step("Click profile link")
    async def click_profile(self):
        """
        """
        await self.profile_link.click()
