# Video-Ideen: Backlog

Gesammelt aus den Microsoft-To-Do-Listen des Kanalbetreibers. **Hauptquelle ist die
Liste „YT Shorts“** (21 Einträge, alle unten zugeordnet). Ergänzt um die videotauglichen
Einträge aus „Ideen“, „Projekt“, „Things to learn“ und „Relevante Interessen für die
Zukunft“. Dazu kommen die Trendrecherche in [TRENDS.md](TRENDS.md) und ausgearbeitete
Briefs in [`briefs/`](briefs/).

> Aus den Nebenlisten habe ich nur übernommen, was sich als Video eignet. Reine App- und
> Tool-Ideen stehen hier nicht, das Repo ist ein öffentlicher Fork.

## Liste „YT Shorts“: alle 21 Einträge

Die Liste hat einen klaren roten Faden, der zum Ventilator-Video passt:
**„Wie funktioniert X wirklich?“ bei Alltagsmaschinen**, oft mit Strömungsmaschine
oder Wärme im Kern (Ventilator, Föhn, Zahnarztturbine, PC-Lüfter, Kaffeemaschine).
Dazu kommt ein zweiter Strang aus **Technischer Mechanik und FEM** für Studierende.
Beides verträgt sich mit „Ein Ingenieur rechnet Alltagsdinge nach“ (s. u.).

| Eintrag (wörtlich gekürzt) | Status / Brief | Einschätzung |
|---|---|---|
| Wie funktioniert ein Ventilator, eigentlich erhitzt er die Luft! Konvektion | ✅ **erledigt**: Short + Long in `data/processed/` | Das erste Video der Liste ist schon gebaut |
| Konvektion etc. | Folge-Material zum Ventilator, Bezug in [09](briefs/09_pc-luefter.md) und [11](briefs/11_foen.md) | Kein eigenes Video, sondern der Faden durch 09/11 |
| Wie funktioniert ein Fön, auch thermodynamisch | **A**: [11](briefs/11_foen.md) | Ideale Fortsetzung des Ventilators, gleiche Grafiken |
| Wie läuft die Turbomaschine im Zahnarztbohrer | **A**: [10](briefs/10_zahnarztturbine.md) | Stärkster Hook der Liste („400.000 U/min“) |
| … warum dort eine Radialturbine: Fliehkraft, Umfangsgeschw., Bauraum | in [10](briefs/10_zahnarztturbine.md) | Richtige Begründung, siehe Brief. Bauart noch prüfen |
| Wie funktioniert die Lüfterkonfiguration im Gaming-PC | **A**: [09](briefs/09_pc-luefter.md) | Größte Zielgruppe der Liste |
| Wie funktioniert eine Kaffeemaschine innerlich | **A**: [08](briefs/08_kaffeemaschine.md) | „Keine Pumpe“ ist ein starker Überraschungs-Hook, wenig Aufwand |
| Schubmittelpunkt vs. Massenmittelpunkt, Punktmasse, Schwerpunkt, Mittelpunkt | **A**: [12a](briefs/12_tm-reihe.md) | TM-Reihe, Folge 1 |
| Statisches Moment, Flächenträgheitsmoment, Massenträgheitsmoment | [12b](briefs/12_tm-reihe.md) | TM-Reihe |
| Steiner-Anteil (steht **zweimal** in der Liste) | [12c](briefs/12_tm-reihe.md) | Doppelt, zusammengeführt. Den zweiten Eintrag kann man löschen |
| Schubflussverlauf versch. Profile | [12d](briefs/12_tm-reihe.md) | TM-Reihe, schließt den Kreis zum Schubmittelpunkt |
| Mohrscher Spannungskreis und Ableitung der Versagenshypothesen | [12e](briefs/12_tm-reihe.md) | Animation, die es so im Lehrbuch nicht gibt |
| Cousinenformel | ❓ **unklar**, siehe [12](briefs/12_tm-reihe.md) | Vermutlich Diktierfehler (Kesselformel? Kosinussatz? Bredt?) |
| Video on numerical singularities in FEM | **A**: [13](briefs/13_fem-singularitaeten-bruchmechanik.md) | Stark für Ingenieurs-Publikum, Zahlen selbst rechnen |
| Rissimulationen, Rissfortschritt, Bruchmechanik | in [13](briefs/13_fem-singularitaeten-bruchmechanik.md) | Natürliche Fortsetzung der Singularität |
| ICE-Unglück aus ingenieurstechnischer Sicht, Konstruktionsfehler, mit Quellen | **A (Long-Form)**: [14](briefs/14_ice-unglueck.md) | Annahme: Eschede 1998. Hohe Sorgfaltspflicht, Monetarisierung evtl. eingeschränkt |
| Was macht Leica-Kameras so besonders? | **B → A mit Explosionsansicht** | Öffentliches CAD der Gehäuse gibt es nicht. Der starke Weg sind die **Objektive**: Linsenpatente veröffentlichen die komplette optische Rechnung (Radien, Dicken, Glassorten). Ein explodiertes Objektiv daraus ist exakt, eigen und nachprüfbar. Werkzeug: `explode/README.md` |
| Gemini TTS | **Pipeline-Aufgabe**, kein Video, s. u. | |
| Video cutter breaking down videos or episodes | **Tool-Idee**, kein Video | Gehört in die Projekt-, nicht in die Videoliste |
| Mortal Kombat Music Edit awesome 2D | **C** | Fremdes Spiel-IP plus Musik bedeutet Content ID, keine Monetarisierung, passt nicht zum Kanal |

### Pipeline-Aufgabe: Gemini TTS

MoneyPrinterTurbo kann Gemini TTS schon (`app/services/voice.py`, Stimmen `gemini:…`),
aber das Modell ist auf `gemini-2.5-flash-preview-tts` **fest verdrahtet**. Laut
`docs/PLAYBOOK.md` §8 liefern `gemini-2.5-*`-Modelle für neue Nutzer **404**. Vermutlich
ist der Pfad also kaputt (nicht getestet, kein API-Key in dieser Session). Vorschlag:

1. Aktuellen TTS-Modellnamen in der Gemini-Doku nachsehen und einmal manuell testen.
2. Nicht MoneyPrinterTurbo patchen (Upstream-Merges), sondern `fanvideo/narrate.py` ein
   Backend `--tts gemini` geben. Das Design „eine Synthese pro Zeile, Dauer messen“
   funktioniert mit jeder TTS, also auch mit eigener Stimme (TRENDS.md §4).
3. Vergleich mit Edge TTS an **einem** Skript: Klang, Kosten, Determinismus der Längen.

## Die Positionierung, die schon in den Notizen steckt

In „Ideen“ steht: *„Become so big … that I can optimize and innovate everything, from
machines to office chairs to fans.“* Daneben stehen „Energie = Geld“, „Was kostet eine
E-Mail“ und „Was kostet Nachdenken“. Zusammen mit dem Ventilator-Video ergibt das **ein
Kanalformat**, keine Einzelideen:

> **„Ein Ingenieur rechnet Alltagsdinge nach.“** Jedes Video stellt eine Alltagsfrage,
> beantwortet sie mit einer Rechnung, die man auf dem Bildschirm nachprüfen kann, und
> endet mit einer Zahl in kWh oder €.

Das passt zur Recherche (siehe TRENDS.md): Ein Format pro Kanal, eine Frage pro Video,
eine Animation, die die Behauptung *belegt*. Genau das unterscheidet die Videos von
der KI-Massenware, gegen die YouTube die Monetarisierung verschärft hat.

## Bewertung

Spalten: **Fit** heißt, die Manim-Pipeline trägt das Video, also Rechnung plus Diagramm,
wenig Stock-Material. **Hook** heißt, ein Laie klickt auf den Titel. **Aufwand** ist eine
grobe Schätzung relativ zum Ventilator-Short.

### Empfohlene Reihenfolge über alle Listen

1. **[08 Kaffeemaschine](briefs/08_kaffeemaschine.md)**: wenig Aufwand, starker Hook, sofort machbar
2. **[11 Föhn](briefs/11_foen.md)**: nutzt die Ventilator-Grafiken, Messung zu Hause
3. **[10 Zahnarztturbine](briefs/10_zahnarztturbine.md)**: dein Fachgebiet, bester Hook
4. **[09 PC-Lüfter](briefs/09_pc-luefter.md)**: größte Zielgruppe
5. **[12 TM-Reihe](briefs/12_tm-reihe.md)**: fünf Shorts am Stück, wenn die Pipeline läuft
6. **[13 FEM/Bruchmechanik](briefs/13_fem-singularitaeten-bruchmechanik.md)** → **[14 ICE](briefs/14_ice-unglueck.md)**: als zusammenhängender Long-Form-Bogen
7. Danach die „Energy = Money“-Folgen aus den Nebenlisten (unten)

### A aus den Nebenlisten, Brief liegt vor

| # | Idee (Quelle) | Arbeitstitel | Fit | Hook | Aufwand | Brief |
|---|---|---|---|---|---|---|
| 1 | Elektrizität von Gym-Geräten extrahieren (Ideen) | *Your workout is the most expensive power plant on Earth* | ●●● | ●●● | ● | [01](briefs/01_gym-strom.md) |
| 2 | Was kostet es, eine E-Mail zu versenden, vs. Brief (Ideen) | *An email vs. a letter: the real energy bill* | ●●○ | ●●● | ● | [02](briefs/02_email-vs-brief.md) |
| 3 | Was kostet Nachdenken? (Ideen) | *Thinking hard barely burns calories. So why are you exhausted?* | ●●● | ●●● | ● | [03](briefs/03_denken-energie.md) |
| 4 | Wälzlager = Planetengetriebe? (Ideen) | *Every ball bearing is secretly a planetary gearbox* | ●●● | ●●○ | ●● | [04](briefs/04_waelzlager-planetengetriebe.md) |
| 5 | ANC für den Raum (Ideen) | *Why noise cancelling can't silence a room* | ●●● | ●●● | ●● | [05](briefs/05_anc-raum.md) |
| 6 | Warum NACA, geht auch anders? (Projekt) | *Why do we still use 1930s wing shapes?* | ●●● | ●●○ | ●● | [06](briefs/06_naca.md) |
| 7 | Topologieoptimierung coden / „Topologieoptimierung fürs Programmieren“ (Ideen, Relevante Interessen) | *Let physics design the part: topology optimisation in 88 lines* | ●●● | ●●○ | ●●● | [07](briefs/07_topologieoptimierung.md) |

**Innerhalb der Nebenlisten:** 1 → 3 → 2 als Serie „Energy = Money“. Die drei teilen
Grafiken (kWh-Balken, €-Zähler), also lohnt sich die Arbeit in `kit.py` dreimal.
Danach 5, weil die Frage viral geht und die Physik hart ist. 4 und 6 sind
Nischen-Deepdives für den Long-Form-Kanal.

### B: gute Ideen, noch nicht ausgearbeitet

| Idee (Quelle) | Winkel | Warum nur B |
|---|---|---|
| Energie = Geld (Ideen) | Serienklammer: jede Folge endet mit „… = x € = y kWh“ | Ist das Format selbst, keine Folge |
| Alles, was Energie speichern kann / Batterien / Wasserstoff (Relevante Interessen) | *Ranking every way to store 1 kWh*: Pumpspeicher, Li-Ion, H₂, Schwungrad, Sandbatterie, Wh/kg vs. €/kWh vs. Wirkungsgrad | Starkes Long-Form-Thema, aber dicht besetzt (große Kanäle haben es). Nur mit eigener Rechnung machen |
| Pfand auf Zigarettenstummel (Ideen) | *What if cigarette butts had a deposit?* Mengen, Pfandlogik, Vorbild Flaschenpfand | Eher Ökonomie als Physik, braucht belastbare Quellen zu Mengen und Kosten |
| Parametrische Studie für die beste Rippenform (Ideen) | *What's the best shape for a heatsink fin?* Rippenwirkungsgrad, Rechteck vs. Dreieck vs. Pin | Sehr gut für Manim, Hook aber schwächer. Als Teil 2 von Brief 07 denkbar |
| How does 3D scanning work / Wo ist 3D-Druck mit Scanning sinnvoll (Things to learn, Ideen) | Streifenlicht, Photogrammetrie, LiDAR im Vergleich, ein echtes Teil gescannt und gedruckt | Braucht eigenes Filmmaterial (Scanner, Drucker), lohnt sich nur mit echtem Teil |
| Customs Mugs: Eisen-Kohlenstoff-Diagramm (Ideen) | *Why steel is mostly about 2 % of carbon*, Diagramm animiert | Gut animierbar. Als Merch eher ein Nebenprodukt, wenn der Kanal läuft |
| Tischtennisball-Sauger (Ideen) | Build-Video: Konstruktion, Unterdruck, Prototyp | Maker-Content, braucht Kameraaufnahmen. Hoher Wiedererkennungswert |
| Edelstahlverkleidung für P1S (Ideen) | Build-Video für die 3D-Druck-Nische | Wie oben. Kleine, aber treue Zielgruppe |
| Phase-Field-FEA + Kriechen, implizite Körper (Ideen) | Rissausbreitung animiert | Für ein Laienpublikum zu speziell. Eher Portfolio als Reichweite |

### C: nicht empfohlen bzw. mit Vorsicht

| Idee (Quelle) | Problem |
|---|---|
| Higgsfield Batman Beyond, Higgsfield Black Lantern, Blackest Night Live Action (Ideen, Creative future proofing) | **Fremdes Markenrecht (DC/Warner).** Fan-Filme sind auf YouTube geduldet, aber nicht deine: Monetarisierung ist praktisch ausgeschlossen, ein Takedown bleibt jederzeit möglich, und reine KI-Clips mit fremden Figuren fallen genau in die Kategorie, die YouTube 2025/26 demonetarisiert. Als Fingerübung für Higgsfield/Seedance okay, als Kanalbaustein nicht |
| Blender WH40k (Ideen) | Games Workshop setzt sein IP auffallend aggressiv durch. Gleiches Problem |
| „AI is always pessimistic“ (Ideen) | Meinungsstück ohne Rechnung, passt nicht zum Format. Kann ein Community-Post werden |
| Invest in Oysters (Ideen) | Finanz-Thema. YouTube prüft Finanzinhalte strenger, und es gibt keinen Ingenieurswinkel |

## Ablauf pro Idee

1. Brief lesen und die Zahlen unter **„Vor dem Skript prüfen“** mit Primärquellen belegen.
2. Skript mit einer Zeile pro Cue schreiben → `review.py` laufen lassen, **bevor** animiert wird.
3. `narrate.py` → Narration und SRT; **danach die MP3 sofort per LFS committen**.
4. Szene mit `CueScene` (Cue-Indizes, nicht Sekunden) → `make check` → Render → Mux.
5. Siehe `docs/PLAYBOOK.md` Abschnitt 9 (Checkliste) und 10 (Publishing).
