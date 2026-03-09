import os
import time
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from database import init_db, get_hotel_data

# Načítanie premenných
load_dotenv()

# 1. KOMPLETNÝ COMPSET (Tvoj zoznam 11 hotelov v Trnave)
TRNAVA_COMPSET = [
    "Holiday Inn Trnava by IHG",
    "Saint Michael Boutique & Garni Hotel Trnava",
    "Hotel Arena",
    "Hotel SPECTRUM",
    "Hotel Barbakan",
    "Hotel SHEYLYS",
    "La Pension",
    "LONDON Boutique hotel & Restaurant",
    "Hotel MAXPLAZA",
    "Hotel EMPIRE",
    "Penzión Patriot"
]

# 2. DEFINÍCIA NÁSTROJOV (TOOLS)

@tool
def check_internal_status(date_str: str):
    """Zistí našu obsadenosť a aktuálnu cenu pre konkrétny dátum (YYYY-MM-DD)."""
    data = get_hotel_data(date_str)
    if data:
        return f"Náš hotel: Obsadenosť {data[1]}%, Aktuálna cena {data[2]}€."
    return "Dáta pre tento dátum v DB chýbajú."

# Vyhľadávač (bez @tool dekorátora, max 5 výsledkov pre stabilitu)
search_tool = TavilySearchResults(
    max_results=5,
    search_depth="basic",
    include_domains=["booking.com"]
)

@tool
def calculate_math(query: str):
    """Matematický nástroj na výpočet priemerov a finálnych cien cez Wolfram Alpha."""
    appid = os.getenv("WOLFRAM_ALPHA_APPID")
    url = f"http://api.wolframalpha.com/v1/result?appid={appid}&i={query}"
    try:
        response = requests.get(url, timeout=10)
        return response.text if response.status_code == 200 else "Chyba výpočtu."
    except:
        return "Matematický modul nedostupný."

# 3. HLAVNÁ FUNKCIA A LOGIKA

def main():
    init_db()
    # gpt-4o-mini je ideálny na spracovanie dlhších zoznamov mien
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    # Prísna logika pre prácu s veľkým počtom konkurentov
    system_message = (
        "Si Revenue Manager hotela v Trnave. Tvojou úlohou je navrhnúť cenu. "
        f"Sleduješ túto konkurenciu: {', '.join(TRNAVA_COMPSET)}. "
        "\nPOSTUPUJ TAKTO:\n"
        "1. Zisti našu obsadenosť cez 'check_internal_status'.\n"
        "2. Nájdi ceny čo najviac hotelov z nášho zoznamu na Booking.com (stačí, ak nájdeš aspoň 3-4 kľúčové).\n"
        "3. Z nájdených cien vypočítaj trhový priemer (Market Avg).\n"
        "4. APLIKUJ CENOVÉ PRAVIDLO:\n"
        "   - Obsadenosť < 50% => Navrhni cenu = Market Avg.\n"
        "   - Obsadenosť 50-80% => Navrhni cenu = Market Avg + 10%.\n"
        "   - Obsadenosť > 80% => Navrhni cenu = Market Avg + 25%.\n"
        "VÝSLEDOK: Vypíš prehľad nájdených cien konkurencie a tvoj finálny zaokrúhlený návrh."
    )

    # Inicializácia agenta
    tools = [check_internal_status, search_tool, calculate_math]
    agent_executor = create_react_agent(model, tools, prompt=system_message)

    print("\n" + "="*60)
    print("🏨 TRNAVA REVENUE AGENT v2.1 (Full Compset Edition)")
    print("="*60)
    print("Zadaj dátum (napr. 2026-03-17) alebo 'koniec'.")

    while True:
        try:
            user_input = input("\n👤 Tvoja otázka: ")
            if user_input.lower() in ['koniec', 'exit', 'quit']: 
                print("Systém sa vypína...")
                break
            if not user_input.strip(): continue

            print(f"🤖 Agent prehľadáva Booking.com a analyzuje 11 hotelov...\n")
            result = agent_executor.invoke({"messages": [("user", user_input)]})
            
            print("\n--- 🧠 VÝSLEDOK ANALÝZY A ODPORÚČANIE ---")
            print(result["messages"][-1].content)
            
        except KeyboardInterrupt: break
        except Exception as e: print(f"\n❌ Chyba: {e}")

if __name__ == "__main__":
    main()