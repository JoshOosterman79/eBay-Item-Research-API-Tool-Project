from urllib.parse import quote



def build_url(http_base, base, card_name: str) -> str:
    encoded_name = quote(card_name, safe="")  # encodes '/', spaces, etc.
    return f"{http_base}&keywords={encoded_name}&{base}"


