
class GiftCard:
    def __init__(self,page):
        self.page = page

    def gift_card_page(self):
     button_1=self.page.get_by_role("button",name="Menu")
     button_1.click()
     card_gift_button=self.page.get_by_role("link",name="Gift Card")
     card_gift_button.click()

    def verify_three_buttons(self):
        three_buttons=self.page.query_selector_all("[class='tab giftcard-module']")
        buttons_list_3 = []
        for b in three_buttons:
           buttons_list_3.append(b)
        len_button_list=len(buttons_list_3)
        if len_button_list==3:
            print(f"There are 3 buttons")
        else:
            print(f"There are {len_button_list} buttons")

    def verify_woman_title(self):
        button_1 = self.page.get_by_role("button", name="Menu")
        button_1.click()
        woman_title=self.page.get_by_role("link",name="WOMAN").inner_text()
        return woman_title

    def verify_man_title(self):
        button_1 = self.page.get_by_role("button", name="Menu")
        button_1.click()
        man_title=self.page.get_by_role("link",name="MAN").inner_text()
        return man_title



