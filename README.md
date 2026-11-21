# LRT_meldog_documentation

instalacja 
1. sklonowanie repozytorium i wejście do folderu projektu(source)
2. utworzenie środowiska
   * python -m venv .venv
   * Windows:      .venv\Scripts\activate
   * macOS/Linux:  source .venv/bin/activate
3. instalacja rzeczy do zbudowania dokumentacji(?)
   * python -m pip install -r requirements.txt
4. budowa dokumentacji
   * make html
   * Windows PowerShell: .\make.bat html
   * lub jeśli make nie działa: python -m sphinx -b html . _build/html

