from playwright.async_api import Page

from components.bottom_menu import BottomMenuComponent
from elements.link import Link
from pages.base_page import BasePage
from pages.keep_using_web_popup import KeepUsingWebPopup
from pages.enjoy_the_twitch_popup import EnjoyPopup
from pages.login_twitch_popup import LogInTwitchPopup


class MainPage(BasePage):
    """
    """

    def __init__(self, page: Page):
        """
        """
        super().__init__(page)
        self.bottom_menu = BottomMenuComponent(page)
        self.link_Following = Link(page, 'a[href="/directory/following"]')
        self.keep_using_web_popup = KeepUsingWebPopup(page)
        self.enjoy_popup = EnjoyPopup(page)
        self.login_twitch_popup = LogInTwitchPopup(page)

    @property
    def name(self) -> str:
        """
        Return name of page
        """
        return "Main page"

    async def click_browse_button(self):
        """
        """
        await self.bottom_menu.click_browse()

    async def handle_popups_if_exist(self):
        if await self.keep_using_web_popup.is_exists():
            await self.keep_using_web_popup.img_browser.click()
        else:
            if await self.enjoy_popup.is_exists():
                await self.enjoy_popup.click_LogIn()
                if await self.login_twitch_popup.is_exists():
                    await self.login_twitch_popup.close_popup()

