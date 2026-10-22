# Rhythm AI

A local-first prototype for studying personalized break reminders. Created by Sobirova Ikboloy.

**Stage:** instrumented prototype; no human study results, no trained ML model, no claim of stress reduction or research novelty.

## Screenshot

![Rhythm AI in a fresh browser session](docs/screenshots/app.jpg)

*Actual local browser preview with an empty history; no participant data is shown.*

## Results and current status

Six automated policy tests pass. The interface supports session timing and JSON export. No human study has been performed, so there is no measured productivity, mood or stress benefit.

## Run

Download this folder, then run from inside it:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000. No installation, API key, account, or paid service is needed. Use one browser tab. Keep the page open for reminders. Background tabs can delay timers; actual display and scheduled timestamps are logged separately. A session restored the next day includes elapsed overnight time; end abandoned sessions rather than recording them as breaks.

## Use (O‘zbekcha)

1. Energiya va ish yuklamasini belgilang, “Ishni boshlash” tugmasini bosing.
2. Har sessiya uchun qat’iy yoki moslashuvchi usul tasodifiy belgilanadi.
3. Eslatmani qabul yoki rad eting; istalgan payt tanaffus boshlashingiz mumkin.
4. Tanaffusdan qaytgach yangi sessiya boshlang. Tanaffus uzunligi hozircha o‘lchanmaydi.
5. JSON eksportni o‘zingizda saqlang. Brauzer ma’lumotlari tozalansa qaydlar yo‘qoladi. Import hali yo‘q.

## Policy

Fixed: 50 minutes. Adaptive: median of the most recent ten completed work-to-break intervals between 15 and 120 minutes, once at least three exist; otherwise 50. Subtract ten minutes for self-reported energy 1–2; clip to 25–75. Workload is recorded for later analysis but does not affect this rule. Parameters are engineering choices, not medical recommendations. All history precedes the current session. Accepting reminders affects subsequent history: this feedback loop must be accounted for in research.

Only one reminder per session. Declining does not generate more interruptions. Ending a session does not count as a break. A manual break after a prompt does not imply acceptance; unanswered prompts remain in the report.

## Privacy

No external scripts, analytics, accounts, or network uploads. Records stay in browser localStorage for this origin. JSON contains sensitive self-reports and timestamps; keep exports private and out of Git. No employer monitoring, diagnosis, or inferred emotions. Delete control removes the app's records after confirmation. Public deployment would require a separate privacy and multi-user design review.

## Validation

```sh
node --test test.js
```

Six tests cover cold start, fixed comparator, personalization, bounds, and response denominators. See [PROTOCOL.md](PROTOCOL.md) for the research plan. Browser UI verification is separate from these unit tests.

## Roadmap

Usability pilot → freeze protocol and analysis → consented data collection → compare baseline and learned timing policies on future sessions. No outcome numbers should be written until actual data are collected and analyzed.
