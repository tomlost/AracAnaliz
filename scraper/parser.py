import re


def _only_digits(text: str) -> str:
    if not text:
        return ""

    return re.sub(r"\D", "", text)


def parse_price(text: str) -> int:
    """
    Örnekler

    1.185.000 TL
    1.185.000 ₺
    1185000
    """

    digits = _only_digits(text)

    return int(digits) if digits else 0


def parse_km(text: str) -> int:
    """
    Örnekler

    183.450 km
    183450
    183 Bin
    183bin
    """

    text = (text or "").lower()

    text = (
        text.replace("kilometre", "")
        .replace("km", "")
        .replace(" ", "")
    )

    if "bin" in text:

        digits = _only_digits(text)

        if digits:
            return int(digits) * 1000

    digits = _only_digits(text)

    return int(digits) if digits else 0


def parse_year(text: str) -> int | None:
    """
    2017
    """

    digits = _only_digits(text)

    if len(digits) != 4:
        return None

    year = int(digits)

    if 1950 <= year <= 2100:
        return year

    return None


def parse_int(text: str) -> int | None:
    digits = _only_digits(text)

    if not digits:
        return None

    return int(digits)


def normalize_whitespace(text: str) -> str:
    if not text:
        return ""

    return re.sub(r"\s+", " ", text).strip()