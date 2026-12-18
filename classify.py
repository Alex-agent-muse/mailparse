"""Rule-based email category classifier.

Runs before template parsing: decide what kind of email this is from
sender/subject/body signals, so the assistant knows whether a template
should apply, whether it is bulk mail to skip, or personal mail to read.
No model call; signals are weighted keyword/domain rules.
"""
import re

RULES = [
    ("hotel_booking", [
        (r"ihg|intercontinental|kimpton|holiday inn|crowne plaza|marriott|hilton|hyatt|accor", 3),
        (r"reservation is confirmed|booking confirmation|check[- ]?in", 3),
        (r"confirmation number", 2),
    ]),
    ("flight_booking", [
        (r"e-?ticket|booking reference|record locator|\bPNR\b", 3),
        (r"flight [A-Z]{2}\d{2,4}\b|boarding|departure.*arrival", 2),
        (r"airlines|airways", 1),
    ]),
    ("bank_finance", [
        (r"statement|transaction alert|payment (?:received|due)|balance", 3),
        (r"bank|credit card|amex|hsbc|visa|mastercard", 2),
    ]),
    ("verification_code", [
        (r"verification code|one[- ]time (?:code|password)|\bOTP\b|验证码", 4),
    ]),
    ("shipping", [
        (r"shipped|out for delivery|tracking number|delivered", 3),
    ]),
    ("promo_bulk", [
        (r"unsubscribe|view in browser|% off|sale ends|newsletter", 3),
        (r"no-?reply|noreply|do-?not-?reply", 1),
    ]),
]

def classify(sender="", subject="", body=""):
    text = f"{sender}\n{subject}\n{body}"
    scores = {}
    for category, signals in RULES:
        score = sum(w for pattern, w in signals if re.search(pattern, text, re.I))
        if score:
            scores[category] = score
    if not scores:
        return {"category": "personal_or_unknown", "confidence": 0, "scores": {}}
    best = max(scores, key=scores.get)
    return {"category": best, "confidence": scores[best], "scores": scores}
