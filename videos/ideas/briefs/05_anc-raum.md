# 05: Warum ANC keinen ganzen Raum leise macht

**Quelle:** To-Do „Ideen“: *ANC für Raum*
**Arbeitstitel (EN):** *Why noise cancelling can't silence a room*
**Format:** Short + Long-Form

## Kernaussage

Gegenschall löscht nur dort, wo die Gegenwelle phasengleich ankommt. Die „Zone der
Ruhe“ um einen Fehlermikrofon-Punkt ist grob **λ/10** groß (für ≈ 10 dB Dämpfung,
klassisches Ergebnis aus der Literatur zu aktiver Lärmminderung, z. B. Elliott & Nelson).
Kopfhörer funktionieren, weil der Gehörgang winzig ist. Ein Raum funktioniert nur bei
**tiefen Frequenzen** und nur um den Kopf herum. Raum-ANC ist also nicht unmöglich,
sondern nur ein Werkzeug gegen Brummen.

## Zahlen mit Rechenweg (c = 343 m/s)

| Frequenz | λ = c/f | Zone der Ruhe ≈ λ/10 | Beispiel |
|---|---|---|---|
| 50 Hz | 6,9 m | **69 cm** | Trafo-/Netzbrummen |
| 100 Hz | 3,4 m | **34 cm** | Motor, Lüfter, Straßenrumpeln |
| 300 Hz | 1,1 m | **11 cm** | Männerstimme (Grundton) |
| 1.000 Hz | 0,34 m | **3,4 cm** | Sprache, Verständlichkeit |

Unterhalb von ~300 Hz ist eine kopfgroße Ruhezone realistisch, für Sprache nicht. Deshalb
machen ANC-Kopfhörer Flugzeugbrummen weg, Stimmen aber kaum.

## Beats (Short)

1. **Hook:** „Noise cancelling works in your ears. In a room, it works in a bubble this big.“ Kreis von 3,4 cm um ein Ohr.
2. Zwei Wellen, Phasenverschiebung 180° → Auslöschung (Manim, ValueTracker auf die Phase).
3. Einen Schritt zur Seite: Wegdifferenz → Phase passt nicht mehr → Verstärkung statt Auslöschung.
4. Tabelle als wachsende Kreise: 1 kHz → 100 Hz → 50 Hz.
5. Pointe: „That's why it kills engine hum but not your colleague.“

## Long-Form zusätzlich

- Interferenzmuster im Raum (2D-Feld, zwei Punktquellen) als Heatmap, Ruhezonen als Inseln.
- Wo es tatsächlich eingesetzt wird: Auto-Innenräume (Motorordnungen), Kopfstützen,
  Lüftungskanäle (1D-Problem, dort funktioniert es gut!). **Beispiele vor dem Skript belegen.**
- Was für ein Zimmer wirklich hilft: Masse, Entkopplung, Absorber. Damit endet das Video
  bei Maschinenbau statt Elektronik.

## Vor dem Skript prüfen

- [ ] λ/10-Regel mit Primärquelle (Elliott & Nelson, *Active Control of Sound*, oder
      Review) und die zugehörige dB-Angabe exakt zitieren. Werte schwanken je nach
      Quelle (10 dB vs. andere Definitionen).
- [ ] Gültig im Diffusfeld bzw. für eine einzelne Fehlermikrofon-Position, Bedingung im Skript nennen.

## Risiko

Gering. Starkes Animationsthema: Wellenfelder sind in Manim billig und sehen gut aus.
