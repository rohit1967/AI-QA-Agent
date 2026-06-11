class GooglePage:

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto("https://google.com")

    def search(self, text):
        self.page.fill("textarea", text)
        self.page.keyboard.press("Enter")
        