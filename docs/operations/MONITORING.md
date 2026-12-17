# Monitoring and observability

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

Measure availability, frontend errors, WebGL context loss/fallback rate, route latency, anonymous CWV, request accepted vs failed, provider delivery health and spam rate. Use correlation ID and non-sensitive status, never raw lead details in logs. Alert thresholds and recipients depend on real baseline and approved provider; proposed urgent alert for repeated request failure or site outage. Track synthetic contact test only in isolated staging or approved production test account. Document dashboard, owner, retention and test alert before launch.

## Reference basis
- [Runbook](https://github.com/SkeltonThatcher/run-book-template) — guidance, not copied content.
- [PagerDuty](https://github.com/PagerDuty/incident-response-docs) — guidance, not copied content.
