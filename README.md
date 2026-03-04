# Instagram Reel Auto-Scroller

A lightweight automation script that automatically plays and scrolls Instagram Reels.

This project was built to minimize unnecessary screen time and eliminate the repetitive action of manually swiping reels. The script uses a persistent Chrome profile, detects reel durations, waits accordingly, and automatically scrolls to the next reel—creating a hands-free browsing experience.

This tool is intended strictly for personal automation and productivity purposes.

Legacy/experimental scripts are archived in the [archive](archive) folder. Main entry script is [auto_scroll.py](auto_scroll.py).

---

## Features

* **Persistent Chrome Profile:** Saves login details in a local profile (not in the code).
* **Auto-Login:** Auto-detects the session after logging in once.
* **Popup Skipper:** Skips Instagram pop-ups like "Add to Home Screen".
* **Auto-Reels Page:** Automatically opens the Reels page when the script starts.
* **Smart Wait:** Reads the reel duration using JavaScript and waits for that exact amount of time.
* **Hands-Free Scrolling:** Auto-scrolls to the next reel as soon as the current one finishes.

---

##  Tech Stack

* Python
* Selenium WebDriver
* webdriver-manager
* Chrome Browser

---

## Containerized Run (Docker)

This project can run in containers using Docker Compose:

- `app` container runs Python script (`auto_scroll.py`)
- `selenium` container runs Chrome (`selenium/standalone-chrome`)

### 1) Start

```bash
docker compose up --build
```

### 2) Manual login (first run)

Open browser preview from Selenium container (no password):

- `http://localhost:7900/?autoconnect=1&resize=scale`

Log in to Instagram once. The browser profile is persisted in Docker volume `selenium_profile`, so next runs reuse session.

### 3) Stop

```bash
docker compose down
```

To remove saved browser session/profile too:

```bash
docker compose down -v
```

---

python auto_scroll.py
