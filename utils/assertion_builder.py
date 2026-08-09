def build_assertion(url):

    if "login" in url.lower():

        return '''
page.wait_for_url("**/dashboard")
assert "dashboard" in page.url
'''

    return '''
assert page.url is not None
'''