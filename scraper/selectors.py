import re


def parse_price(text: str) -> int:
    """
    '1.185.000 TL' -> 1185000
    """

    if not text:
        return 0

    digits = re.sub(r"\D", "", text)

    return int(digits) if digits else 0


def parse_km(text: str) -> int:
    """
    '183.450 km' -> 183450
    """

    if not text:
        return 0

    digits = re.sub(r"\D", "", text)

    return int(digits) if digits else 0