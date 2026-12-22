# Jarvis

Jarvis ist ein modularer, local-first KI-Assistent. Version 0.1 bietet eine Terminal-Oberfläche und verbindet sich mit einem lokal laufenden Ollama-Server.

## Voraussetzungen

- Python 3.11 oder neuer
- [Ollama](https://ollama.com/) lokal installiert und gestartet
- Ein in Ollama verfügbares Chat-Modell (Standardkonfiguration: `qwen3:8b`)

## Start unter Windows / PowerShell

Repository klonen und in den Projektordner wechseln:

```powershell
git clone https://github.com/Flintii-Group/Jarvis.git
cd Jarvis
git checkout feature/first-working-version
```

Virtuelle Umgebung erstellen und aktivieren:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

Ein Modell laden (falls noch nicht vorhanden):

```powershell
ollama pull qwen3:8b
```

Jarvis starten:

```powershell
jarvis
```

Alternativ ohne Installation des CLI-Befehls:

```powershell
python -m jarvis.cli
```

## Konfiguration

Die Anwendung liest diese Umgebungsvariablen:

| Variable | Standard | Bedeutung |
| --- | --- | --- |
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama-Server |
| `JARVIS_MODEL` | `qwen3:8b` | Modellname |
| `JARVIS_TIMEOUT` | `120` | Anfrage-Timeout in Sekunden |

Beispiel für die aktuelle PowerShell-Sitzung:

```powershell
$env:JARVIS_MODEL = "qwen3:8b"
$env:OLLAMA_HOST = "http://localhost:11434"
jarvis
```

Im Chat beendet `/exit` die Sitzung und `/reset` löscht den Gesprächskontext im Arbeitsspeicher. Es gibt noch kein dauerhaftes Gedächtnis.

## Entwicklungschecks

```powershell
python -m unittest discover -s tests -v
```

## Status und nächste Schritte

Version 0.1 ist ein bewusst kleiner, funktionierender Start: Terminal-Chat, Ollama-Adapter, Konfiguration und erste Tests. Agenten, dauerhafte Memory-Funktion, Tools und grafische Oberfläche sind noch nicht implementiert.

Die Architektur steht in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), die Roadmap in [docs/ROADMAP.md](docs/ROADMAP.md) und die verbindlichen Agentenregeln in [AGENTS.md](AGENTS.md).
