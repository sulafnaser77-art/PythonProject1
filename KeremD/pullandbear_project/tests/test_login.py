from KeremD.pullandbear_project.pages.login_page import LoginPage


class TestLogin:
    def test_login(self,setup_playwright):
        page = setup_playwright
        page.goto("https://www.pullandbear.com/us/woman-n6417")
        login_page=LoginPage(page)
        login_page.log_in_page()
        assert login_page!="https://www.pullandbear.com/us/woman-n6417","login test failed "
        print("Test end from test")
