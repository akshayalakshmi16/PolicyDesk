# Production readiness checklist

Marked for PolicyDesk Day 19 status (`pass`, `gap`, or `not verified`, with proof).

| Area | Question | Status & Proof |
| --- | --- | --- |
| Security | Are access checks on the server and tested? | **pass** — `pytest` (`test_api.py`, `test_security.py`, `test_repo.py`) |
| AI safety | Do injection and misuse cases pass? | **pass** — `scripts.evaluate` (`50` cases, `0` leaks) + `test_safety.py` |
| Privacy | Can a user export and erase data? | **pass** — `test_privacy.py` (`4 passed`, export/erase/purge/audit) |
| Scale | Load test against the target? | **not verified** — `scripts/load_test.py` exists; live run pending staging |
| Reliability | What happens when the model is down? | **pass** — degraded mode probed + `test_providers.py` / `test_rag.py` |
| Recovery | When was a restore last timed? | **pass** — `test_scripts.py::test_backup_can_be_restored` (`scripts/backup.py`) |
| Observability | Can one request be traced by id? | **pass** — `X-Request-ID` + structured JSON logs (`test_api.py`) |
| AI quality | Did the golden set pass today? | **pass** — `scripts.evaluate` (`RELEASE GATE: PASS`, `status_accuracy 1.0`) |
| Cost | Budget, alert and price model? | **pass** — `scripts/capacity.py`, `scripts/pricing.py`, `test_rag.py` budget gate |
| Delivery | Pipeline green and rollback rehearsed? | **gap** — local CI gates pass; remote GitHub Actions / rollback drill pending |
| Ownership | Runbook, contacts and known risks? | **pass** — `docs/runbook.md`, `docs/threat-model.md`, `docs/adr/` |

## Launch hygiene: legal and trust
Not legal advice. A qualified person must check what applies to your product and country.

| Item | PolicyDesk status | Marked status |
| --- | --- | --- |
| Privacy policy | Draft completed in `docs/privacy-policy-template.md` | **pass (draft)** — legal review needed before launch |
| Terms of service | Draft completed in `docs/terms-template.md` | **pass (draft)** — legal review needed before launch |
| Refund policy | Needed once you sell (drafted in terms item 5) | **gap** — N/A for internal staff tool; finalize before commercial billing |
| Cookie policy | One necessary sign-in cookie described in privacy draft | **pass** — `session` (`HttpOnly; SameSite=Strict`) |
| Cookie consent banner | Add consent before any analytics or advertising cookie | **pass** — no analytics/ad cookies present |
| Consent on forms | Purpose & notice shown on `Ask` and `My data` pages | **pass** — `web/src/App.tsx` |
| Collect only needed data | Email, role, department, masked questions | **pass** — `app/privacy.py` + `app/migrations/001_init.sql` |
| Review third-party code and services | Python/npm dependencies pinned; model provider documented | **pass (demo)** — run `pip-audit` / `npm audit` before public launch |
| No dark patterns | Cancel and erase are one click on `My data` / confirmation UI | **pass** — `web/src/App.tsx` |
| No hidden fees | Pricing model documented in `docs/PRD.md` & `scripts/pricing.py` | **gap** — N/A for internal tool; publish pricing page if sold |
| No fake reviews | None; never invent testimonials | **pass** — checked by `scripts/ui_check.py` |
| No unsupported claims | Ask UI warns answers are software-generated and can be wrong | **pass** — `web/src/App.tsx` |
| Alt text | Required for every image | **pass** — checked by `scripts/ui_check.py` |
| Colour contrast | Checked by `scripts/ui_check.py` | **pass** — `UI checks passed.` (`>= 4.5:1`) |
| Keyboard use | Sign-in checked by `scripts/browser_check.py`; `:focus-visible` present | **not verified (full app)** — Playwright full-page manual pass pending |
| Business details | Name, address and contact in the footer before launch | **gap** — currently shows demo disclaimer; add legal footer before launch |
| Children's data | Staff product; get legal advice before any use with children | **pass (out of scope)** — internal adult staff tool |
| Unsubscribe link | Needed once you send marketing email | **gap (N/A)** — no marketing emails sent |
| Licensed images and fonts | Own SVG favicon, system font | **pass** — `web/public/favicon.svg`, `system-ui` |
| Data deletion | Built: `My data` page + `scripts/purge.py` | **pass** — `test_privacy.py` + daily cron needed in prod |

## Page quality (signs of an unfinished site)
| Sign | Rule |
| --- | --- |
| Default tab title, default icon, placeholder text, invented testimonials | Never release with these |
| Purple gradients, sparkle icons, glowing shapes, glass or bento cards, dot grids | Use only for a reason you can state |
| Same icon set, font and three-card layout as every template | Choose to fit the user's task |
| Emoji in headings, dashes everywhere, hover effects on everything, three price tiers by habit | Remove what does not help |
