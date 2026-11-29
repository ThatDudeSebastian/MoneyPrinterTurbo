# 01: Strom aus Gym-Geräten

**Quelle:** To-Do „Ideen“: *Elektrizität von Gym-Geräten extrahieren*
**Arbeitstitel (EN):** *Your workout is the most expensive power plant on Earth*
**Format:** Short (≈ 75 s) + Long-Form (≈ 5 min), Serie „Energy = Money“, Folge 1

## Kernaussage

Ein Mensch auf dem Ergometer leistet dauerhaft etwa **100 W**. Eine Stunde Training
erzeugt damit **0,1 kWh Strom, rund 3 Cent wert**. Der Körper verbrennt dafür aber
etwa **390 kcal Nahrung**, die mehr kostet als der Strom. Muskeln sind ein schlechtes
Kraftwerk, und Gym-Strom ist Marketing, keine Energiewende. Die Pointe mit Twist: Der
eigentliche Wert liegt nicht im Strom, sondern darin, dass das Gym keine Bremse kühlen
muss.

## Zahlen mit Rechenweg

| Größe | Wert | Rechnung / Quelle |
|---|---|---|
| Dauerleistung Freizeitsportler | 50–150 W, typisch 100 W | [IEEE Spectrum](https://spectrum.ieee.org/these-exercise-machines-turn-your-sweat-into-electricity) |
| Strom aus 1 h Training | 0,1 kWh | 100 W × 1 h |
| Wert bei 0,30 €/kWh | **3 ct** | 0,1 × 0,30 € |
| Muskelwirkungsgrad | ≈ 20–25 % | Lehrbuchwert, mit 22 % gerechnet |
| Nahrungsenergie dafür | ≈ 390 kcal | 0,1 kWh / 0,22 = 0,45 kWh × 860 kcal/kWh |
| Kosten dieser Nahrung | 16 ct (Haferflocken) bis 47 ct (Brot) | 390 kcal ÷ 370 kcal/100 g × 0,15 €; 390 ÷ 250 × 0,30 € |
| ⇒ „Muskelstrom“ | **≈ 1,60–4,70 €/kWh** | 5- bis 15-mal teurer als Netzstrom |
| Ein Gerät, 5 h/Tag, 365 Tage | 182,5 kWh/Jahr ≈ 55 € | 100 W × 5 h × 365 (IEEE-Modell) |
| nach 70 % Einspeise-Wirkungsgrad | ≈ 38 €/Jahr | 182,5 × 0,7 × 0,30 € |
| Nachrüstung pro Gerät | bis ≈ 1.000 $ | IEEE Spectrum, Herstellerangabe |
| ⇒ Amortisation | **≈ 26 Jahre** | 1.000 / 38, ohne Wartung |
| Ganzer Gym-Raum (Studie) | ≈ 20 % der Energiekosten des Raums | [ASME-Fallstudie, via Suche](https://scholarworks.sjsu.edu/faculty_rsca/4421) |

## Beats (Short)

1. **Hook:** „One hour on this bike makes three cents of electricity.“ €-Zähler bleibt bei 0,03 stehen.
2. 100 W = eine helle LED-Lampenleiste. Balken: Mensch, Wasserkocher (2.000 W), Windrad.
3. „But your body burned 390 kcal to make it.“ Wirkungsgrad-Trichter 100 % → 22 %.
4. Rechnung: 390 kcal Haferflocken = 16 ct → Muskelstrom ≈ 1,60 €/kWh vs. Netz 0,30 €.
5. Gym-Sicht: 1.000 $ Umbau, 38 €/Jahr → 26 Jahre.
6. **Twist:** Ohne Generator wird dieselbe Energie in der Wirbelstrombremse zu Wärme,
   die die Klimaanlage wieder abführen muss (Bezug zum Ventilator-Video, Kanal-Klammer).
7. Schlusszahl: „Energy = money: 1 kWh of you costs 1.60 €.“

## Visuals (Manim)

- Wiederverwendbar für die Serie: `kwh_bar()`, `euro_counter()` (ValueTracker), Wirkungsgrad-Trichter.
- Ergometer schematisch: Kurbel, Generator, Kabel zur Lampe. Rotationen nach dem
  Muster von `fan_unit`/`bearing` mit Achsen-Selfcheck.
- Ein Stockfoto (Spinning-Kurs) als Beleg, nicht mehr.

## Vor dem Skript prüfen

- [ ] Strompreis: aktuellen deutschen Haushalts-Durchschnitt nehmen (BDEW) und **im
      Video nennen** („at 30 ct/kWh“). Sonst kommentiert jemand mit seinem eigenen Tarif.
- [ ] Muskelwirkungsgrad 20–25 % mit einer physiologischen Quelle belegen.
- [ ] Die 20 % aus der ASME-Studie im Original lesen. Die Suche zitiert sie nur indirekt.
- [ ] Twist (Abwärme der Bremse): stimmt nur für Geräte mit Wirbelstrom- oder
      Generatorbremse, nicht für Luftwiderstandsräder. Im Skript so einschränken.

## Risiko

Gering. Kein fremdes IP, alle Zahlen sind nachrechenbar. Gefahr ist nur, die
3 ct als „Gym-Strom ist sinnlos“ zu verkaufen. Fairer ist: sinnlos als
Energiequelle, okay als Motivations-Feature.
