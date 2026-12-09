
class GiftCard:
    def __init__(self,page):
        self.page = page

    def gift_card_page(self):
     menu_button=self.page.get_by_role("button",name="Menu")
     menu_button.click()
     card_gift_button=self.page.get_by_role("link",name="Gift Card")
     card_gift_button.click()
#verify gift catd tabs
# לקרוא לרשימה taps

    def verify_gift_card_taps(self):
        self.page.wait_for_timeout(2000)
        three_buttons = self.page.locator("#nav-tab li").all()
        taps_list_3 = []
        for b in three_buttons:
            taps_list_3.append(b)
        len_button_list = len(taps_list_3)
        if len_button_list == 3:
            print("There are 3 buttons")
        else:
            print(f"There are {len_button_list} buttons")
        return len_button_list


    #grt woman text
    def get_woman_text(self):
        menu_button = self.page.get_by_role("button", name="Menu")
        menu_button.click()
        woman_title=self.page.get_by_role("link",name="WOMAN").inner_text()
        return woman_title

    def verify_man_title(self):
        menu_button = self.page.get_by_role("button", name="Menu")
        menu_button.click()
        man_title=self.page.get_by_role("link",name="MAN").inner_text()
        return man_title



