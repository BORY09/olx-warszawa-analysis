# OLX Data Analysis

Projekt analizy danych z OLX – przykład do portfolio analityka danych.  

---

## Struktura projektu
olx-data-analysis/
├─ notebook/
│  ├─ analysis.ipynb       # główny notebook z analizą
│  └─ output/              # folder na wykresy i statystyki generowane automatycznie
├─ data/
│  └─ olx_warszawa.csv     # dane źródłowe
├─ scraper.py              # skrypt do pobierania danych z OLX (opcjonalnie)
├─ requirements.txt        # lista paczek Python
├─ README.md
## Wymagania

- Python 3.10+  
- Paczki: `pandas`, `numpy`, `matplotlib`, `beautifulsoup4`, `lxml`, `selenium`  
- (Opcjonalnie, jeśli używasz Firefoxa: `geckodriver-autoinstaller`)  

Instalacja paczek:

```bash
pip install -r requirements.txt

## FUNKCJONALNOŚCI
Scraper danych z OLX – pobiera ogłoszenia (tytuł, cena, lokalizacja).
Czyszczenie danych – usuwanie brakujących wartości i konwersja typów danych.
Analiza podstawowa – liczba ogłoszeń, średnia, mediana, min/max cen.
Statystyki opisowe – zapis do CSV (data/output/stats_prices.csv).
Wizualizacja danych:
Histogram cen mieszkań (data/output/histogram_prices.png)
Boxplot cen mieszkań (data/output/boxplot_prices.png)
Zapis wyników – wszystkie wykresy i statystyki zapisane w folderze data/output.
