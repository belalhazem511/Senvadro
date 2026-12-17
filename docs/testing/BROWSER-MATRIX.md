# Browser and device matrix

Status: Draft — owner review required | Revision: 0.1 | Date: 2026-12-16

| Target | Coverage |
|---|---|
| Chromium desktop 1440x900 and 1280x720 | full flows + keyframes + frame profile |
| Firefox desktop | navigation, quote, fallback, motion |
| WebKit desktop | navigation, quote, canvas/fallback |
| Mobile Safari real device | touch, menu, quote keyboard, reduced motion |
| Android Chrome real device | touch, low-power fallback, quote and scroll |
| 320/390/768/1024 widths | responsive, zoom, long copy |
| JS disabled / GPU unsupported | content and alternate contact |
| Slow network / provider failure | fallback, retry, no false receipt |

Record OS/browser versions, hardware, test commit and actual outcomes. Emulator is not real-device GPU proof. All pending.

## Reference basis
- [Playwright](https://github.com/microsoft/playwright) — guidance, not copied content.
