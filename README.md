# 🏨 AI Hotel Revenue Agent (Trnava Edition)

Tento projekt predstavuje inteligentného agenta pre **Revenue Management**, postaveného na frameworku **LangGraph**. Agent automatizuje proces analýzy trhu v Trnave, porovnáva internú obsadenosť s cenami konkurencie na **Booking.com** a navrhuje optimálnu cenovú stratégiu pomocou **Wolfram Alpha**.



---

## 🚀 Hlavné funkcie

* **Interaktívny Brain (GPT-4o-mini):** Agent komunikuje v prirodzenom jazyku a chápe kontext hotelového biznisu.
* **Real-time Market Monitoring:** Cez rozhranie **Tavily** skenuje aktuálne ceny 11 kľúčových konkurentov v Trnave priamo na Booking.com.
* **Interná SQL Databáza:** Sleduje obsadenosť a základné ceny hotela na celý rok 2026.
* **Matematická Presnosť:** Výpočty cenovej elasticity a priemerov deleguje na **Wolfram Alpha**, čím eliminuje chyby LLM v matematike.
* **Dockerized:** Celá aplikácia beží v izolovanom kontajneri, pripravená na okamžité nasadenie.

---

## 🧠 Cenová logika (Strategy)

Agent nie je len "chatbot", riadi sa prísnou biznis logikou definovanou v systéme:

| Obsadenosť hotela | Navrhovaná stratégia |
| :--- | :--- |
| **Pod 50 %** | Cena na úrovni trhového priemeru (Market Avg) |
| **50 % – 80 %** | Market Avg + **10 %** |
| **Nad 80 %** | Market Avg + **25 %** |

---

## 🛠 Technický Stack

* **Framework:** LangGraph (Stateful Multi-Actor Applications)
* **LLM:** OpenAI GPT-4o-mini
* **Search Engine:** Tavily AI (cielené na Booking.com)
* **Math Engine:** Wolfram Alpha API
* **Database:** SQLite 3
* **Runtime:** Docker & Docker Compose

---

## 📦 Inštalácia a spustenie

### 1. Príprava prostredia
Vytvorte súbor `.env` v koreňovom priečinku a vložte svoje API kľúče (použite `.env.example` ako šablónu):

```env
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
WOLFRAM_ALPHA_APPID=...
