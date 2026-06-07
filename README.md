# AI Marketing Engine Suite — Week 6 Project

A premium, interactive local suite and dashboard designed to showcase and generate all marketing assets for the Week 6 Project Assignment: **"Build Your AI Marketing Engine"** under the AI Creators Arena 2026.

This project implements a fully working local dashboard representing:
* **The Brand Bible (Single Source of Truth)** for **AeroBeans Coffee** (AI-powered specialty coffee subscription).
* **Storefront Preview (Lovable Landing Page Simulator)**.
* **Telegram Business Assistant Bot Simulator** with automatic WhatsApp redirection.
* **n8n Content Creation & Google Sheets Logging Flow**.

---

## 🚀 Features

* **Brand Bible Hub**: View the 15-point brand identity (Mission, Customer Psychology, Strategic Positioning, GTM Roadmap).
* **Storefront Simulator**: Interactive mockup of a conversion-focused landing page featuring subscription catalog cards and direct Telegram chatbot CTA triggers.
* **Telegram Chat Assistant**: An interactive chatbot widget simulating BotPress automated flows. The bot handles initial queries and uses a redirection rule to forward checkout requests directly to WhatsApp (`https://wa.me/...`).
* **n8n Automator Playground**: Simulates a weekly cron loop that calls the AI CMO model, sanitizes the JSON response, and logs it directly into a local data sheet.
* **Word Document Generator**: Runs a python script using `python-docx` to compile the Brand Bible, weekly marketing content, and placeholder frames into a ready-to-submit `.docx` report.

---

## 🛠️ Installation & Setup

Ensure you have Python 3.10+ installed on your computer.

1. **Navigate to the Project Folder**:
   ```bash
   cd "week 6-nxtwave"
   ```

2. **Install Dependencies**:
   ```bash
   pip install flask python-docx
   ```

3. **Run the local Server**:
   ```bash
   python app.py
   ```

4. **Access the Dashboard**:
   Open your browser and go to `http://localhost:5000` (or `http://127.0.0.1:5000`).

---

## 📄 Submission Files

* **Download Word Document**: Click the **"Download Docx Report"** button in the dashboard top-bar to export `AI_Creators_Arena_Week_6_Submission.docx`.
* **Insert Assets**: Open the file, paste your product photos and Telegram bot screenshots in the marked boxes, and upload it to Google Drive/Docs for your final submission links!
