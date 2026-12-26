# Jarful
Expense tracker in one file (HTML, CSS, JavaScript). No build step, no npm packages.

## Screens
Home, Activity, Budget, Calendar, Profile (bottom bar) and a + button for entries. See CHECKPOINT.md.

## Run
    python3 serve.py      # http://localhost:8000  (Python 3.8+)
Opening jarful.html directly also works, but Export CSV does not.

## Test (macOS/Linux)
    pip install -r requirements-dev.txt && playwright install chromium
    npm test

## Files
- jarful.html: the whole app (markup, styles, logic, storage, sync)
- serve.py: local server with a CSV download stand-in (not part of the live app)
- tests/: browser tests (test_sync.py uses a fake database)
- replica/: recon notes, architecture (predates account sync), colour tokens, feature list
- artifact-capabilities.json: what the hosted Claude artifact declares
- CODE_REVIEW.md: data model and known weak spots

## Storage
Every entry and setting is a record {u: timestamp, j: JSON value}; the newest wins and a
deletion is j="null". Local: localStorage `jarful2`. Hosted on Claude: also the private path
data/users/<id>/ (documents `prefs` and `e<YYYY-MM>`, each {r:{key:record}}) through the
`db` capability. The older formats are migrated on first load. No other backend, external
API, image or font file. Icons are emoji; graphics are CSS.
Your own entries are not in this package; use Export CSV.
