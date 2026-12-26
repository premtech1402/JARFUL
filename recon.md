# Recon map: Quanto: Budget Expense Tracker (iOS)

Scope: core loop (add, review, budget), rebuilt as a web app
For: not yet decided
Date: 2026-12-26
Basis: public store listing only. No screenshots or hands-on use, so screens, flows and data model are inferred.

## Sources
| # | source | URL | notes |
|---|---|---|---|
| 1 | US App Store listing and version history | https://apps.apple.com/app/id6749017099 | stored copy dated 2026-12-06; main source |
| 2 | Italian App Store listing | https://apps.apple.com/it/app/id6749017099 | prices differ by country |
| 3 | Privacy policy (linked from listing) | https://quanto.app/privacy-policy | not read |

US prices: monthly $2.99, yearly $24.99, lifetime $59.99.
Open question: the description lists backup as Premium; the newest release notes say it is now free.

## Core loop
Record money in and out, see where it went, and check what is left in the budget.

## Screens (inferred)
| ID | screen | purpose | key components | states to build |
|---|---|---|---|---|
| S01 | Home / activity | see entries and what is left | period picker, list, totals | empty, filled |
| S02 | Add / edit entry | record money | amount, category, date, note, account | filled, invalid |
| S03 | Analytics | categories, income against expenses | charts, drill-down | empty, filled |
| S04 | Budgets | set and follow limits | budget cards, progress | empty, under, over |
| S05 | Calendar | daily net | month grid | empty, filled |
| S06 | Recurring | subscriptions | list, renewal dates | empty, filled |
| S07 | Accounts | balances, net worth | account list | empty, filled |
| S08 | Settings | currency, data, lock | toggles, export | filled, error |
| S09 | Paywall | upgrade | plan options | filled |

## Flows (inferred; click counts not measured)
- F01 Add an expense: S01 -> S02 -> S01. Edge: zero amount, past date, other currency.
- F02 Review spending: S01 -> S03 -> category. Edge: no data.
- F03 Set a budget: S04 -> new budget -> S04. Edge: overspent, deleted category.
- F04 Add a recurring payment: S06 -> form -> S06. Edge: duplicates, end date.
- F05 Export data: S08 -> export. Edge: empty data.

## Components
Amount input, category picker, date picker, period switcher, entry row, progress indicator, chart, modal, toast, bottom navigation.

## Inferred data model
- Entry: id, type, amount, currency, category, account, date, note (confidence: high)
- Category: id, name, color (medium)
- Budget: id, period, limit, category limits (medium)
- Account: id, name, balance, currency (medium)
- Recurrence: id, amount, account, cycle, next date, end date (medium)

Account 1-n Entry, Category 1-n Entry, Recurrence 1-n Entry.

## Out of scope
Their name, logo, design, wording and merchant logos. iOS-only entry points.

## Size
9 screens, 5 flows, 5 entities. Hard parts: AI entry, recurring dates, currency conversion. Size: M for a few weeks of work with AI entry left out.
