# Information architecture

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

| Route | Purpose | Main action |
|---|---|---|
| / | flagship and service summary | /quote |
| /services | all capabilities | service details |
| /services/[slug] | outcome, process, relevant work | /quote?service=slug |
| /work | real portfolio | case study |
| /work/[slug] | approved project narrative | quote related work |
| /outsourcing | engagement models | preselected quote |
| /about | identity and approach | contact |
| /quote | configure, estimate, submit | send request |
| /contact | short inquiry | send request |
| /privacy | approved privacy notice | contact channel |

Proposed utility routes: 404 and error states; receipt must not expose personal data or be indexed. Header: Services, Work, Outsourcing, About, Get a quote. Footer: primary routes and contact/privacy. Use ordinary links; no scroll hijack. Language route strategy pending.

## Reference basis
- [spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) — guidance, not copied content.
- [Google SEO](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — guidance, not copied content.
