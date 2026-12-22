# Jarvis

Jarvis ist ein modularer, möglichst lokal betriebener KI-Assistent. Ziel ist eine erweiterbare Anwendung mit einer zentralen Steuerung, austauschbaren Modellanbietern, spezialisierten Agenten, Werkzeugen, Gedächtnis und einer Benutzeroberfläche.

## Projektstatus

Das Repository befindet sich im Architektur- und Grundaufbau. Es gibt noch keinen festgelegten Technologie-Stack und keine produktive Implementierung. Entscheidungen dazu werden dokumentiert, bevor größere Implementierungen beginnen.

## Leitprinzipien

- **Local-first:** lokale Modelle und lokale Datenverarbeitung bevorzugen, sofern sinnvoll.
- **Modular:** Kernlogik, Agenten, Modelle, Gedächtnis, Werkzeuge und Oberfläche sauber trennen.
- **Austauschbar:** Modellanbieter und Komponenten über klar definierte Schnittstellen integrieren.
- **Sicher:** Geheimnisse nicht ins Repository schreiben; Werkzeuge mit minimal nötigen Berechtigungen ausführen.
- **Testbar:** neue Funktionen mit passenden Tests und nachvollziehbarer Dokumentation liefern.
- **Wartbar:** kleine Änderungen, klare Verantwortlichkeiten und regelmäßige technische Bereinigung.

## Geplante Architektur

Die verbindliche Architektur und offene Entscheidungen stehen in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Der Entwicklungsablauf steht in [docs/WORKFLOW.md](docs/WORKFLOW.md).

## Zusammenarbeit mit OpenCode

OpenCode übernimmt die Implementierung anhand klar abgegrenzter Aufgaben. Vor jeder Änderung soll es den vorhandenen Code prüfen; nach jeder Änderung soll es formatieren, linten, testen und ungenutzten oder veralteten Code bereinigen, ohne funktionierende Bereiche unnötig umzubauen. Die Regeln in [AGENTS.md](AGENTS.md) sind verbindlich.

## Status

Noch nicht implementiert. Architektur- und Technologieentscheidungen werden schrittweise getroffen und festgehalten.
