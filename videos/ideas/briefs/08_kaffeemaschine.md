# 08: Wie eine Filterkaffeemaschine innen funktioniert

**Quelle:** To-Do „YT Shorts“: *Wie funktioniert eine Kaffeemaschine innerlich*
**Arbeitstitel (EN):** *Your coffee machine has no pump*
**Format:** Short (≈ 60 s)

## Kernaussage

Die klassische Filtermaschine hat **keine Pumpe**. Ein einziges Heizelement erledigt
drei Aufgaben:

1. Es **pumpt**: Wasser läuft vom Tank über ein **Rückschlagventil** in ein Alu-Rohr
   am Heizelement. Dort siedet es lokal, und Dampfblasen schieben Wasserpfropfen das
   Steigrohr hinauf. Das ist eine **Blasenpumpe (Geysir- bzw. Mammutpumpe-Prinzip)**,
   daher das Blubbern. Das Ventil sorgt dafür, dass der Dampf nur nach oben ausweichen kann.
2. Es **heizt** das Brühwasser.
3. Es hält die **Warmhalteplatte** warm. Dasselbe Element sitzt direkt darunter.

Darum ist die Maschine fast unzerstörbar billig: eine Heizschlange, ein Ventil, ein
Thermostat (Bimetall) und eine Thermosicherung.

## Zahlen mit Rechenweg

| Größe | Wert | Rechnung |
|---|---|---|
| 1 l Wasser von 15 °C auf 95 °C | ≈ 335 kJ | 4,19 kJ/(kg·K) × 1 kg × 80 K |
| bei 1.000 W | ≈ 5,6 min | 335.000 J / 1.000 W, also ohne Verluste. Reale Brühzeit für 1 l liegt darüber, das passt |
| Kosten pro Liter Kaffee (Energie) | ≈ 3 ct | 0,093 kWh × 0,30 €, Anschluss an „Energy = Money“ |

## Beats

1. **Hook:** „There's no pump in here. So how does the water get up there?“ Schnitt durch die Maschine.
2. Wasser fällt durchs Rückschlagventil ins Heizrohr.
3. Sieden → Dampfblase → Pfropfen steigt (Manim: Blasen als Kreise, Wasser als Säule).
4. Warum das Ventil entscheidend ist: Ohne Ventil drückt der Dampf das Wasser zurück in den Tank.
5. Bonus: Dasselbe Element ist die Warmhalteplatte. Darum schmeckt Kaffee nach 1 h verbrannt.
6. Schlusszahl: 3 ct Energie pro Liter.

## Explosionsansicht (Blender)

Der Ablauf existiert schon als Demo: `explode/plans/coffee_machine.json` (Deckel ab →
Kanne raus → Kopf hoch → Filter raus → Gehäuse durchsichtig → Tank zurück → Platte hoch →
Heizrohr vor). Das Demo-Modell ist aber **schematisch**. Für das Video die echte
Maschine aufmessen, in NX nachmodellieren, als STEP exportieren und den Plan auf die
Cues der Narration (`"at": "cue:N"`) umstellen. Siehe `explode/README.md`.

## Vor dem Skript prüfen

- [ ] Aufbau an einem echten Gerät oder an einer Teardown-Quelle bestätigen. Es gibt
      Bauarten mit Durchlauferhitzer und Pumpe (Premium-Geräte). Im Skript „classic drip
      machine“ sagen.
- [ ] Brühtemperatur am Auslass: Messung oder Quelle (oft unter den empfohlenen 92–96 °C, ein guter Zusatz-Fact, wenn belegt).
- [ ] Eigene Aufnahme (Maschine aufschrauben) wäre der stärkste Beleg und gleichzeitig Originalinhalt.
