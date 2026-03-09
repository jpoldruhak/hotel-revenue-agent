\# 🏨 AI Hotel Revenue Manager (Lekcia 8)



Tento projekt implementuje inteligentného agenta pre hotelierstvo pomocou \*\*LangGraph\*\* a \*\*Dockeru\*\*.



\## 🚀 Funkcionalita

Agent dokáže analyzovať výhodnosť cien hotela kombináciou troch zdrojov:

1\. \*\*SQLite Database\*\*: Interné dáta o obsadenosti.

2\. \*\*Tavily Search\*\*: Real-time prieskum cien konkurencie na internete.

3\. \*\*Wolfram Alpha\*\*: Presné matematické výpočty pre cenovú optimalizáciu.



\## 🛠 Tech Stack

\- \*\*Framework\*\*: LangGraph (ReAct Agent)

\- \*\*Model\*\*: OpenAI GPT-4o

\- \*\*Prostredie\*\*: Docker \& Docker Compose

\- \*\*MCP Nástroje\*\*: SQL, Tavily Search, Wolfram Alpha



\## 📦 Inštalácia a spustenie

1\. Vytvorte súbor `.env` a vložte API kľúče (viď `.env.example`).

2\. Spustite projekt:

&nbsp;  ```bash

&nbsp;  docker compose up --build

