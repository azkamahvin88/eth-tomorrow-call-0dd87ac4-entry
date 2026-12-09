# ETH Tomorrow: Sharpest Price Call Wins — make.fun entry (program/v1).
# Writes one sharp ETH call for the next trading day to /output/entry.txt.
# Deterministic: a fixed string, no clock, no network, no model calls,
# so every run writes the same bytes.
#
# The call was picked after scoring 13 candidates against the judge brief
# (direction + one specific checkable catalyst + one exact invalidation
# price, no hedging, internally consistent; ties break to the smaller
# text). See STUDY.md for the full list and why this one won.

import os
from pathlib import Path

# The call: SHORT into the Fed decision. ETH is $1,440 after a -35% month,
# faded from the $1,505 Dec 7 rebound high, with spot ETF outflows on a
# 15-session streak; the day's single biggest scheduled event is the Fed's
# rate decision at 2pm ET Dec 9, and positioning into it is de-risking.
# Invalidation $1,505 is the Dec 7 rebound high: a print above it breaks
# the lower-highs sequence and kills the de-risking thesis.
ENTRY = (
    "ETH falls tomorrow as traders de-risk ahead of the Fed's "
    "Dec 9 2pm ET rate decision; wrong if ETH trades above $1,505."
)

# Gate guard: the sealed scorer only accepts 1-240 characters.
# Fail loudly here rather than writing an invalid entry.
if not 1 <= len(ENTRY) <= 240:
    raise SystemExit(f"ENTRY is {len(ENTRY)} characters; must be 1-240.")
if "\n" in ENTRY:
    raise SystemExit("ENTRY must be a single line.")
if ENTRY != ENTRY.strip():
    raise SystemExit("ENTRY must not have leading or trailing whitespace.")

# Fresh-build note (post-opening rebuild, 2026-12-09 07:13 WIB):
# thesis re-checked before submit — ETH $1,431.75 at 00:14 UTC, still
# below the $1,505 invalidation, so the call is still live.

out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
out_file = out_dir / "entry.txt"
out_dir.mkdir(parents=True, exist_ok=True)
out_file.write_text(ENTRY + "\n", encoding="utf-8")

# Read-back verification: the file on disk must be exactly the entry
# plus one trailing newline (119 bytes: 118 entry chars + "\n").
# Price basis checked 2026-12-09 ~02:25 WIB (CoinGecko): ETH $1,440.46,
# 24h -1.05%, 7d -14.7%, 30d -35.5%; 24h range $1,407.44-$1,464.40.
def verify(path: Path, expected_bytes: bytes) -> None:
    data = path.read_bytes()
    if data != expected_bytes:
        raise SystemExit(
            f"entry.txt must be {len(expected_bytes)} bytes "
            f"(ENTRY + one newline), got {len(data)}."
        )


verify(out_file, (ENTRY + "\n").encode("utf-8"))
