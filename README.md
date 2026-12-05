# ICS Audit

A zero-dependency Python CLI for checking local iCalendar (`.ics`) files before importing or sharing them.

## What it checks
- VCALENDAR boundaries
- Events missing `DTSTART`
- Duplicate `UID` values
- End timestamps that sort before or equal to start timestamps

## Run

```bash
python3 main.py calendar.ics
```

Python 3.9+ is recommended. No third-party packages or network access are required. The input file is read-only; the tool never rewrites calendar data.

## Project layout

- `main.py` — parser and command-line interface
- `assets/flow.svg` — lightweight animated project mark

## Limitations
This is a structural audit, not a complete RFC 5545 validator. It does not expand recurrence rules or resolve time zones.

## License
MIT. See `LICENSE`.

Contributions with focused test fixtures and additional RFC-compliant checks are welcome.
