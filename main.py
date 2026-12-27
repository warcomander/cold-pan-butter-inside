"""Cold Pan Butter Inside: one-line grilled cheese recipe entry.

Writes the single recipe line to entry.txt inside the output directory:
$OUTPUT_DIR when the environment sets it, otherwise /output (the path the
grader reads). The line is written as UTF-8 with no trailing newline, so
the file holds exactly the recipe and nothing else.

Before anything is written the line is checked against the gate the
competition publishes -- UTF-8 text of 1 to 200 characters on one line --
plus the stricter shape this entry promises: no carriage return, line
feed or tab anywhere, no leading or trailing padding, and a UTF-8
round-trip that returns the identical string. After writing, the file
is read back and asserted byte-for-byte, so a short or padded write can
never slip through silently.

Why this recipe: the sandwich starts in a cold pan with no preheat, so
the centre melts gradually before the crust can scorch. Butter inside
gives richness where the crumb meets the cheese, mayonnaise outside
browns evenly and crisps. American cheese carries the melt, grated
Comte carries the flavour, and the upright rack rest keeps steam from
softening the crust the pan just crisped.
"""

import os
from pathlib import Path

# The recipe, in cooking order: cold pan, no preheat; 2cm sourdough
# with 5g butter inside and 1 tsp mayonnaise outside; 40g American
# cheese plus 30g grated Comte, spread edge to edge so no bite is bare
# bread; lowest heat, lid on five minutes, one flip, three minutes lid
# off to re-crisp the second side; one-minute rest upright on a rack.
RECIPE = (
    "Cold pan, no preheat: 2cm sourdough, 5g butter inside, 1 tsp mayo "
    "outside, 40g American+30g grated Comté edge-to-edge; lowest heat, "
    "lid on 5 min, flip, 3 min lid off, rest 1 min upright on a rack."
)

EXPECTED_LENGTH = 196
MAX_LENGTH = 200
FORBIDDEN = ("\r", "\n", "\t")


def check_gate(line: str) -> bytes:
    """Validate the recipe line and return its exact UTF-8 payload.

    Raises ValueError on any gate violation: wrong length, a forbidden
    control character, leading or trailing padding, a line of only
    white space, or text that does not survive a UTF-8 round-trip.
    """
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, gate is 1-{MAX_LENGTH}")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, expected {EXPECTED_LENGTH}")
    for mark in FORBIDDEN:
        if mark in line:
            raise ValueError(f"recipe contains forbidden character {mark!r}")
    if line != line.strip():
        raise ValueError("recipe has leading or trailing padding")
    if not line.strip():
        raise ValueError("recipe is only white space")
    payload = line.encode("utf-8")
    if payload.decode("utf-8") != line:
        raise ValueError("recipe does not survive a UTF-8 round-trip")
    return payload


def output_dir() -> Path:
    """Return where entry.txt belongs for this run.

    $OUTPUT_DIR wins when set and non-blank; otherwise /output, the
    path the grader reads.
    """
    chosen = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def write_entry(target_dir: Path, payload: bytes) -> Path:
    """Write the payload as entry.txt and read it back byte-for-byte."""
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise IOError(f"read-back mismatch: wrote {len(payload)} bytes, read {len(written)}")
    if len(written.decode("utf-8")) != EXPECTED_LENGTH:
        raise IOError("read-back is not exactly 196 characters")
    return target


def main() -> None:
    """Validate the recipe, then write it where the grader reads it."""
    payload = check_gate(RECIPE)
    write_entry(output_dir(), payload)


if __name__ == "__main__":
    main()

# Entry shape, for the record: one sentence, 196 of 200 characters,
# every quantity a cook needs named in the line itself -- bread
# thickness, both fats, both cheeses by weight, heat, lid stages,
# flip, and the upright rack rest. Nothing left to guess.
