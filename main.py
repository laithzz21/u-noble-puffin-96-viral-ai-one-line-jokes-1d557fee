"""Write one short joke about an AI that cannot keep things brief.

The entry is checked as one clean line, written with exactly one
trailing newline to the env-resolved destination, and read back.
"""
import os
import sys
import unicodedata
from pathlib import Path

ENTRY = (
    "I asked AI for a viral one-liner and it sent a 12-part thread, "
    "three hashtags, and a disclaimer — congratulations, it invented being boring at scale."
)
MAX_CHARS_WITH_NEWLINE = 280
OUTPUT_FILENAME = "entry.txt"
FORBIDDEN_CATEGORIES = frozenset({"Cc", "Cf", "Co", "Zl", "Zp"})

class EntryProblem(Exception):
    """Raised when the entry text breaks one of the house rules."""

def require_non_empty(text):
    """Reject an entry that carries no visible joke at all."""
    if not text or not any(not character.isspace() for character in text):
        raise EntryProblem("the entry is empty or only blank space, not a joke")

def require_single_line(text):
    """Reject line breaks, tabs, and doubled spaces inside the entry."""
    if any(character in "\n\r\v\f\x1c\x1d\x1e\x85\t" for character in text):
        raise EntryProblem("the entry must stay on one line, with no tabs")
    if "  " in text:
        raise EntryProblem("the entry must use single spaces between words")

def require_no_surrounding_whitespace(text):
    """Reject padding at either edge, and demand a finished sentence."""
    if text != text.strip() or text[0].isspace() or text[-1].isspace():
        raise EntryProblem("the entry must not begin or end with whitespace")
    if text[-1] not in ".!?":
        raise EntryProblem("the entry must end with sentence punctuation")

def require_clean_characters(text):
    """Reject control, invisible formatting, and unprintable characters."""
    for position, character in enumerate(text):
        category = unicodedata.category(character)
        if category in FORBIDDEN_CATEGORIES or not character.isprintable():
            raise EntryProblem(
                "character %d is not allowed (category %s)" % (position, category)
            )
    if unicodedata.combining(text[0]):
        raise EntryProblem("the entry cannot open with a combining mark")

def require_within_length_cap(text):
    """Reject text that overflows once its trailing newline is added."""
    total = len(text) + 1
    if total > MAX_CHARS_WITH_NEWLINE:
        raise EntryProblem(
            "entry plus newline is %d characters, over the %d cap"
            % (total, MAX_CHARS_WITH_NEWLINE)
        )
    return total

def validate_entry(text):
    """Run every check in a sensible order and report the final size."""
    require_non_empty(text)
    require_single_line(text)
    require_no_surrounding_whitespace(text)
    require_clean_characters(text)
    return require_within_length_cap(text)

def path_from_output_setting(raw_value):
    """Interpret MAKEFUN_OUTPUT as either a file path or a folder."""
    candidate = Path(os.path.expandvars(raw_value.strip())).expanduser()
    looks_like_folder = (
        candidate.is_dir()
        or raw_value.rstrip().endswith(("/", os.sep))
        or candidate.suffix == ""
    )
    return candidate / OUTPUT_FILENAME if looks_like_folder else candidate

def resolve_output_path(environment):
    """Pick the destination, honouring the documented precedence."""
    output_dir = (environment.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        return Path(os.path.expandvars(output_dir)).expanduser() / OUTPUT_FILENAME
    output_setting = (environment.get("MAKEFUN_OUTPUT") or "").strip()
    if output_setting:
        return path_from_output_setting(output_setting)
    if Path("/output").is_dir():
        return Path("/output") / OUTPUT_FILENAME
    return Path.cwd() / "output" / OUTPUT_FILENAME

def write_entry_atomically(destination, payload):
    """Write via a neighbouring temporary file, then swap it into place."""
    if destination.parent.exists() and not destination.parent.is_dir():
        raise EntryProblem("the output parent exists but is not a folder")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(".%s.tmp-%d" % (destination.name, os.getpid()))
    try:
        with open(temporary, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, destination)
    finally:
        if temporary.exists():
            temporary.unlink()

def verify_written_bytes(destination, expected_payload):
    """Read the file back and insist on an exact byte-for-byte match."""
    actual_payload = destination.read_bytes()
    if actual_payload != expected_payload:
        raise EntryProblem(
            "read-back mismatch: wrote %d bytes but found %d bytes"
            % (len(expected_payload), len(actual_payload))
        )
    decoded = actual_payload.decode("utf-8")
    if decoded.count("\n") != 1 or not decoded.endswith("\n"):
        raise EntryProblem("the saved entry must end with exactly one newline")
    if decoded[:-1] != ENTRY:
        raise EntryProblem("the saved text does not match the entry constant")

def main():
    """Validate, write, verify, and announce the finished entry."""
    try:
        total_characters = validate_entry(ENTRY)
        destination = resolve_output_path(os.environ)
        payload = (ENTRY + "\n").encode("utf-8")
        write_entry_atomically(destination, payload)
        verify_written_bytes(destination, payload)
    except EntryProblem as problem:
        print("entry rejected: %s" % problem, file=sys.stderr)
        return 1
    except (OSError, UnicodeDecodeError) as problem:
        print("could not save or verify the entry: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (total_characters, destination))
    return 0

if __name__ == "__main__":
    sys.exit(main())
