# Bugs (all fixed 2026-12-26; covered by tests/test_edge_cases.py)
- B1 (S1) second tab overwrote entries: fixed, changes are merged with saved data.
- B2 (S1) second device overwrote entries: fixed, only changed records are written.
- B3 (S1) deleted entries came back: fixed, deletions are kept as records.
- B4 (S3) sideways scrolling with long text or amounts: fixed, text wraps.
- B5 (S4) category __proto__ lost its budget: fixed, reserved names get " category" added.
