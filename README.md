# Karachi Ka Safar Saathi 🚌✨

**Karachi's Daily Commuter Helper** — *Built for **CodeStorm (Hack Day Karachi)** under the **Moving the City** track.*

[![Streamlit App](https://streamlit.io)](https://streamlit.app)

---

## 🌟 Overview
Every day, millions of commuters in Karachi face uncertainty regarding public transport routes, fare comparisons, bus overcrowding, and sudden traffic bottlenecks. **Karachi Ka Safar Saathi** is an Object-Oriented Python & Streamlit web application designed to help daily travelers plan smarter, cheaper, and faster commutes across the city.

🔗 **Live Demo:** [safar-saathi-karachi.streamlit.app](https://streamlit.app)

---

## 🚀 Key Features

* **🔍 Route Search & Multi-Mode Comparison:**
  Compare estimated travel times, distances, and fares (in PKR) across Karachi's major hubs (Numaish, Surjani Town, Tower, Gulshan-e-Iqbal, Saddar, Korangi, Nazimabad, Clifton, Orangi Town, Malir, and more) for **Green Line BRT**, **Orange Line**, **Peoples Bus Service (Red Bus)**, **W-11 Minibus**, **Rickshaws**, and **Bike Rides**.
* **🚨 Live Crowdsourced Alerts (Sidebar Reporting):**
  Commuters can report bus overcrowding, traffic delays, broken-down buses, or submit custom route issues directly from the sidebar to update the real-time community alerts feed.
* **🤖 Bilingual Gemini AI Travel Guide (Urdu & Roman Urdu):**
  Powered by **Google Gemini (`gemini-3.5-flash-lite`)**, allowing users to ask natural questions in **Urdu** or **Roman Urdu** (e.g., *"Numaish se Surjani jaane ka sabse sasta tareeqa kya hai?"*) and receive actionable bus numbers, stops, fares, and commuter tips—complete with a built-in smart offline fallback mode.

---

## 🛠️ Tech Stack & Architecture

* **Language:** Python 3 (Object-Oriented Programming)
* **Frontend Framework:** Streamlit
* **AI Integration:** Google Generative AI SDK (`google-generativeai`)
* **Deployment & Secrets Management:** GitHub + Streamlit Community Cloud

### 📂 Project Structure
```text
karachi-ka-safar-saathi/
├── safar_app.py        # Streamlit UI, sidebar reporting, tabs, and state management
├── safar_logic.py      # OOP SafarSaathi class, route database, and Gemini AI handler
├── requirements.txt    # Python dependencies (streamlit, google-generativeai)
└── README.md           # Project documentation
```

---

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd karachi-ka-safar-saathi
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run safar_app.py
   ```

4. *(Optional)* Add your **Google Gemini API Key** in the sidebar or via `.streamlit/secrets.toml`:
   ```toml
   GEMINI_API_KEY = "your-api-key-here"
   ```

---

## 🏆 Hackathon Track
* **Event:** CodeStorm — Hack Day Karachi
* **Track:** Moving the City (Daily Commuter Helper)
