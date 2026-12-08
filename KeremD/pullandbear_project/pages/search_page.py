class SearchPage:
    def __init__(self,page):
        self.page = page

    def click_on_search(self):
        search_field=self.page.get_by_role("button",name="Search")
        search_field.click()

    def fill_search(self):
        search_field_1 = self.page.locator("[id='search']")
        search_field_1.fill("coat")
        search_field_2=self.page.locator("[class='button-search']")
        search_field_2.click()