# Video-Ideen: Backlog

Gesammelt aus den Microsoft-To-Do-Listen des Kanalbetreibers (hauptsächlich „Ideen“, ergänzt um
„Projekt“, „Things to learn“ und „Relevante Interessen für die Zukunft“). Dazu kommen
die Trendrecherche in [TRENDS.md](TRENDS.md) und ausgearbeitete Briefs in [`briefs/`](briefs/).

> **Was fehlt:** Die To-Do-Schnittstelle liefert nur die ersten 100 Listen (alphabetisch
> bis „Things to watch“). Eine eigene Liste für YouTube- oder Video-Ideen, die
> alphabetisch danach kommt (z. B. „Videos“, „YouTube …“), war **nicht erreichbar**.
> Falls es sie gibt, kann man sie hier ergänzen. Dafür die Liste umbenennen,
> z. B. in „0 YouTube“, damit sie vorne steht.
>
> Aus „Ideen“ habe ich nur übernommen, was sich als Video eignet. Reine App- und
> Tool-Ideen stehen hier nicht, das Repo ist ein öffentlicher Fork.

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

### A: als Nächstes, Brief liegt vor

| # | Idee (Quelle) | Arbeitstitel | Fit | Hook | Aufwand | Brief |
|---|---|---|---|---|---|---|
| 1 | Elektrizität von Gym-Geräten extrahieren (Ideen) | *Your workout is the most expensive power plant on Earth* | ●●● | ●●● | ● | [01](briefs/01_gym-strom.md) |
| 2 | Was kostet es, eine E-Mail zu versenden, vs. Brief (Ideen) | *An email vs. a letter: the real energy bill* | ●●○ | ●●● | ● | [02](briefs/02_email-vs-brief.md) |
| 3 | Was kostet Nachdenken? (Ideen) | *Thinking hard barely burns calories. So why are you exhausted?* | ●●● | ●●● | ● | [03](briefs/03_denken-energie.md) |
| 4 | Wälzlager = Planetengetriebe? (Ideen) | *Every ball bearing is secretly a planetary gearbox* | ●●● | ●●○ | ●● | [04](briefs/04_waelzlager-planetengetriebe.md) |
| 5 | ANC für den Raum (Ideen) | *Why noise cancelling can't silence a room* | ●●● | ●●● | ●● | [05](briefs/05_anc-raum.md) |
| 6 | Warum NACA, geht auch anders? (Projekt) | *Why do we still use 1930s wing shapes?* | ●●● | ●●○ | ●● | [06](briefs/06_naca.md) |
| 7 | Topologieoptimierung coden / „Topologieoptimierung fürs Programmieren“ (Ideen, Relevante Interessen) | *Let physics design the part: topology optimisation in 88 lines* | ●●● | ●●○ | ●●● | [07](briefs/07_topologieoptimierung.md) |

**Reihenfolge-Empfehlung:** 1 → 3 → 2 als Serie „Energy = Money“. Die drei teilen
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
