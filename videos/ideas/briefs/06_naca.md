# 06: Warum NACA-Profile, geht es auch anders?

**Quelle:** To-Do „Projekt“: *Warum NACA, geht auch anders?*, dazu „Abbildungen von
Axial vs. Radial“ und „Plots der Geschwindigkeitsdreiecke schöner, mit Pfeilen“ aus
derselben Liste. Die Arbeit an den Plots ist schon halb ein Video.
**Arbeitstitel (EN):** *Why do we still use 1930s wing shapes?*
**Format:** Long-Form (6–8 min), Nische Strömungsmaschinen

## Kernaussage

NACA-Profile sind **parametrische Familien** aus den 1930ern: Die 4-stellige Serie
beschreibt ein Profil mit drei Zahlen (maximale Wölbung, deren Lage, Dicke). Daher
kommt ihre Beliebtheit: Sie sind gut dokumentiert, reproduzierbar und vermessen.
**Ja, es geht anders**, und in modernen Verdichtern ist das längst Standard:

- **NACA-65-Serie:** die klassischen Verdichterprofile aus Kaskadenversuchen.
- **DCA/MCA** (Double/Multiple Circular Arc): für transsonische Verdichter.
- **CDA** (Controlled Diffusion Airfoils, ab den 1980ern): Die Druckverteilung wird
  *vorgegeben* und das Profil daraus berechnet, statt eine Form zu wählen und zu messen.
- Heute: frei parametrisierte Profile (Splines/Bézier), direkt CFD-optimiert.

Die Pointe: Die Frage „NACA oder nicht?“ ist eigentlich die Frage **„Form vorgeben oder
Ziel vorgeben?“**. Das verbindet das Video mit Brief 07 (Topologieoptimierung).

## Beats

1. **Hook:** Flügelprofil einer Cessna (NACA 2412) und Schaufel eines modernen Triebwerks übereinander. Warum sehen sie so verschieden aus?
2. NACA-4-Formel live: drei Schieberegler (m, p, t) verformen das Profil (Manim-ValueTracker).
3. Warum das 1933 genial war: Windkanal-Kataloge, vergleichbare Messreihen.
4. Geschwindigkeitsdreiecke (aus der Projektarbeit, „schöner, mit Pfeilen“) zeigen, was eine Verdichterschaufel anders braucht.
5. CDA: Druckverteilung vorgeben → Profil ausrechnen, als Umkehrung animiert.
6. Heute: Optimierer schiebt Spline-Kontrollpunkte → Übergang zu Topologieoptimierung.

## Vor dem Skript prüfen

- [ ] NACA-4-Gleichungen (Dickenverteilung, Wölbungslinie) aus *Abbott & von Doenhoff,
      Theory of Wing Sections* übernehmen, nicht aus dem Gedächtnis.
- [ ] Jahreszahlen: NACA-4 (Jacobs et al., 1933), NACA-65, CDA (Hobbs & Weingold, 1984)
      im Original prüfen.
- [ ] Bilder realer Schaufeln: nur mit klarer Lizenz (Wikimedia Commons mit Lizenzangabe
      oder eigene Fotos/CAD).
- [ ] Wenn Material aus der Uni-Projektarbeit gezeigt wird: Rechte und Daten von Dritten
      klären (Parameter aus fremden Arbeiten nicht ungeprüft übernehmen).

## Risiko

Gering. Kleinere Zielgruppe, aber hohe Glaubwürdigkeit für einen Ingenieurskanal.
