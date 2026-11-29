# 12: Reihe „Technische Mechanik in 60 Sekunden“

**Quelle:** To-Do „YT Shorts“, sechs Einträge, die eine Reihe bilden:
*Schubmittelpunkt vs. Massenmittelpunkt, Punktmasse, Schwerpunkt, Mittelpunkt* ·
*Statisches Moment (FTM 1. Grades), Flächenträgheitsmoment, Massenträgheitsmoment* ·
*Steiner-Anteil* (zweimal in der Liste, hier zusammengeführt) · *Schubflussverlauf verschiedener Profile* ·
*Mohrscher Spannungskreis und Ableitung der Versagenshypothesen* ·
*„Cousinenformel“* (unklar, siehe unten)

**Format:** Short-Reihe, je 45–75 s. Manim ist dafür perfekt, weil alles Geometrie und Formeln sind.
**Zielgruppe:** Studierende Maschinenbau/Bauingenieurwesen, also kleiner, aber mit hoher
Wiederkehr in Prüfungsphasen. Die ersten Folgen auf Deutsch zu machen, ist hier eine
ernsthafte Option, weil die Begriffe (Steiner-Anteil, Schubmittelpunkt) im
deutschsprachigen Studium so heißen und genau so gesucht werden.

## Reihenfolge (jede Folge baut auf der vorigen auf)

### 12a: Vier „Mittelpunkte“, die nicht dasselbe sind
- **Geometrischer Mittelpunkt**: nur bei symmetrischen Körpern definiert.
- **Flächenschwerpunkt**: hängt nur von der Form ab.
- **Massenmittelpunkt/Schwerpunkt**: hängt von der Dichteverteilung ab (im homogenen
  Schwerefeld identisch). Die **Punktmasse** ist das Modell, das die ganze Masse dorthin legt.
- **Schubmittelpunkt**: Der Punkt, durch den eine Querkraft gehen muss, damit sich das
  Profil **nicht verdrillt**. Beim U-Profil liegt er **außerhalb** des Materials.
- **Hook:** Ein U-Profil, mittig belastet, verdreht sich. Die Last wandert nach außen
  ins Leere, und es biegt sich sauber.
- Zahl: Dünnwandiges U-Profil mit gleicher Wanddicke, Steghöhe *h*, Flanschbreite *b*:
  Abstand des Schubmittelpunkts von der Stegmitte **e = 3b² / (h + 6b)**.
  Beispiel: b = 50 mm, h = 100 mm → e = 18,75 mm hinter dem Steg.

### 12b: Statisches Moment, Flächenträgheitsmoment, Massenträgheitsmoment
- S = ∫ y dA (Flächenmoment 1. Grades): **null um die Schwerachse**, so findet man den Schwerpunkt.
- I = ∫ y² dA (2. Grades): Biegesteifigkeit, Einheit m⁴.
- J = ∫ r² dm: Drehträgheit, Einheit kg·m². Die Formel sieht gleich aus, die Physik ist eine andere.
- **Hook:** „Same formula, three different things. Only one of them cares about mass.“

### 12c: Steiner-Anteil, oder warum ein I-Träger so aussieht
- I = I_s + A · a². Material weit weg von der Schwerachse zählt **quadratisch**.
- **Hook:** Dieselbe Fläche einmal als Vollquadrat, einmal als I-Profil. Balken für I wachsen live.
- Rechenbeispiel im Video selbst durchrechnen und `review.py` prüfen lassen.

### 12d: Schubflussverlauf in Profilen
- q(s) = Q · S(s) / I: **linear** in den Flanschen, **parabolisch** im Steg (I- und U-Profil).
- Geschlossener Kasten: Statisch unbestimmter Anteil, also der Bogen zur Torsion (Bredt).
- Visuell: Pfeile als „Strömung“ durchs Profil. Am U-Profil sieht man direkt, warum der
  Schubmittelpunkt außen liegt. Das schließt den Kreis zu 12a.

### 12e: Mohrscher Spannungskreis und Versagenshypothesen
- Element drehen → (σ, τ) läuft auf einem Kreis. Hauptspannungen = Schnittpunkte mit der σ-Achse.
- **Tresca**: Versagen bei τ_max = Kreisradius erreicht einen Grenzwert.
- **Von Mises**: Gestaltänderungsenergie, alle drei Kreise im 3D-Fall.
- **Mohr-Coulomb**: Einhüllende an die Kreise, für spröde/reibungsbehaftete Werkstoffe.
- **Hook:** „Rotate this square and its stresses draw a perfect circle.“ Das ist eine
  Animation, die es im Lehrbuch nicht gibt.

### „Cousinenformel“: unklar
In der Liste steht *Cousinenformel*. Den Begriff kenne ich in der TM nicht. Vermutlich ist
es eine Diktierfunktion-Verschreibung. Kandidaten im Kontext: **Kesselformel**
(σ = p·d / (2s)), **Kosinussatz**, **Bredtsche Formel**. **Bitte klären**, bevor daraus
eine Folge wird.

## Vor dem Skript prüfen

- [ ] Alle Formeln gegen ein Lehrbuch (Gross/Hauger/Schröder/Wall, *Technische Mechanik 2*) prüfen,
      insbesondere e = 3b²/(h + 6b) und dessen Voraussetzungen (dünnwandig, gleiche Dicke).
- [ ] Vorzeichenkonventionen beim Mohrschen Kreis (τ nach oben oder unten) einheitlich festlegen und im Video nennen.
- [ ] Sprache entscheiden: DE (Suchbegriffe, Prüfungsphase) oder EN (Reichweite). Nicht mischen.
