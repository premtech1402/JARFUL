# Data model
State `S`: items[{id,type:'in'|'out',amt,cat,date,memo}], budget (shown as "Balance"), period,
cur, custom{out,in}, limits{category:{amt,period}}, style{category:{color,icon}},
hidden{out,in}, dirty, synced.
Storage is derived from timestamped records (see README).

# Known weak spots (from reading the code; not all reproduced)
- Conflicting edits to one item: the latest device clock wins.
- Deletion records are never pruned; a very busy month could reach the document size limit.
- Importing the same CSV on two unsynced devices can duplicate entries.
- Export CSV omits balance, budgets, colours and icons. Import reads only Jarful CSV files.
- Changing currency changes the symbol only; no conversion.
- Income and expense categories with the same name share one style.
- Categories cannot be renamed.
- Code is dense and in one file.
- No offline app shell (no manifest or service worker).
- Architecture notes in replica/ predate account sync.
