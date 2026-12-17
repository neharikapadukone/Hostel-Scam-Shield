# Hostel Scam Shield
AI-powered family second line of defence against voice-cloning hostel emergency scams, built with Detectif.AI (**Aletheia** deepfake detection + **Eidos** speaker verification) and an offline human-in-the-loop family memory challenge.

# 🛡️ Hostel Scam Shield

> Helping students spot fake hostel listings, shady brokers, and deposit scams before they pay a single rupee.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## Problem Statement
<!-- Keep your existing problem statement right here! -->

---

## 💡 The Solution & Key Features

**Hostel Scam Shield** is a web app that analyzes hostel listings, messages, and rental details to flag common scam patterns before students commit money or personal info. Instead of relying on guesswork, users get an instant breakdown of potential red flags so they can make safer housing decisions.

**Key Features:**
* **Instant Red-Flag Detection:** Scans listing text and rental terms for common scam tactics (e.g., urgent deposit demands, unrealistic pricing, suspicious payment requests).
* **Risk Scoring:** Gives a clear risk assessment so users can quickly tell whether a listing looks safe, questionable, or high-risk.
* **Actionable Breakdown:** Explains *why* a listing was flagged instead of just outputting a label.
* **Fast, Clean UI:** Built with Streamlit for a lightweight, easy-to-use experience right in the browser.

*(Tip: Swap or add any specific features from your modules—like DETECTIF.AI, ALETHEIA, or EIDOS—right here so reviewers see what makes your architecture unique.)*

---

## 🎥 Demo & Screenshots

<!-- Option A: Drag and drop an .mp4 directly into GitHub's README editor to auto-embed a video player -->
<!-- Option B: Replace the paths below with screenshots stored in an assets/ folder -->

| Input Listing | Risk Analysis & Flags |
| :---: | :---: |
| ![Input Screen](assets/input.png) | ![Analysis Output](assets/output.png) |

---

## ⚙️ How It Works

1. **User Input:** Paste a hostel listing, WhatsApp/broker message, or rental details into the app.
2. **Analysis Pipeline:** The input is evaluated against scam indicators and verification checks.
3. **Risk Scoring:** The app calculates an overall risk level based on the detected flags.
4. **Clear Feedback:** Results and specific warning signs are displayed in the UI so the user knows what to watch out for.

---

## 🛠️ Tech Stack

* **Language:** Python
* **Frontend / App Framework:** Streamlit (`localhost:8501`)
* **Core Tools:** *(Add any libraries/APIs you used, e.g., Regex, Pandas, Gemini API, etc.)*

---

## 🚀 Quick Start (Run Locally)

Clone the repository and run the app in a few commands:

```bash
git clone [https://github.com/](https://github.com/)<your-username>/Hostel-Scam-Shield.git
cd Hostel-Scam-Shield
pip install -r requirements.txt
streamlit run app.py
