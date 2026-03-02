import re

def remove_html(text):
    return re.sub(r'\s+', ' ', re.sub(r'^.*?">|<.*?>', '', str(text))).strip()
