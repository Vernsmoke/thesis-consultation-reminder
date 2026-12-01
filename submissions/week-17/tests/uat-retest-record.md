# Week 17 UAT Finding and Retest Record

Date: 2026-12-01 Asia/Manila
Application source: `493cf96` (created after the observed before-fix run)
Data: fictional `example.test` fixtures only

| Finding | Before evidence | Fix | Retest and regression | Result |
|---|---|---|---|---|
| W17-F-01 documented Flutter development origin blocked by CORS | Login returned visible cannot-reach-service feedback; backend accepted direct requests but preflight origin was absent | `backend/config/cors.php` now reads an explicit comma-separated allowlist; `.env.example` documents HTTPS release and loopback development origins; wildcard is not used | `logs/uat-cors-retest-headers.txt` shows 204 and exact `Access-Control-Allow-Origin`; browser login and workflow passed; Laravel 27/238 passed | Closed technically; accepted by student tester on 2026-12-01 |
| W17-F-02 dialog controllers disposed during exit transition | `screenshots/app/W17-APP-05-defect-dialog-lifecycle.png` shows the real Flutter assertion after a valid save | `frontend/lib/main.dart` waits for the Material dialog transition before returning controller ownership; dashboard refresh occurs after the dialog completes | Added `Successful request closes dialog before dashboard refresh`; Flutter 23 tests and analysis passed; `W17-APP-06` through `W17-APP-12` show the successful end-to-end retest | Closed technically; accepted by student tester on 2026-12-01 |

The defects were found by the authorized technical run, not attributed to a separate human participant. Laurence later accepted both closed technical findings after reviewing the retest evidence; no adviser, panel, coordinator, process-owner, or instructor approval is inferred.
