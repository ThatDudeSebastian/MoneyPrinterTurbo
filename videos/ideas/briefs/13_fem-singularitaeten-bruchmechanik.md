# 13: Singularitäten in FEM → Rissspitze → Rissfortschritt

**Quelle:** To-Do „YT Shorts“: *Video on numerical singularities in FEM* und
*Rissimulationen, Rissfortschritt, Bruchmechanik*
**Arbeitstitel (EN):** *Refine the mesh and the stress goes to infinity. Your FEA isn't broken.*
**Format:** Short + Long-Form. Zwei Einträge, eine Geschichte

## Kernaussage

An einer scharfen einspringenden Ecke, an einer Punktlast oder einer Punktlagerung ist
die Spannung der **Kontinuumslösung unendlich**. Das ist kein Bug im Solver, sondern
die Mathematik des Modells. Wer dort das Netz verfeinert, sieht die Spannung ohne
Grenze wachsen. Wer das nicht weiß, „konvergiert“ zu einer Zahl, die nur von der
Elementgröße abhängt.

Der Clou: **Eine Rissspitze ist genau so eine Singularität**, und die Bruchmechanik macht
daraus ein Werkzeug. Sie fragt nicht nach der unendlichen Spannung, sondern nach deren
**Stärke** (Spannungsintensitätsfaktor K).

## Physik

- Einspringende Ecke (Williams, 1952): σ ~ r^(λ−1). Für eine 90°-Innenecke (270°
  Material) ist λ ≈ 0,544 → **σ ~ r^−0,46**.
- Riss (360°-„Ecke“): λ = 0,5 → **σ ~ r^−1/2**, also σ = K / √(2πr). K enthält Last
  und Geometrie und ist endlich.
- Rissfortschritt unter Schwingbelastung (Paris-Gesetz): **da/dN = C · ΔKᵐ**. Der Riss
  wächst pro Lastzyklus, erst langsam, dann immer schneller, bis K die Bruchzähigkeit K_Ic erreicht.

## Beats (Short)

1. **Hook:** Netz wird 4× verfeinert, die Max-Spannung springt 100 → 140 → 190 → 260 MPa
   (**Zahlen aus eigener Rechnung**, nicht erfinden).
2. „It never converges, and it shouldn't.“ Log-log-Plot: Gerade mit Steigung −0,46.
3. Was man stattdessen tut: realen Radius modellieren, Spannung im Abstand auswerten oder Hot-Spot-Verfahren.
4. Brücke: „A crack tip is the same infinity. Engineers measure how strong it is.“

## Long-Form zusätzlich

- K und Bruchzähigkeit, Paris-Kurve mit drei Bereichen.
- Rissfortschritts-Simulation selbst rechnen (Paris-Gesetz numerisch integrieren) und Restlebensdauer zeigen.
- Phase-Field-Methoden (aus den „Ideen“-Notizen) als Ausblick: Risse ohne explizite Rissspitze.
- Übergang zu Brief 14 (Eschede): ein Ermüdungsriss mit tragischen Folgen.

## Umsetzung

Für echte Konvergenzdaten ein kleines 2D-FE-Modell rechnen (L-Profil, scikit-fem oder
FEniCSx, **ohne Ansys-Lizenzbilder**). Die Zahlen auf dem Bildschirm kommen dann aus
dem Repo und sind reproduzierbar. Das passt zur `make check`-Philosophie.

## Vor dem Skript prüfen

- [ ] Williams-Eigenwert für 90° gegen das Original oder ein Bruchmechanik-Lehrbuch (Anderson, *Fracture Mechanics*) prüfen.
- [ ] Paris-Gesetz-Konstanten nur mit Werkstoffquelle, sonst normiert ohne Zahlen zeigen.
