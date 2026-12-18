#!/usr/bin/env python3
"""mailparse: turn confirmation emails into structured JSON via fixed templates.

Idea: an AI assistant reading raw email text burns tokens on every message.
A template is just named regexes; once written for a sender (IHG, an airline,
a booking site), every later email from that sender parses for free, locally,
with no model call. The assistant only sees the small JSON result, and only
falls back to reading raw text when a template misses.
"""
import json, re, sys
from pathlib import Path

TEMPLATE_DIR = Path(__file__).parent / "templates"

def load_templates():
    templates = []
    for path in sorted(TEMPLATE_DIR.glob("*.json")):
        templates.append(json.loads(path.read_text()))
    return templates

def match_template(text, templates):
    """Pick the first template whose `detect` patterns all hit."""
    for tpl in templates:
        if all(re.search(p, text, re.I | re.S) for p in tpl.get("detect", [])):
            return tpl
    return None

def parse(text, template):
    out = {"template": template["name"], "kind": template.get("kind")}
    missing = []
    for field, spec in template["fields"].items():
        patterns = spec if isinstance(spec, list) else [spec]
        value = None
        for pattern in patterns:
            m = re.search(pattern, text, re.I | re.S)
            if m:
                value = m.group(1).strip() if m.groups() else m.group(0).strip()
                break
        out[field] = value
        if value is None and field in template.get("required", []):
            missing.append(field)
    out["_missing_required"] = missing
    out["_ok"] = not missing
    return out

def parse_email(text, templates=None):
    templates = templates or load_templates()
    tpl = match_template(text, templates)
    if tpl is None:
        return {"template": None, "_ok": False, "_missing_required": ["<no template matched>"]}
    return parse(text, tpl)

if __name__ == "__main__":
    text = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else sys.stdin.read()
    print(json.dumps(parse_email(text), ensure_ascii=False, indent=2))
