import google.generativeai as genai

class SafarSaathi:
    def __init__(self):
        # Karachi ke mashhoor routes (Time in mins, Fare in PKR)
        self.routes = {
            ("Numaish", "Surjani Town"): [
                {"Ride": "Green Line BRT 🚌", "Time": "45 mins", "Fare": "Rs. 55"},
                {"Ride": "Rickshaw 🛺", "Time": "55 mins", "Fare": "Rs. 650"},
                {"Ride": "Bike Ride 🏍️", "Time": "40 mins", "Fare": "Rs. 320"},
            ],
            ("Tower", "Gulshan-e-Iqbal"): [
                {"Ride": "Peoples Bus (R-1) 🚌", "Time": "50 mins", "Fare": "Rs. 50"},
                {"Ride": "W-11 Minibus 🚐", "Time": "60 mins", "Fare": "Rs. 40"},
                {"Ride": "Rickshaw 🛺", "Time": "40 mins", "Fare": "Rs. 500"},
                {"Ride": "Bike Ride 🏍️", "Time": "30 mins", "Fare": "Rs. 250"},
            ],
            ("Saddar", "Korangi"): [
                {"Ride": "Peoples Bus (R-3) 🚌", "Time": "45 mins", "Fare": "Rs. 50"},
                {"Ride": "Rickshaw 🛺", "Time": "35 mins", "Fare": "Rs. 450"},
                {"Ride": "Bike Ride 🏍️", "Time": "28 mins", "Fare": "Rs. 220"},
            ],
            ("Nazimabad", "Clifton"): [
                {"Ride": "Green Line + Peoples Bus 🚌", "Time": "65 mins", "Fare": "Rs. 100"},
                {"Ride": "Rickshaw 🛺", "Time": "50 mins", "Fare": "Rs. 700"},
                {"Ride": "Bike Ride 🏍️", "Time": "38 mins", "Fare": "Rs. 350"},
            ]
        }

    def find_routes(self, start, end):
        if (start, end) in self.routes:
            return self.routes[(start, end)]
        elif (end, start) in self.routes:
            return self.routes[(end, start)]
        else:
            return [
                {"Ride": "Peoples Bus / Local Coach 🚌", "Time": "55 mins", "Fare": "Rs. 50 - 80"},
                {"Ride": "Rickshaw 🛺", "Time": "40 mins", "Fare": "Rs. 500 - 650"},
                {"Ride": "Bike Ride 🏍️", "Time": "30 mins", "Fare": "Rs. 250 - 350"},
            ]

    def ask_gemini_urdu(self, user_question, api_key=""):
        # 1. Agar user ne Gemini API key di hai toh asli Gemini use karein
        if api_key.strip():
            try:
                genai.configure(api_key=api_key.strip())
                model = genai.GenerativeModel("gemini-3.5-flash-lite")
                prompt = (
                    "Tum 'Safar Saathi' ho, Karachi ke daily commuters ke liye ek smart travel assistant. "
                    "User jis zuban mein puche (Roman Urdu ya Urdu), usi zuban mein mukhtasir, madadgar jawab do. "
                    "Karachi ki buses (Green Line, Peoples Bus R-1/R-2/R-3, W-11, Red Bus), andazan kiraya (PKR) aur waqt zaroor batao.\n\n"
                    f"User ka sawal: {user_question}"
                )
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                return f"⚠️ Gemini API Error: {e}\n\n(API key check karein ya neeche bina key ke demo mode chala kar dekhein)."

        # 2. Smart Offline Fallback (Agar API key na ho tab bhi demo chale)
        q = user_question.lower()
        if "surjani" in q or "numaish" in q:
            return "🚌 **Numaish se Surjani Town** ke liye sabse behtareen option **Green Line BRT** hai! Kiraya sirf **Rs. 55** hai aur AC bus mein taqreeban **45 minute** lagte hain."
        elif "gulshan" in q or "tower" in q:
            return "🚌 **Tower se Gulshan-e-Iqbal** jaane ke liye aap **Peoples Bus Route R-1** ya **W-11** le sakte hain. Kiraya **Rs. 40 se 50** ke darmiyan hai aur waqt **50 se 60 minute** lagta hai."
        elif "korangi" in q or "saddar" in q:
            return "🚌 **Saddar se Korangi** ke liye **Peoples Bus Route R-3** seedha jaati hai. Kiraya **Rs. 50** hai aur safar taqreeban **45 minute** ka hai."
        elif "clifton" in q or "nazimabad" in q:
            return "🚌 **Nazimabad se Clifton** ke liye pehle **Green Line** se Numaish aayein, aur wahan se **Peoples Bus** pakrein. Total kiraya taqreeban **Rs. 100** hoga."
        else:
            return (
                "🤖 **Safar Saathi Guide:** Karachi mein sasta aur AC safar karne ke liye **Peoples Bus Service (Red Bus)** ya **Green Line BRT** behtareen hain (kiraya Rs. 50 - 80). "
                "Agar aapko jaldi pahunchna hai toh **Bike Ride (Bykea/InDrive)** Rs. 200-350 mein mil jayegi.\n\n"
                "*(Tip: Left sidebar mein apni free Google Gemini API Key dalein toh main Karachi ke har gali-mohallay ka exact AI route bata sakta hoon!)*"
            )
