# 11: Wie ein Föhn funktioniert, auch thermodynamisch

**Quelle:** To-Do „YT Shorts“: *Wie funktioniert ein Fön, auch thermodynamisch*
**Arbeitstitel (EN):** *Your hair dryer is 85 % waste. Mostly.*
**Format:** Short. Direkte Fortsetzung des Ventilator-Videos (gleiche Grafiksprache, gleiche Pointe: Strom wird Wärme)

## Kernaussage

Ein Föhn ist ein Ventilator plus Heizdraht. Von 2.000 W gehen nur einige zehn Watt in
den Motor, der Rest heizt den Draht. Am Ende wird aber **alles** zu Wärme, genau wie
beim Ventilator. Was wirklich trocknet, ist die **Verdunstung**. Die braucht nur
einen Bruchteil der eingesetzten Energie, der Rest heizt das Badezimmer.

## Zahlen mit Rechenweg

| Größe | Wert | Rechnung |
|---|---|---|
| Leistung | 2.000 W | typisches Gerät, Typenschild |
| Erwärmung der Luft | ΔT = 60 K (annehmen, messen!) | |
| ⇒ Luftmassenstrom | ≈ 0,033 kg/s ≈ **100 m³/h** | ṁ = P / (c_p · ΔT) = 2.000 / (1.005 × 60) |
| Wasser im nassen Haar | ≈ 40 g (annehmen, **wiegen!**) | |
| Verdampfungsenergie | ≈ 90 kJ | 2.257 kJ/kg × 0,04 kg |
| Föhn 5 min | 600 kJ | 2.000 W × 300 s |
| ⇒ „Wirkungsgrad“ | **≈ 15 %** | 90 / 600 |
| Kosten pro Föhnen | ≈ 5 ct | 0,167 kWh × 0,30 € |

Die 85 % „Verlust“ im Titel hängen an den zwei Annahmen (ΔT, Wassermenge). **Beide
selbst messen**: Thermometer am Auslass, Handtuch vor und nach dem Föhnen wiegen. Das
ist Originalinhalt und macht den Hook unangreifbar.

## Beats

1. **Hook:** „85 % of this energy never touches your hair.“
2. Aufbau: Lüfter (Radial- oder Axialrad, je nach Gerät), Heizwendel, Bimetall-Thermostat, Thermosicherung.
3. Energiefluss als Sankey: 2.000 W → Luft → Haar (Verdunstung) / Raum.
4. Warum die Luft warm sein muss: Warme Luft nimmt mehr Wasserdampf auf (Sättigungskurve).
5. Twist: Kalte Stufe trocknet auch, nur langsamer. Strömung allein reicht, Wärme beschleunigt.

## Explosionsansicht

Zwei Modelle: `hair_dryer` (klassisch, Motor hinter dem Lüfterrad im Lauf) und
`handle_motor_dryer` (Motor und Filter im Griff, ringförmiger Kopf mit Ringspalt,
zwei Heizstufen, Thermistor, Thermosicherungen). Das zweite ist ein **Prinzipmodell**
der öffentlich beschriebenen Bauweise, keine Kopie eines Produkts. Das Design solcher
Geräte ist geschützt, und ihre Innenmaße sind nicht öffentlich. Präzise wird es erst
mit einem selbst zerlegten Gerät.

Gehäuse auf `ghost`, Innenteile per `move` auseinander. Werkzeug: `explode/` (NX →
STEP → Blender). Die Innenteile eines echten Geräts als Referenz zerlegen und
fotografieren, dann nachmodellieren. Keine heruntergeladenen Modelle mit unklarer Lizenz.

## Vor dem Skript prüfen

- [ ] ΔT und Wassermenge messen (s. o.).
- [ ] Motorleistung eines realen Geräts (Datenblatt oder Messung mit Steckdosen-Messgerät auf Kaltstufe).
- [ ] Laufradbauart des konkreten Geräts. High-End-Geräte mit kleinen schnelldrehenden
      Motoren nicht verallgemeinern.
