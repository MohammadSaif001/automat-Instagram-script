# 📸 Instagram Reel Auto-Scroller

A lightweight automation script that automatically plays and scrolls Instagram Reels.

This project was built to minimize unnecessary screen time and eliminate the repetitive action of manually swiping reels. The script uses a persistent Chrome profile, detects reel durations, waits accordingly, and automatically scrolls to the next reel—creating a hands-free browsing experience.

This tool is intended strictly for personal automation and productivity purposes.

---

## 🚀 Features

* **Persistent Chrome Profile:** Saves login details in a local profile (not in the code).
* **Auto-Login:** Auto-detects the session after logging in once.
* **Popup Skipper:** Skips Instagram pop-ups like "Add to Home Screen".
* **Auto-Reels Page:** Automatically opens the Reels page when the script starts.
* **Smart Wait:** Reads the reel duration using JavaScript and waits for that exact amount of time.
* **Hands-Free Scrolling:** Auto-scrolls to the next reel as soon as the current one finishes.

---

## 🛠️ Tech Stack

* Python
* Selenium WebDriver
* webdriver-manager
* Chrome Browser

---

## ⚙️ Getting Started

### Prerequisites

To run this script, you must have the following installed on your system:

* [Python 3.8+](https://www.python.org/downloads/)
* [Google Chrome](https://www.google.com/chrome/) (Latest version)
* [Git](https://git-scm.com/downloads/) (To clone the repository)

### 📦 Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
    cd YOUR_REPO_NAME
    ```
    *(**Note:** Replace the URL above with your actual GitHub URL)*

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # macOS / Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    (Assuming you have created a `requirements.txt` file)
    ```bash
    pip install -r requirements.txt
    ```

---

## ▶️ Usage

To run the script, execute this command:

```bash
python auto_scroll.py