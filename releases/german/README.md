# Deutsche Übersetzung / German translation (Lone Echo II)

KI-gestützte Übersetzung der **Untertitel** von Lone Echo II ins Deutsche. Nur Text, kein Audio.
AI-assisted German translation of the **subtitles** only (no audio). Translated with Claude.

## Inhalt / Contents

| Datei | Zweck |
|---|---|
| `bNNNN.tsv` (201 Pakete, `b0001`–`b0201`) | Übersetzung, Format `ID<TAB>deutscher Text`, IDs 1–24037, 120 pro Paket |
| `overrides.tsv` | Ersetzungen nach englischem Text (`englisch<TAB>deutsch`), haben beim Bauen Vorrang |
| `ids.tsv` | ID → Datei und Schlüssel der Zeile in der eigenen Extraktion (enthält keinen Spieltext) |
| `STYLE.md` | Stilregeln und Glossar (Begriffsentscheidungen) |
| `tools/make_todo.py` | erzeugt aus `ids.tsv` und deiner eigenen Extraktion die englischen Quellpakete `todo/` |
| `tools/build_de.py` | setzt die Übersetzung in die extrahierten Spieldateien ein |

**Nicht enthalten** (Urheberrecht): englischer Quelltext, Originaldaten, umgepackte Spieldateien.
Die englischen Texte liest `make_todo.py` aus deiner eigenen Spielinstallation.

## Umlaute

Die Spielschrift hat keine Umlaute. `build_de.py` schreibt beim Bauen ä/ö/ü/ß als ae/oe/ue/ss
(Großschreibung: AE/OE/UE/SS) und ersetzt typografische Anführungszeichen durch ASCII.
In den TSV-Dateien stehen normale Umlaute.

## Einbau (Windows)

Voraussetzung: Python 3, `pip install zstandard`, Spiel einmal gestartet, **Sicherung der Originaldateien**
(`manifests\ff715342fa4b2d8f` und `packages\ff715342fa4b2d8f_0` unter `_data\<id>\rad16\win10`).

1. Englische Ressource extrahieren (Werkzeuge dieses Repos, siehe `doc/`):
   `python src/resource/extract.py <Spiel>\_data\...\manifests\ff715342fa4b2d8f <ausgabe>` → Ordner `ff715342fa4b2d8f`.
2. Quellpakete erzeugen:
   `python releases/german/tools/make_todo.py releases/german/ids.tsv <ausgabe>/ff715342fa4b2d8f <wurzel>/todo`
3. Übersetzung einbauen (`<wurzel>` enthält `translations/` mit diesen TSV-Dateien und `todo/`):
   `python releases/german/tools/build_de.py <wurzel> <ausgabe>` → `<ausgabe>/work/ff715342fa4b2d8f`
4. Neu packen mit `src/resource/repack.py` und die zwei erzeugten Dateien an die Originalstellen im Spiel kopieren.

Hinweis: `build_de.py` kann zusätzlich eine alte deutsche Ressource (`a960d5177e5af6b9`) als Rückfall nutzen,
falls vorhanden; fehlt sie, bleibt unübersetzter Text englisch.

Unter Windows 11 muss **Smart App Control** aus sein, sonst blockiert Windows die Skript-DLLs des Spiels.

## Stand

Alle 24037 Zeilen übersetzt. Noch englisch: kleine Menütexte aus den Skript-DLLs. Rückmeldungen zu
Begriffen willkommen (siehe `STYLE.md`).
