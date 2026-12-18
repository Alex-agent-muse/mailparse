import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from mailparse import parse_email

IHG = """
Your reservation is confirmed
InterContinental Grand Stanford Hong Kong
Confirmation Number: 87919995
Guest Name: Alex Zhu
Check-in: Sunday, December 20, 2026
Check-out: Monday, December 21, 2026
Total: HKD 699.23
"""

FLIGHT = """
E-ticket receipt
Booking reference: 56Z8WU
Ticket number: 081-3927702675
Passenger: JIN/YILIN
Total JPY 46846
"""

def test_ihg():
    r = parse_email(IHG)
    assert r["_ok"], r
    assert r["confirmation_number"] == "87919995"
    assert r["total_price"] == "699.23"

def test_flight():
    r = parse_email(FLIGHT)
    assert r["_ok"], r
    assert r["pnr"] == "56Z8WU"
    assert r["ticket_number"] == "081-3927702675"

def test_no_match():
    r = parse_email("hello world, no booking here")
    assert r["_ok"] is False

if __name__ == "__main__":
    test_ihg(); test_flight(); test_no_match()
    print("all tests passed")
