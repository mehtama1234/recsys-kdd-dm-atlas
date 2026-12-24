# Kit and phone fit: check results

`node scripts/check_phone_fit.js` opens every page in publish/, site/ and the root in headless Chromium at 390 px and lists pages wider than the screen. The root index.html is a redirect stub and is skipped. No page is a fixed 1440 px design board.

| | Pages checked | Overflow at 390 px |
|---|---|---|
| Before (main 9b3f103) | 145 | 0 |
| After (this branch) | 145 | 0 |

Screenshots: landing page, one pillar page, one subtheme brief and the learning workbench, at 390 px and 1440 px.
