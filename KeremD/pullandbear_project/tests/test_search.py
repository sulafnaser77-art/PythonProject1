from KeremD.pullandbear_project.pages.search_page import SearchPage


class TestSearch:
    def test_clicking_search(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        search_page=SearchPage(page)
        search_page.click_on_search()
#search for product
    #assert
    def test_search_for_product(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        search_page = SearchPage(page)
        search_page.click_on_search()
        search_page.fill_search()
        prices = search_page.verify_price_contain()
        for p in prices:
            assert "$" in p, "the price dose not contain a '$'"
        print("Test end from test")
