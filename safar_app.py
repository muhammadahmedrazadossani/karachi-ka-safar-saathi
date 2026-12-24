import streamlit as st
from safar_logic import SafarSaathi

st.set_page_config(page_title="Karachi Ka Safar Saathi-🚇🚌", page_icon="🚌", layout="centered")

system = SafarSaathi()

if "reports" not in st.session_state:
    st.session_state.reports = [
        {"time": "Abhi (Just now)", "route": "Numaish → Surjani Town", "ride": "Green Line BRT 🚌", "issue": "Station par bohat rush hai (Crowded) 🧍‍♂️🧍‍♂️"},
        {"time": "10 mins ago", "route": "Tower → Gulshan-e-Iqbal", "ride": "Peoples Bus (R-1) 🚌", "issue": "University Road par traffic jam ki wajah se 15 min delay ⏳🚧"},
        {"time": "25 mins ago", "route": "Saddar → Korangi", "ride": "Peoples Bus (R-3) 🚌", "issue": "Jam Sadiq Bridge par traffic slow chal rahi hai 🐢"}
    ]

# --- LEFT SIDEBAR ---
with st.sidebar:
    st.header("Karachi Ka Safar Saathi 🚌")
    st.caption("Karachi's Smart Commuter Helper")

    st.divider()

    # Report Delay / Rush Form
    st.subheader("📢 Live Alert Report Karein")
    rep_route = st.selectbox("📍 Route Chunein:", [
        "Numaish → Surjani Town",
        "Tower → Gulshan-e-Iqbal",
        "Saddar → Korangi",
        "Nazimabad → Clifton",
        "Orangi Town → Numaish",
        "Malir → Tower",
        "Apna Route Khud Likhein ✍️"
    ])

    if rep_route == "Apna Route Khud Likhein ✍️":
        final_route = st.text_input("🗺️ Route likhein:", placeholder="e.g. Naya Nazimabad → Saddar")
    else:
        final_route = rep_route

    rep_ride = st.selectbox("🚍 Sawari:", [
        "Green Line BRT 🚌",
        "Orange Line BRT 🚌",
        "Peoples Bus (Red Bus) 🚌",
        "W-11 / Local Minibus 🚐",
        "Rickshaw / Car 🛺🚗"
    ])

    rep_issue = st.radio("⚠️ Kya Masla Hai?", [
        "Bus mein bohat rush hai (Crowded) 🧍‍♂️",
        "Traffic ki wajah se late hai (Delayed) ⏳",
        "Bus kharab / Rasta band hai 🚧",
        "AC band hai / Overcharging 🥵💰",
        "Apni taraf se report likhein ✍️"
    ])

    custom_text = ""
    if rep_issue == "Apni taraf se report likhein ✍️":
        custom_text = st.text_area("📝 Apni report likhein:", placeholder="Misal: Lasbela chowk par traffic jam hai...")

    if st.button("Submit Live Report 🚨", use_container_width=True):
        if not final_route.strip():
            st.warning("⚠️ Pehle route likhein!")
        elif rep_issue == "Apni taraf se report likhein ✍️" and not custom_text.strip():
            st.warning("⚠️ Apni custom report likhein!")
        else:
            final_issue = custom_text.strip() if rep_issue == "Apni taraf se report likhein ✍️" else rep_issue
            st.session_state.reports.insert(0, {
                "time": "Just now 🔴",
                "route": final_route,
                "ride": rep_ride,
                "issue": final_issue
            })
            st.success("✅ Shukriya! Aapki report live board par lag gayi hai.")

    st.divider()

    st.subheader("🔑 Gemini AI Status")
    gemini_key = st.secrets.get("GEMINI_API_KEY", "")
    if gemini_key:
        st.success("Gemini AI Connected! 🤖✅")
    else:
        gemini_key = st.text_input("Google Gemini API Key:", type="password", placeholder="AIzaSy...")
        st.info("💡 Smart Demo Mode Active")
# --- MAIN SCREEN ---
st.title("Safar Saathi - Smart Transportation 🚌✨")
st.markdown("**Karachi ke rozana safar karne walon ka humsafar** — *Kiraya 💰, Waqt ⏱️, Live Traffic Alerts 🚨 aur Urdu AI 🤖*")

# Quick Stats Bar
m1, m2, m3 = st.columns(3)
m1.metric("🏙️ Covered Areas", "15+ Stops", "Karachi")
m2.metric("🚌 Transport Modes", "5 Options", "BRT to Bike")
m3.metric("🚨 Live Alerts", f"{len(st.session_state.reports)} Reports", "Active")

st.divider()

tab1, tab2, tab3 = st.tabs([
    "🔍 Search & Compare Routes",
    "🚨 Live Commuter Alerts",
    "🤖 Ask Gemini (Urdu / Roman)"
])

# --- TAB 1: SEARCH & COMPARE ---
with tab1:
    st.subheader("🗺️ Apna Safar Search aur Compare Karein")
    areas = [
        "Numaish", "Surjani Town", "Tower", "Gulshan-e-Iqbal",
        "Saddar", "Korangi", "Nazimabad", "Clifton",
        "Orangi Town", "Malir", "North Nazimabad", "DHA", "University Road"
    ]

    col1, col2 = st.columns(2)
    with col1:
        start_area = st.selectbox("📍 Kahan se (From):", areas, index=0)
    with col2:
        end_area = st.selectbox("🏁 Kahan tak (To):", areas, index=1)

    if st.button("Compare Best Rides 🚀", use_container_width=True):
        if start_area == end_area:
            st.warning("⚠️ Start aur End area alag-alag select karein!")
        else:
            st.success(f"🎉 **{start_area}** se **{end_area}** ke behtareen safar ke options:")
            options = system.find_routes(start_area, end_area)

            # Top 3 Highlight Cards
            c1, c2, c3 = st.columns(3)
            c1.info(f"**💰 Sabse Sasta**\n\n{options[0]['Fare']}")
            c2.warning(f"**⏱️ Andazan Waqt**\n\n{options[0]['Time']}")
            c3.success(f"**📏 Faasla**\n\n{options[0].get('Distance', '~15 km')}")


            # Detailed Comparison Table
            st.table(options)

# --- TAB 2: LIVE REPORTS FEED ---
with tab2:
    st.subheader("🚨 Musafiron ki Taza Reports (Live Feed)")
    st.caption("👈 Left sidebar se apni report submit karein—woh foran yahan sabse upar nazar aayegi!")
    for r in st.session_state.reports:
        st.warning(f"🕒 **{r['time']}** | 📍 **{r['route']}** ({r['ride']})\n\n👉 {r['issue']}")

# --- TAB 3: BONUS GEMINI URDU / ROMAN URDU ---
with tab3:
    st.subheader("🤖 Gemini AI se Urdu ya Roman Urdu mein Route Puchein")
    st.caption("💬 Misal: *'Naya Nazimabad se Saddar jaane ka sabse sasta aur aasan tareeqa kya hai?'* ya *'مجھے ملیر سے ٹاور جانا ہے'*")

    user_q = st.text_area("✍️ Apna sawal likhein:", placeholder="Yahan Roman Urdu ya Urdu mein apna route puchein...")

    if st.button("Gemini se Puchein ✨🚀", use_container_width=True):
        if not user_q.strip():
            st.warning("⚠️ Pehle apna sawal likhein!")
        else:
            with st.spinner("🤖 Safar Saathi Karachi ke routes check kar raha hai..."):
                answer = system.ask_gemini_urdu(user_q, gemini_key)
                st.success("📍 **Safar Saathi AI Guide:**")
                st.markdown(answer)
