# Verification

Checks run against `main.py` before submission:

- `python3 main.py --verify` prints
  `PASS: 'Human in the Loop' line is 83 chars, single line`
  (83 characters, inside the 1–120 gate; 84 bytes on disk including the
  trailing newline).
- Two runs into separate private output directories
  (`MAKEFUN_OUTPUT_DIR=/tmp/coworker-a` and `/tmp/coworker-b`) produced
  byte-identical `entry.txt` files (`cmp` clean), both with SHA-256
  `cb7ceb0d9a1810b0b664fe365c0bf2997e311e1f7ec7a00ff5580551436983f8`.
- The written line is exactly:

  ```
  I promoted my AI coworker; now it delegates to me and calls it 'human in the loop.'
  ```

- Validation rejects empty/whitespace-only lines, lines over 120
  characters, embedded newlines, and leading/trailing whitespace, and
  the verify mode round-trips the line through UTF-8.
