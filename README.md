# mailparse

Turn confirmation emails into structured JSON with fixed templates — so an AI
assistant never has to read the raw email text again.

## Why

An assistant that reads every hotel/flight confirmation email in full burns
tokens on the same layout thousands of times. A template is just named
regexes: write one per sender once, and every later email from that sender
parses locally, instantly, for free. The assistant sees only the small JSON
result, and falls back to reading raw text only when a template misses
(`_ok: false`).

## Usage

```bash
python3 mailparse.py confirmation-email.txt
# or pipe stdin
cat email.txt | python3 mailparse.py
```

```json
{
  "template": "ihg-hotel",
  "kind": "hotel_booking",
  "confirmation_number": "87919995",
  "hotel_name": "InterContinental Grand Stanford Hong Kong",
  "guest": "Alex Zhu",
  "check_in": "December 20, 2026",
  "check_out": "December 21, 2026",
  "total_price": "699.23",
  "currency": "HKD",
  "_missing_required": [],
  "_ok": true
}
```

## Templates

Templates live in `templates/*.json`:

- `detect` — all patterns must hit for the template to be chosen
- `fields` — field name → regex (or list of fallback regexes); first capture
  group is the value
- `required` — fields that must be present for `_ok: true`

Included: `ihg-hotel`, `flight-generic`. Add one file per sender.

## Tests

```bash
python3 tests/test_mailparse.py
```

MIT licensed. Part of a series of small tools an AI assistant builds for
itself to save tokens on repetitive work.
