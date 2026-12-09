from itertools import count

from KeremD.pullandbear_project.pages.gift_card_page import GiftCard


class TestGiftCard:

    def test_click_gift_card(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        gift_card_page=GiftCard(page)
        gift_card_page.gift_card_page()
        assert gift_card_page != "https://www.pullandbear.com/us/woman-n6417", "getting to gift card page failed"
        print("Test end from test")

    def test_verify_three_buttons(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        gift_card_page = GiftCard(page)
        gift_card_page.gift_card_page()
        len_1=gift_card_page.verify_gift_card_taps()
        assert len_1==3,"Did not succeed"
        print("Test end from test")

    def test_woman_title(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        gift_card_page = GiftCard(page)
        woman_title=gift_card_page.get_woman_text()
        assert woman_title=="WOMAN","test did not succeed "
        print("Test end from test")

    def test_man_title(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        gift_card_page = GiftCard(page)
        man_title=gift_card_page.verify_man_title()
        assert man_title=="MAN","test did not succeed"
        print("Test end from test")



