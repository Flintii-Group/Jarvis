# Jarvis

Jarvis ist ein modularer, möglichst lokal betriebener KI-Assistent. Ziel ist eine erweiterbare Anwendung mit einer zentralen Steuerung, austauschbaren Modellanbietern, spezialisierten Agenten, Werkzeugen, Gedächtnis und mehreren Benutzeroberflächen.

## Projektstatus

Die Basisversion bietet ein lokales Web-Dashboard mit Text- und Spracheingabe, lokalem Modell über Ollama und begrenzten Datei-Werkzeugen. Der Systemprompt ist jetzt in versionierte Markdown-Bausteine aufgeteilt. Die lokale Spracharchitektur ist dokumentiert; lokale STT-/TTS-Adapter und echte Streaming-Sprachsitzungen sind noch nicht implementiert.

## Start

1. [Ollama](https://ollama.com/download) (aktuelle Version) und Python 3.10+ installieren.
2. Modell laden: `ollama pull gemma4:e2b`
3. Im Projektordner: `python -m interface.server`
4. <http://127.0.0.1:8765> öffnen.

Eigene Dateien in den Ordner `JarvisDateien` im Benutzerverzeichnis legen. Für die bestehende Basisversion sind keine weiteren Python-Pakete nötig.

| Variable | Standard |
|---|---|
| `JARVIS_FILES_DIR` | `~/JarvisDateien` |
| `JARVIS_MODEL` | `gemma4:e2b` |
| `JARVIS_OLLAMA_URL` | `http://127.0.0.1:11434` |
| `JARVIS_PORT` | `8765` |

Tests: `python -m unittest`

## Sprache und Geräte

Die Zielarchitektur nutzt lokale Spracherkennung (zunächst faster-whisper), Ollama für das Sprachmodell und lokale Sprachausgabe (zunächst Piper). Dadurch ist Jarvis nicht von einer nutzungsabhängigen Realtime-API abhängig. Das ist nicht grenzenlos: Leistung und Verfügbarkeit hängen von Hardware und dem laufenden Host-PC ab.

- Der Desktop-PC ist der vorgesehene Inferenz-Host.
- Meta Quest 3 und durchschnittliche Smartphones sind Clients für Mikrofon, Browser-Oberfläche und Audiowiedergabe. Sie sollen das große Sprachmodell nicht selbst ausführen.
- Für Fernzugriff ist ein abgesicherter VPN-Zugang vorgesehen. Ollama darf nicht direkt öffentlich erreichbar sein.

Details: [Voice Architecture](docs/VOICE_ARCHITECTURE.md) und [Local Runtime](docs/LOCAL_RUNTIME.md).

## Grenzen der aktuellen Basisversion

- Spracheingabe ist derzeit begrenzt und noch keine durchgehende Echtzeit-Sprachsitzung.
- Vorlesen nutzt aktuell verfügbare Browser-Stimmen.
- Lesen: nur Textdateien, max. 6000 Zeichen. Kein PDF oder Word.
- Öffnen: nur Dokumente und Medien, keine Programme.
- Gespräch nur im Arbeitsspeicher.

## Leitprinzipien

- **Local-first:** lokale Modelle und lokale Datenverarbeitung bevorzugen.
- **Modular:** Kernlogik, Modelle, Gedächtnis, Werkzeuge, Sprache und Oberfläche sauber trennen.
- **Austauschbar:** Anbieter und Komponenten über klare Schnittstellen integrieren.
- **Sicher:** Geheimnisse nicht ins Repository schreiben; Werkzeuge mit minimal nötigen Berechtigungen ausführen.
- **Testbar:** neue Funktionen mit passenden Tests und nachvollziehbarer Dokumentation liefern.
- **Wartbar:** kleine Änderungen, klare Verantwortlichkeiten und regelmäßige technische Bereinigung.

## Zusammenarbeit mit OpenCode

OpenCode übernimmt die Implementierung anhand klar abgegrenzter Aufgaben. Vor jeder Änderung soll es den vorhandenen Code prüfen; nach jeder Änderung soll es formatieren, linten, testen und ungenutzten oder veralteten Code bereinigen, ohne funktionierende Bereiche unnötig umzubauen. Die Regeln in [AGENTS.md](AGENTS.md) sind verbindlich.
