import os
from pathlib import Path

def create_core_booth_structure():
    # Basis-Pfad definieren
    base_path = Path(r"C:\Users\bernd\Documents\MALAB\EigPythonPrg\clothing_analysator\core_boot")
    
    # Definition der benötigten Verzeichnisse basierend auf der 3-Schichten-Architektur
    directories = [
        "config",                   # Konfigurationsdateien und Befehls-Matrizen
        "core",                     # Zentrale Applikationslogik und Bootstrapper
        "engine",                   # Layer 1: Raw LLM Response / Protokoll-Engines (VISCA, RTSP)
        "analysis",                 # Layer 2: Analysis Objects (Validierung, Zustandstracking)
        "presentation",             # Layer 3: Presentation Layer (API-Endpunkte, UI-Schnittstellen)
        "utils"                     # Hilfsfunktionen (Netzwerk-Sockets, Logger)
    ]
    
    print(f"Starte Erstellung der Core-Booth Struktur in:\n--> {base_path}\n")
    
    # 1. Basis-Verzeichnis erstellen falls nicht vorhanden
    base_path.mkdir(parents=True, exist_ok=True)
    
    # 2. Unterstrukturen und Init-Dateien anlegen
    for folder in directories:
        folder_path = base_path / folder
        folder_path.mkdir(exist_ok=True)
        
        # Erstelle eine leere __init__.py für saubere Python-Imports
        init_file = folder_path / "__init__.py"
        init_file.touch(exist_ok=True)
        
        print(f"  [Erstellt] {folder_path.name}/ (inkl. __init__.py)")
        
    # 3. Eine zentrale Startdatei im Hauptverzeichnis anlegen
    main_file = base_path / "main.py"
    main_file.touch(exist_ok=True)
    print(f"\n  [Erstellt] Hauptdatei: {main_file.name}")
    
    print("\n✓ Struktur erfolgreich und architektonisch konform aufgebaut!")

if __name__ == "__main__":
    create_core_booth_structure()
