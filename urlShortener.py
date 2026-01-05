import string

url_db = {}
counter = 1
base_chars = string.ascii_letters + string.digits

def shorten(long_url):
    global counter
    if long_url in url_db.values():
        return [k for k, v in url_db.items() if v == long_url][0]

    short_code = base_chars[counter]
    url_db[short_code] = long_url
    counter += 1
    return short_code

def expand(short_code):
    return url_db.get(short_code, "URL not found")

# Sample usage
short = shorten("https://example.com/page/123")
print("Short URL:", short)

original = expand(short)
print("Original URL:", original)
