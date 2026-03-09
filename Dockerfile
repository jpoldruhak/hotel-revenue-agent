# Použijeme stabilný a ľahký Python obraz
FROM python:3.11-slim

# Inštalácia systémových nástrojov (voliteľné, ale dobré pre SQL a sieť)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Nastavenie pracovnej zložky - Docker ju automaticky vytvorí
WORKDIR /app

# Kopírovanie zoznamu knižníc
COPY requirements.txt .

# Inštalácia Python balíkov
# Pridáme --prefer-binary, aby nesťahoval zdrojové kódy, ale hotové balíky
RUN pip install --no-cache-dir --default-timeout=1000 --prefer-binary -r requirements.txt

# Kopírovanie zvyšku kódu (zložka src)
COPY . .

# Príkaz na spustenie agenta (uprav si podľa názvu tvojho súboru)
CMD ["python", "src/main.py"]