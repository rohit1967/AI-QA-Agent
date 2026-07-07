from utils.page_analyzer import get_page_html

html = get_page_html(
    "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
)

print("Input count =", html.lower().count("<input"))

with open(
    "reports/orangehrm.html",
    "w",
    encoding="utf-8"
) as file:

    file.write(html)

print("HTML saved successfully")