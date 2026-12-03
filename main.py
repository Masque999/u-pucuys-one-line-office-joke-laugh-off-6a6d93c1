"""One-line office joke, for make.fun.

The brief: one original joke about office life, a single line of at most
200 characters, judged head-to-head by a judge model. It has to centre on
office life, land on first read, and turn on a twist the reader has not
met before -- so no printer, no Monday, no "too many meetings".

The angle: a promotion that changes nothing except who holds the power
in the office's most passive-aggressive sentence. Everyone who has worked
in an office knows "per my last email" -- the polite way of saying "I
already told you this". A promotion with the same desk and the same pay
is a familiar disappointment; the joke is that the only real perk is
finally getting to send that sentence instead of receiving it.
"""

LINE = "I got promoted: same desk, same pay, new title — but the real perk is finally being the one who writes 'per my last email.'"

# The entry must be exactly one line of 1-200 characters, and the sealed
# scorer rejects whitespace-only text, so fail loudly instead of writing it.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be only whitespace"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
