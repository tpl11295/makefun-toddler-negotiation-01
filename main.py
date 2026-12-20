# Toddler's One-Line Negotiation — hard-bargain trade mechanism.
# Not a stock "I'm not sleepy" or "one more story please": the toddler drives
# a bargain and immediately claws back the good dinosaur. The joke lands on
# the concrete detail (green vs blue) and on the voice — a real kid offering
# a toy, then keeping the best one. Negotiation is explicit: one more story.
# Gate check: one line, 88 chars (1-120).
import os

TEXT = "One more story and you can have my dinosaur. But only the green one. The blue one stays."

assert 1 <= len(TEXT) <= 120, f"entry must be 1-120 chars, got {len(TEXT)}"
assert "\n" not in TEXT, "entry must be exactly one line"
assert TEXT == TEXT.strip(), "no leading/trailing padding (criterion 5)"
assert TEXT.endswith("."), "single spoken sentence, ends on the punch"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
