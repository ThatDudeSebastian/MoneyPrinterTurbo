# 03: Was kostet Nachdenken?

**Quelle:** To-Do „Ideen“: *Was kostet Nachdenken bei einem Menschen? (Dauer und
Energieverbrauch)*
**Arbeitstitel (EN):** *Thinking hard barely burns calories. So why are you exhausted?*
**Format:** Short + Long-Form, Serie „Energy = Money“, Folge 2

## Kernaussage

Das Gehirn läuft dauerhaft mit **etwa 15–20 W**, wie eine schwache Glühbirne. Das ist
rund ein Fünftel des Grundumsatzes, rund um die Uhr, auch im Schlaf. Angestrengtes
Denken erhöht das **nur um wenige Prozent**, lokal in den aktiven Regionen. Die Pointe:
Mentale Erschöpfung ist kein leerer Tank. Die Erklärung liegt woanders, und genau dort
wird es spannend.

## Zahlen mit Rechenweg

| Größe | Wert | Rechnung / Quelle |
|---|---|---|
| Grundumsatz (Beispiel) | 1.700 kcal/Tag ≈ **82 W** | 1.700 × 4.184 J / 86.400 s |
| Anteil Gehirn | ≈ 20 % | Lehrbuchwert |
| ⇒ Gehirnleistung | **≈ 16–20 W** | 0,2 × 82 W. LiveScience rechnet mit 12 W ([LiveScience](https://www.livescience.com/21788-thinking-hard-calories.html)), üblich zitiert sind ~20 W |
| pro Tag | 0,48 kWh ≈ 413 kcal | 20 W × 24 h |
| als Strom | ≈ 14 ct/Tag | 0,48 kWh × 0,30 € |
| Mehrverbrauch beim Denken (lokal, ~5 %) | ≈ 1 W → **≈ 7 kcal in 8 h** | 0,05 × 20 W × 8 h |
| Mehrverbrauch laut Interviews | 100–200 kcal in 8 h | [CORDIS](https://cordis.europa.eu/article/id/442230-can-you-burn-calories-by-thinking-hard), [TIME](https://time.com/5400025/) |

## Der Widerspruch, den das Video auflösen sollte

100 kcal in 8 h entsprechen **14,5 W** (100 × 4.184 J / 28.800 s). Das hieße fast
**75 % mehr Gehirnleistung**. Das passt nicht zu den ~5 % lokalem Mehrverbrauch aus der
Bildgebung ([Scientific American](https://www.scientificamerican.com/article/thinking-hard-calories/):
„probably do not demand significantly more energy“). Die plausible Auflösung, **noch zu
belegen**: Die zusätzlichen Kalorien in den Interviews stammen größtenteils vom Körper
(Stresshormone, Puls, Muskeltonus), nicht von den Neuronen. Das ist ein echter
Erkenntnisgewinn für Zuschauer und genau die Art Rechnung, die `review.py` erzwingen soll.

## Beats (Short)

1. **Hook:** „Your brain runs on 20 watts. Thinking hard adds about one.“
2. 82 W Körper → 20 W Gehirn (Kreisdiagramm, Glühbirne daneben).
3. Denken vs. Netflix: Balken 20 W vs. 21 W.
4. „So why does an exam leave you wrecked?“ Hier noch keine Antwort, sondern die Brücke ins lange Video.
5. Schlusszahl: „Energy = money: a day of thinking costs 14 cents of electricity.“

## Long-Form zusätzlich

- Warum das Gehirn so teuer ist: Ionenpumpen (Na⁺/K⁺-ATPase) halten Gradienten, auch im Ruhezustand.
- Der 14,5-W-Widerspruch (s. o.) als Herzstück.
- Was Ermüdung stattdessen sein könnte: aktueller Forschungsstand, **nur mit Studie, nicht aus dem Gedächtnis**.
- Vergleich mit Rechenhardware: **Zahlen zu GPU- oder LLM-Energie nur mit aktueller Primärquelle**, die ändern sich jährlich.

## Vor dem Skript prüfen

- [ ] 20-%-Anteil und 20 W mit einer physiologischen Primärquelle belegen
      (Lehrbuch oder Review). Die Suche fand dafür keine einzelne Studie.
- [ ] Die ~5 % lokaler Mehrverbrauch mit einer Bildgebungsstudie belegen.
- [ ] Ermüdungs-Erklärung: belastbare aktuelle Studie suchen. Ohne Beleg im Video als
      „offene Frage“ formulieren, nicht als Antwort.

## Risiko

Gering bis mittel. Gesundheitsnähe: YouTube ist bei Gesundheitsthemen strenger. Also
keine Abnehm-Tipps („Denk dich schlank“), rein physikalisch bleiben.
