# 04: Jedes Wälzlager ist ein Planetengetriebe

**Quelle:** To-Do „Ideen“: *Wälzlager: Planetengetriebelager? Sonne ist Innenring,
Planeten sind Wälzkörper*
**Arbeitstitel (EN):** *Every ball bearing is secretly a planetary gearbox*
**Format:** Long-Form (4–6 min) + Short als Teaser

## Richtiger Riecher

Die Analogie stimmt nicht nur ungefähr, sie ist **exakt die Kinematik**, mit der die
Schwingungsdiagnose Lagerschäden findet:

| Planetengetriebe | Wälzlager |
|---|---|
| Sonnenrad | Innenring (dreht mit der Welle) |
| Planeten | Wälzkörper (Kugeln/Rollen) |
| Planetenträger (Steg) | **Käfig** |
| Hohlrad | Außenring (steht) |

Mit stehendem Außenring und Abrollen ohne Schlupf folgt für die Käfigdrehzahl
(Fundamental Train Frequency):

$$\frac{n_\text{Käfig}}{n_\text{Welle}} = \frac{1}{2}\left(1 - \frac{d}{D_\text{pw}}\cos\alpha\right)$$

mit Wälzkörperdurchmesser *d*, Teilkreisdurchmesser *D*ₚw und Druckwinkel α. Für übliche
Lager ist *d/D*ₚw ≈ 0,15–0,25, also läuft der Käfig mit **≈ 0,38–0,43** der Wellendrehzahl,
nicht mit 0,5. Die Analogie liefert auch die übrigen Diagnosefrequenzen (BPFO, BPFI, BSF).
Ein Wälzlager ist damit ein Planetengetriebe, dessen „Abtrieb“ (der Käfig) nur niemand nutzt.

## ⚠️ Fund im bestehenden Ventilator-Video

`fan_short.py` (`bearing()`, Docstring und Selfcheck) und `fan_long.py` lassen den Käfig
mit **genau halber** Wellendrehzahl laufen. Der Docstring begründet das mit „equal race
radii“. Das stimmt nicht: Die Hälfte ergibt sich nur im Grenzfall *d* → 0. Für die
**gezeichnete** Geometrie gilt (Kontaktradien der Laufbahnen, Außenring fest):

- Short: r_in = 0,11, r_out = 0,27 → ω_Käfig/ω_Welle = r_in / (r_in + r_out) = 0,11/0,38 ≈ **0,29**
- Long: r_in = 0,19, r_out = 0,46 → 0,19/0,65 ≈ **0,29**

Die Narration erwähnt das Verhältnis nicht, es ist also nur ein visueller Fehler, den
kaum jemand bemerkt. Ich habe ihn **nicht** geändert: Das wäre ein neuer Render der
veröffentlichten Videos. Für dieses Video muss es aber stimmen, sonst widerlegt es
sich selbst. Beim nächsten Render von fan_short/fan_long `0.05` → `0.1 × r_in/(r_in+r_out)`
setzen und den Docstring korrigieren.

## Beats (Long-Form)

1. **Hook:** Ein Kugellager in Zeitlupe, dann ein Planetengetriebe in Zeitlupe, beide gleich eingefärbt.
2. Planetengetriebe in 60 s: Willis-Gleichung, Steg-Drehzahl.
3. Umfärben: Sonne → Innenring, Planeten → Kugeln, Steg → Käfig.
4. Formel herleiten, Grenzfall *d* → 0 ⇒ ½. **Die eigene Ventilator-Animation als
   Fehlerbeispiel zeigen.** Ehrlich und sympathisch, und es verbindet die Videos.
5. Anwendung: Warum ein Käfigschaden bei ≈ 0,4 × Drehzahl im Spektrum auftaucht (FTF).
6. Schlussfrage: Gibt es Lager, die den Käfig als Abtrieb nutzen? Recherche nötig
   (Stichwort Wälzkörper-/Traktionsgetriebe).

## Visuals (Manim)

- `bearing()` und ein neues `planetary()` aus denselben Primitiven, Selfcheck: alle
  Rotationen um einen Punkt (dieselbe Prüfung wie im Ventilator-Selfcheck).
- Drehzahlen als ValueTracker. Der Käfig wird mit der Formel getrieben, nicht mit einer Konstante.

## Vor dem Skript prüfen

- [ ] Formel und Vorzeichenkonvention gegen ein Lagerbuch (z. B. Harris, *Rolling
      Bearing Analysis*) oder einen Herstellerkatalog (SKF/Schaeffler) prüfen.
- [ ] Ein reales Lager wählen (z. B. 6205) und *d*, *D*ₚw aus dem Katalog nehmen,
      damit die Zahl im Video konkret ist.
