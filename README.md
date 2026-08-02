# Personalized Gmail Automation

A robust and fully automated Python script that reads contacts from a CSV file and sends personalized emails using Gmail. It utilizes **Playwright** combined with Gmail's native compose URL parameters for flawless, DOM-independent execution.

## Features
- Reads and validates contacts dynamically from `contacts.csv`.
- Navigates Google's authentication process by allowing secure manual login without bypassing 2FA.
- Pre-fills the **To**, **Subject**, and **Body** fields automatically using Gmail's Compose URL.
- Pauses execution and asks for confirmation via the terminal before sending any email, preventing accidental spam.
- Highly resilient to UI changes (does not rely on flaky screen coordinates or volatile DOM locators).

---

## 🚀 Getting Started

Follow these steps to run the project on your local machine.

### 1. Clone the repository
Open your terminal and clone the repository to your local machine:
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```
*(Make sure to replace the URL with your actual GitHub repository link).*

### 2. Install Dependencies
This project requires Python and Playwright. Install the required Python libraries and the Playwright Chromium browser engine:
```bash
pip install -r requirements.txt
playwright install chromium
```

### 3. Run the Automation
Execute the script using Python:
```bash
python send_emails.py
```

---

## 🛠️ Execution Flow
1. **Validation:** The script parses `contacts.csv` and reports how many valid emails it found.
2. **Browser Launch:** A Chrome browser opens and navigates to Gmail.
3. **Login:** The terminal pauses and displays `ACTION REQUIRED: Please log in to your Google Account`. 
   - Log into your Gmail account manually in the opened browser.
   - The script patiently waits until you reach your Inbox.
4. **Automated Composition:** The script loops through each contact. It instantly opens the Compose window with the email fully pre-filled and personalized.
5. **Confirmation:** The terminal asks: `Send this email to <Name>? (y/n):`.
6. **Sending:** Once you type `y`, the script clicks Send, verifies the "Message sent" confirmation, and moves to the next contact.

---

## ⚠️ Troubleshooting
- **Script hanging on login:** Ensure you complete 2FA on your phone. The script will wait up to 5 minutes for the Inbox to load.
- **Browser closes immediately:** Ensure you are running the command from inside the project directory so it can locate `contacts.csv`.
- **Invalid CSV rows:** The script automatically skips empty rows or emails without an '@' symbol without crashing.

---

## ⚙️ Prerequisites: Python & Pip Installation
If you do not have Python and `pip` installed on your system, you must install them first.

### For Windows:
You can install Python directly from your command prompt or PowerShell using `winget` (Windows Package Manager). This will also automatically install `pip`:
```powershell
winget install -e --id Python.Python.3.12
```
*Note: Restart your terminal after installation to ensure the `python` and `pip` commands are recognized.*

### For macOS / Linux:
You can install Python using Homebrew (macOS) or your native package manager (Linux).
```bash
# macOS (using Homebrew)
brew install python

# Ubuntu / Debian
sudo apt update
sudo apt install python3 python3-pip
```
To verify your installation, run:
```bash
python --version
pip --version
```
