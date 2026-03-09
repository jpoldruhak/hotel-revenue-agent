import os
import time
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from database import init_db, get_hotel_data

load_dotenv()

# --- TOOL 1: SQL ---
@tool
def check_internal_occupancy(date: str):
    """Zistí obsadenosť a cenu nášho hotela (formát YYYY-MM-DD)."""
    data = get_hotel_data(date)
    if data:
        return f"Náš hotel: Obsadenosť {data[1]}%, Cena {data[2]}€."
    return "Žiadne interné dáta pre tento dátum."

# --- TOOL 2: Search ---
search_tool = TavilySearchResults(max_results=3)

# --- TOOL 3: Wolfram Alpha (Priame API volanie bez bugov) ---
@tool
def calculate_math(query: str):
    """Použi na matematické výpočty, percentá a analýzu tržieb."""
    appid = os.getenv("WOLFRAM_ALPHA_APPID")
    # Používame Short Answers API, ktoré je rýchle a stabilné
    url = f"http://api.wolframalpha.com/v1/result?appid={appid}&i={query}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.text
        else:
            return f"Wolfram Alpha nemohol vypočítať výsledok (Status: {response.status_code})."
    except Exception as e:
        return f"Chyba pri komunikácii s Wolfram Alpha: {str(e)}"

# Inicializácia
init_db()
model = ChatOpenAI(model="gpt-4o", temperature=0)
tools = [check_internal_occupancy, search_tool, calculate_math]

# Vytvorenie agenta
agent_executor = create_react_agent(model, tools)

def main():
    print("\n--- 🏨 HOTEL REVENUE AGENT ONLINE ---")
    query = (
        "Analyzuj 17. marec 2026. Zisti našu obsadenosť v DB, "
        "nájdi ceny 4* hotelov v Bratislave na webe a navrhni "
        "optimálnu cenu pomocou Wolframu. Ak máme nad 80% obsadenosť, "
        "navrhni zvýšenie ceny o 15%."
    )
    
    print(f"Spúšťam analýzu trhu...\n")
    
    try:
        # Spustenie agenta
        result = agent_executor.invoke({"messages": [("user", query)]})
        
        print("\n--- 🧠 VÝSLEDOK ANALÝZY ---")
        print(result["messages"][-1].content)
    except Exception as e:
        print(f"\n❌ Došlo k chybe pri behu agenta: {e}")
    
    # Udrží kontajner nažive (zelený v Docker Desktop)
    print("\n✅ Hotovo. Kontajner zostáva bežať pre tvoju kontrolu (CTRL+C pre ukončenie).")
    while True:
        time.sleep(10)

if __name__ == "__main__":
    main()