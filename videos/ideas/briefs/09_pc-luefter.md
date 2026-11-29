# 09: Lüfterkonfiguration im Gaming-PC

**Quelle:** To-Do „YT Shorts“: *Wie funktioniert die Lüfterkonfiguration im Gaming PC*
**Arbeitstitel (EN):** *More fans can make your PC hotter: the curve that decides it*
**Format:** Short + Long-Form. Große Zielgruppe (Gaming/Hardware hat laut TRENDS.md das höchste Engagement in Science & Tech)

## Kernaussage

Ein Lüfter liefert nicht „seine“ CFM vom Karton. Der Betriebspunkt ist der **Schnittpunkt
der Lüfterkennlinie** (Druck über Volumenstrom) **mit der Anlagenkennlinie** des
Gehäuses (Δp ~ V̇², durch Filter, Gitter und Radiatoren). Daraus folgen alle
Gaming-Mythen auf einen Schlag:

- **Staubfilter/Radiator davor** → steilere Anlagenkurve → weniger Durchfluss.
  Ein Lüfter mit „static pressure“-Auslegung verliert dann weniger.
- **Überdruck** (mehr Zuluft als Abluft) → Luft entweicht durch Ritzen. Staub kommt
  nur durch die gefilterten Einlässe herein. **Unterdruck** saugt Staub durch jede Ritze.
- **Zwei Lüfter in Reihe** addieren den Druck, **parallel** den Volumenstrom. Was mehr
  bringt, hängt von der Anlagenkurve ab.
- „Warme Luft steigt“ spielt bei Zwangskonvektion kaum eine Rolle. Hier verbindet sich
  das Video mit dem Ventilator-Video (Konvektion).

## Beats (Short)

1. **Hook:** „This fan says 70 CFM. In your case it's moving half that.“
2. Lüfterkennlinie (fallend) und Gehäusekennlinie (Parabel). Der Schnittpunkt wandert, wenn ein Filter dazukommt.
3. Über- vs. Unterdruck: Partikel-Animation an den Ritzen.
4. Schluss: „Filters in front, slightly more intake than exhaust.“

## Visuals

Kennlinien als Manim-Graphen mit ValueTracker (Filter-Widerstand wächst → Punkt
rutscht). Partikel-Strömung schematisch, **keine CFD vortäuschen**.

## Vor dem Skript prüfen

- [ ] Eine reale Lüfterkennlinie aus einem Datenblatt nehmen (z. B. Noctua/Arctic
      120 mm) und das Datenblatt als Quelle nennen.
- [ ] „Half the CFM“ im Hook nur verwenden, wenn die Rechnung mit realer Kennlinie und
      plausiblem Gehäusewiderstand das ergibt. Sonst die echte Zahl nehmen.
- [ ] Tests großer Hardware-Kanäle zu Lüfterkonfigurationen als Referenz lesen (nicht
      übernehmen, verlinken).
