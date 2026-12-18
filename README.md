# Astronomy Tui Dashboard

This is a command-line astronomy dashboard that brings the night sky to your terminal. With its live-updating interface and customizable panels, you can easily explore star catalogs and analyze light curves from the comfort of your console. Built for speed and simplicity, it's perfect for astronomers on-the-go or anyone looking to geek out with some stellar data.

## What makes it unique

Combines star catalogs and light curves with a live-updating curses dashboard with panels and sparklines — a niche where few ready-made tools exist.

## Features

- **`astronomy_dashboard/astra_tui.py`** — Main entry point for the application
- **`astronomy_dashboard/dashboard.py`** — Curses dashboard logic and panel management
- **`astronomy_dashboard/star_catalogs.py`** — Star catalog data models and queries
- **`astronomy_dashboard/light_curves.py`** — Light curve data models and plotting
- **`astronomy_dashboard/sparklines.py`** — Sparkline rendering and updating logic
- **`astronomy_dashboard/tests_test_astra_tui.py`** — Unit tests for the application

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/astronomy-dashboard.git
cd astronomy-dashboard

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
astronomy-dashboard/
├── astronomy_dashboard/
│   ├── astra_tui.py
│   ├── dashboard.py
│   ├── star_catalogs.py
│   ├── light_curves.py
│   ├── sparklines.py
│   ├── tests_test_astra_tui.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **astronomy** · Archetype: **dashboard** ·
Built autonomously by JARVIS on 2026-12-18. MIT licensed.
