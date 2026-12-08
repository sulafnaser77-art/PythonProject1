from KeremD.pullandbear_project.pages.search_page import SearchPage


class TestSearch:
    def test_clicking_search(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        search_page=SearchPage(page)
        search_page.click_on_search()

    def test_writing_on_search(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        search_page = SearchPage(page)
        search_page.click_on_search()
        search_page.fill_search()
        print("Test end from test")
