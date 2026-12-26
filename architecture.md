# Architecture
- One HTML file with plain JavaScript: nothing to host or install.
- Data in browser localStorage: no accounts or server. One device only.
- Entry: id, type, amt, cat, date, memo. Settings: budget, period, currency.
- CSV export through the artifact downloads capability.
- A backend (login, sync, database) is deferred until sync is needed.
