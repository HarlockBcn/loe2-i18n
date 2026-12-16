# Deutsche Übersetzung / German translation (Lone Echo II)

KI-gestützte Übersetzung der Untertitel ins Deutsche. Nur Text, kein Audio.

- Umfang: 201 Pakete (`b0001`–`b0201`), IDs 1–24037, Format `ID<TAB>Deutsch`.
- `overrides.tsv`: Ersetzungen nach englischem Text, haben beim Bauen Vorrang.
- `STYLE.md`: Stil- und Begriffsentscheidungen (Glossar).
- Der Build wandelt ä/ö/ü/ß in ae/oe/ue/ss um, weil die Spielschrift keine Umlaute enthält. Die TSV-Dateien enthalten normale Umlaute.
- Nicht enthalten: englischer Quelltext, Originaldaten, umgepackte Spieldateien.

Einbau wie bei der spanischen Version über `extract.py` / `repack.py`.
