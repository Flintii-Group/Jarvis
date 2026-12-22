# Jarvis

Jarvis ist ein modularer, lokal betriebener KI-Assistent. Die aktuelle Testversion verbindet lokale Spracherkennung (faster-whisper), Ollama als Sprachmodell und lokale Browser-Sprachausgabe.

## Schnellstart unter Windows

1. Python 3.10+ und [Ollama](https://ollama.com/download) installieren.
2. Ollama starten und das Modell laden: `ollama pull gemma4:e2b`
3. Im Projektordner PowerShell öffnen und einmalig ausführen: `./setup.ps1`
4. Jarvis starten: `./start.ps1`
5. `http://127.0.0.1:8765` öffnen und auf **Sprechen** klicken. Beim ersten Sprachaufruf lädt faster-whisper das STT-Modell `small`; das benötigt Internet und kann einige Minuten dauern. Danach läuft die Erkennung lokal.

Wenn PowerShell die Skriptausführung blockiert, einmalig für das aktuelle Terminal: `Set-ExecutionPolicy -Scope Process Bypass`, danach das Skript erneut starten.

## Was bereits lokal läuft

- **Spracheingabe:** faster-whisper, Modell `small`, Deutsch, CPU-int8 als kompatibler Standard.
- **Antworten:** Ollama mit dem lokal installierten Modell `gemma4:e2b`.
- **Sprachausgabe:** lokale deutsche Browser-Stimme, sofern das Betriebssystem eine solche bereitstellt. Der Schalter „Antworten vorlesen“ steuert sie.
- **Textchat:** weiterhin direkt im Dashboard möglich.

Die erste Version arbeitet noch per Tastendruck und in Gesprächsrunden. Ein Wake-Word wie „Hey Jarvis“, das im Hintergrund lokal wartet, ist noch nicht eingebaut. Quest 3 und Smartphone sind ebenfalls noch keine verbundenen Clients.

## Konfiguration

| Variable | Standard |
|---|---|
| `JARVIS_FILES_DIR` | `~/JarvisDateien` |
| `JARVIS_MODEL` | `gemma4:e2b` |
| `JARVIS_OLLAMA_URL` | `http://127.0.0.1:11434` |
| `JARVIS_PORT` | `8765` |
| `JARVIS_STT_MODEL` | `small` |
| `JARVIS_STT_DEVICE` | `cpu` |
| `JARVIS_STT_COMPUTE_TYPE` | `int8` |

Für die erste Installation ist CPU-int8 gewählt, damit die Spracherkennung ohne CUDA-Sonderinstallation funktioniert. Das STT-Modell kann mit `JARVIS_STT_MODEL=base` kleiner und schneller oder mit `medium` größer und langsamer gewählt werden.

## Tests

`python -m unittest`

## Sicherheit und Grenzen

Jarvis bindet den Webserver weiterhin nur an `127.0.0.1`. Ollama darf nicht öffentlich erreichbar gemacht werden. Spracheingaben werden lokal verarbeitet; das Herunterladen des STT-Modells beim ersten Start ist die einzige notwendige externe Modellübertragung. Lokale Inferenz vermeidet API-Minutenkosten, ist aber von Hardware und dem laufenden PC abhängig.
