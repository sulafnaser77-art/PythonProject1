class LoginPage:
    def __init__(self,page):
        self.page = page

    def log_in_page(self):
        login_person_button=self.page.locator("[id='profile-button']")
        login_person_button.click()
