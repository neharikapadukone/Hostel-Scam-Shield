<div align="center">

# 🛡️ Hostel Scam Shield

**AI-powered family second line of defence against voice-cloning hostel emergency scams.**

Built with **Detectif.AI** (*Aletheia* deepfake detection + *Eidos* speaker verification) and an offline human-in-the-loop family memory challenge.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License" />
  <img src="https://img.shields.io/badge/AI-Detectif.AI-6C63FF?style=for-the-badge" alt="Detectif.AI" />
</p>

<br/>

</div>

---

## 💡 Why This Matters

Emergency "hostel scam" calls exploit panic—using AI voice cloning to mimic a student in distress and pressure families into sending money fast. **Hostel Scam Shield** adds a calm, two-layer check before anyone acts.

## ✨ Key Features

- **Deepfake Detection (`Aletheia`)** — Screens call audio for signs of AI-generated or cloned speech.
- **Speaker Verification (`Eidos`)** — Checks whether the voice matches the expected caller profile.
- **Offline Family Memory Challenge** — Human-in-the-loop verification using shared personal context that scammers cannot easily guess.
- **Lightweight Setup** — Single-file Python application (`app.py`) with clean dependency management.

## 🔁 How It Works

| Step | Stage | What Happens |
| :---: | :--- | :--- |
| **1** | **Audio Check** | A suspicious or urgent call recording is passed to the app. |
| **2** | **Aletheia** | Analyzes the audio for synthetic or cloned voice patterns. |
| **3** | **Eidos** | Verifies the caller's voice against known speaker characteristics. |
| **4** | **Human Check** | If flagged or uncertain, prompts an offline family memory challenge before any action is taken. |

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone [https://github.com/neharikapadukone/Hostel-Scam-Shield.git](https://github.com/neharikapadukone/Hostel-Scam-Shield.git)
cd Hostel-Scam-Shield

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```
## 📸 Screenshots

### 1. Student Setup & Voiceprint Enrollment
<p align="center">
  <img src="assets/11.png" width="49%" alt="Student Setup" />
  <img src="assets/12.png" width="49%" alt="Voiceprint Enrolled & Profile Locked" />
</p>

### 2. Parent Home & Caller Audio Check
<p align="center">
  <img src="assets/13.png" width="49%" alt="Parent Home & Caller Check" />
  <img src="assets/14.png" width="49%" alt="Recording Caller Audio" />
</p>

### 3. Genuine Voice Passed + Memory Challenge
<p align="center">
  <img src="assets/15.png" width="49%" alt="Genuine Human Voice Detected" />
  <img src="assets/16.png" width="49%" alt="Identity Confirmed via Memory Question" />
</p>

### 4. AI Voice Clone Flagged (High Scam Risk)
<p align="center">
  <img src="assets/17.png" width="49%" alt="AI Voice Clone Detected (94%)" />
  <img src="assets/18.png" width="49%" alt="Memory Challenge & Warden Contact" />
</p>
