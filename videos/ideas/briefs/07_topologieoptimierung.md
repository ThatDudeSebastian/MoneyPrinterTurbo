# 07: Topologieoptimierung in 88 Zeilen

**Quelle:** To-Do „Relevante Interessen für die Zukunft“: *Optimized Topology coden*,
„Ideen“: *something like topology optimisation for programming!!*
**Arbeitstitel (EN):** *Let physics design the part*
**Format:** Long-Form (6–10 min) + Short (nur die Evolution des Bauteils, 30 s, Loop)

## Kernaussage

Man gibt nicht die Form vor, sondern **Lasten, Lager und Materialmenge**. Ein Optimierer
entscheidet für jedes Pixel, ob dort Material sein soll. Das Standardverfahren **SIMP**
passt in ein lehrbuchbekanntes kurzes Programm: Sigmunds „99-line“ MATLAB-Code (2001)
bzw. der Nachfolger mit 88 Zeilen (Andreassen et al., 2011). Die Ergebnisse sehen
knochenartig aus, weil Knochen dasselbe Problem lösen.

## Warum das für den Kanal besonders gut ist

- **Die Animation ist echt.** Keine Illustration: Man rechnet die Optimierung in
  Python/NumPy und rendert jede Iteration als Frame. Das ist der stärkste mögliche
  Schutz gegen den „inauthentic“-Vorwurf (TRENDS.md) und gleichzeitig hypnotischer
  Short-Content, der als Loop funktioniert.
- Es verbindet die eigenen Notizen: FEA (Phase-Field, Ansys, nTop), „optimize everything,
  from machines to office chairs to fans“ und Brief 06.

## Kerninhalt

1. Gitter aus Elementen, Dichte ρₑ ∈ [0, 1], Steifigkeit Eₑ = ρₑᵖ · E₀ mit **p = 3**
   (Penalisierung macht Zwischenwerte „teuer“ → schwarz-weiße Lösungen).
2. Ziel: Nachgiebigkeit (Compliance) minimieren bei festem Volumenanteil (z. B. 50 %).
3. Sensitivität aus einer FE-Lösung pro Iteration, Update mit Optimality Criteria.
4. Dichtefilter gegen Schachbrettmuster: das klassische Artefakt, gut zu zeigen.
5. Klassiker: MBB-Balken. Nach ~50–100 Iterationen entsteht ein Fachwerk.

**„Topologieoptimierung fürs Programmieren“** (die zweite To-Do) kann der Schluss-Gedanke
sein: Gibt es ein Analogon für Code, also Ziel und Randbedingungen vorgeben und Struktur
entstehen lassen? Als offene Frage, nicht als Behauptung.

## Umsetzung im Repo

- Eigenes Modul `videos/topopt/` mit NumPy/SciPy-Port des 88-Zeilen-Codes, deterministisch.
  Jede Iteration als `.npy` speichern, Manim zeigt `ImageMobject`-Frames an Cue-Ankern.
- Selfcheck analog zum Ventilator: Volumenanteil bleibt im Toleranzband,
  Compliance fällt monoton (nach Einschwingen), Ergebnis symmetrisch zur Lastachse.
- **Lizenz:** Den MATLAB-Code nicht abschreiben, sondern nach dem Paper neu
  implementieren und das Paper zitieren. Bei Übernahme eines Python-Ports
  dessen Lizenz prüfen.

## Beats (Long-Form)

1. **Hook:** Leerer Block, Lastpfeil, 3 s später ein Fachwerk. „No one designed this.“
2. Warum Form vorgeben der falsche Ansatz ist (Rückgriff auf NACA, Brief 06).
3. SIMP in drei Bildern: Dichte, Penalisierung (Kurve Eₑ über ρ für p = 1, 3), Volumenbudget.
4. Iterationen laufen lassen, Compliance-Kurve daneben.
5. Schachbrett-Artefakt zeigen und mit Filter beheben.
6. Variation: Lastfall ändern → anderes Fachwerk. Verbindung zu Knochen (Wolffsches Gesetz,
   **belegen**).
7. Ausblick: 3D, Fertigbarkeit, warum 3D-Druck das erst nutzbar macht.

## Vor dem Skript prüfen

- [ ] Sigmund (2001), *A 99 line topology optimization code written in Matlab*, und
      Andreassen et al. (2011), *Efficient topology optimization in MATLAB using 88 lines of code*:
      Titel, Jahr und Kernaussagen gegen die Originale prüfen.
- [ ] Wolffsches Gesetz: Aussage vorsichtig formulieren und belegen.

## Risiko

Gering, aber der Aufwand ist der höchste im Backlog (eigener Solver). Er ist dafür
wiederverwendbar: Jede weitere Folge („Optimizing an office chair“, „… a fan blade“)
nutzt denselben Code. Das ist die Brücke zur Vision aus den Notizen.
