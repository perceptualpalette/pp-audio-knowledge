# LIESMICH (Überblick für den Eigentümer)

Dieses Repo ist die einzige Quelle für Audio-Wissen der Perceptual-Palette-Arbeit. Der Inhalt ist auf Englisch
(Entscheidung vom 22.12.2026); diese Datei erklärt nur, wie du ihn prüfst.

**Das Repo ist öffentlich** (Entscheidung vom 22.12.2026). Es enthält deshalb nur allgemeines Wissen. Alles, was deinen
privaten Code oder deine Produkte beschreibt, liegt in den privaten Projekt-Notizen und nicht hier.

**Lizenz:** keine (Entscheidung vom 22.12.2026). Alle Rechte vorbehalten; andere dürfen lesen und verlinken, aber nicht weiterverwenden.

## Wo fange ich an?

- `INDEX.md`: Wegweiser „Aufgabe → Einträge". Das lesen Code-Sessions zuerst.
- `knowledge/`: das Wissen, ein Eintrag pro Zeile mit fester Nummer (z. B. `HM-081`).
  - 01 Hörmodelle und Skalen · 02 räumliches Hören · 03 Physik der Geräte · 04 Hörbarkeit von DSP-Fehlern ·
    05 Körperschall, Ultraschall, Gewebe · 06 Gehörschutz, Abhörpegel, Lautheit in der Praxis ·
    07 Hirnforschung, Hirnrhythmen und verbreitete Behauptungen dazu · 08 Instrumente · 09 Geräte und REAPER · 10 Design-Regeln und Einordnung der Prozesse (nur Empfehlungen) ·
    11 Anleitung vom Werksschaltplan zum Amp in DSP (Klang, Spielgefühl, Latenz),
       dazu ein Baukasten aus Vorstufenröhren, Klangregelungen, Phasendrehern und Endstufen mit Rezepten für gängige Amps.
    12 Sehen und Hören, Oberflächen von Audio-Software (am 24.12.2026 aus Datei 07 herausgelöst, Nummern unverändert).
    13 Esoterische Lehren und Rand-Behauptungen (Stufe F): Töne, Tempi und Farben „von“ Planeten, Atomen und Molekülen. Nur was die Lehre sagt
       und unsere eigene Rechnung dazu, nie eine Tatsache über Hören, Körper oder Gehirn.
    14 Welche Hirnrhythmen und Hirnregionen auf Licht, Strom, Magnetfeld, Ultraschall, Vibration, Atmung, Meditation, Hypnose, Geruch, Geschmack
       und Berührung ansprechen, und was EEG und Bildgebung unter Alltagsstoffen, körpereigenen Botenstoffen und psychoaktiven Stoffen zeigen.
       Nur Messungen aus Studien: keine Dosen, keine Anleitungen, keine sichere Einstellung.
- `GAPS.md`: was noch fehlt oder ungeprüft ist; Abschnitt 9 zeigt, wo deine beiden Pakete und der Bestand sich widersprochen haben und wie entschieden wurde.
- `STANDARDS.md`: Normen mit Ausgabe; getrennt nach „geprüft" und „nur erinnert".
- `tools/ledger/`: Tabelle, welcher Wert aus deinen Paketen in welchem Eintrag gelandet ist.
- `tools/inventory/`: für Websites, die ganz gelesen wurden (planetware.de, sengpielaudio.com): welche Adresse gelesen wurde und welche Einträge darauf beruhen.

## Wie lese ich die Belegstufen?

| Stufe | Bedeutung | Darf in SPEC und Tests? |
|---|---|---|
| A | Primärquelle im Volltext gelesen (Norm, Originalarbeit, Gesetzestext, Seite des Anbieters) | ja |
| B | verlässliche Sekundärquelle, nur Kurzfassung/Suchauszug der Primärquelle, oder aus deinen Paketen übernommen und dort gelesen | ja |
| P | Projekt-Tatsache: aus unserem eigenen Code oder unserer eigenen Messung | steht schon im Code |
| E | technische Empfehlung, kein Beleg | nein, ist Meinung |
| L | Altbestand vom 30.10.2026, Quelle damals nicht notiert | erst nach Prüfung |
| C | Lehrbuchwissen aus dem Modell, nicht gegen eine Quelle geprüft | erst nach Prüfung |
| X | strittig oder nur Herstellerangabe | nur mit deiner ausdrücklichen Entscheidung |
| F | Esoterik oder Rand-Wissenschaft: Aussage einer Lehre oder ungeprüfte Behauptung, festgehalten als das, was ihre Vertreter sagen | nie als Tatsache; Werte und Namen daraus nur mit deiner ausdrücklichen Entscheidung und ohne Aussage über eine Wirkung |

Die meisten Einträge sind inzwischen A oder B; wie viele je Stufe, steht oben im `CHANGELOG.md`. Eine Stufe sagt, wie eine Quelle gelesen wurde, nicht wie stark der Beleg ist: ein A über einer einzelnen kleinen Studie bleibt eine einzelne kleine Studie.
Die Zeile „DSP:" in einem Eintrag ist eine technische Empfehlung, kein Beleg.
Grenzwerte (Lärm, Ultraschall) in den Dateien 05 und 06 sind nur zur Orientierung: vor jeder Verwendung im Produkt aus dem aktuellen Gesetzes- oder Normtext nehmen.

## Was wird geprüft?

- `python3 tools/verify.py`: rechnet Formeln und abgeleitete Zahlen nach (ERB, Bark, A-/K-Bewertung, Luftabsorption, ITD, Lärmdosis …).
- `python3 tools/lint.py`: prüft Nummern, Querverweise, Quellenschlüssel, die Spalte „Used for" der Quellenliste, ob jeder Eintrag über den Index erreichbar ist, und einige bekannte Muster privater Bezeichner (Produktnamen nur mit einer Sperrliste, die außerhalb des Repos liegt).
- `python3 tools/check_ledger.py`: jeder der 122 Werte aus deinen beiden Paketen hat einen Eintrag oder einen notierten Grund.
- `python3 tools/check_text_tables.py`: vergleicht die Zahlen im Text der Einträge mit den Tabellenzeilen, die sie zitieren. Der Stand ist in `tools/text_table_baseline.csv` festgehalten; das Skript meldet jede Abweichung davon. Die Spalte `review` sagt zu jeder dort gelisteten Zahl, warum sie in Ordnung ist (gerundet, andere Einheit, hergeleitet, andere Quelle des Eintrags …) oder dass sie offen ist.
- `python3 tools/generate_tables.py`: muss die erzeugten Tabellen in `data/` unverändert lassen.
- `tools/formula_checks.csv`: sagt für jede Formel in `tools/ppk.py`, womit sie verglichen wurde (gedruckter Fremdwert, zweite Methode, nur eigene Rechnung, gar nicht).
- Was sich je Lauf geändert hat: `CHANGELOG.md`.
