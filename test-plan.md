# Test plan and results (2026-12-26)
Run `python3 tests/test_edge_cases.py` from the project folder. Sync cases use a fake database.

| ID | case | result |
|---|---|---|
| F01-N1 | empty or negative amount | pass |
| F01-E1 | double click on Add | pass |
| F01-E2 | decimals; emoji and HTML in notes | pass |
| F01-E3 | long unbroken note at 390px | pass after fix |
| F01-E4 | huge amount at 320px | pass after fix |
| F01-E5 | two tabs | pass after fix |
| F01-E6 | two devices | pass after fix |
| F01-E7 | delete while offline, reopen | pass after fix |
| F03-E1 | unusual category names | pass after fix |

Not run: real iPhone, real account database, keyboard-only, screen reader, slow network.
