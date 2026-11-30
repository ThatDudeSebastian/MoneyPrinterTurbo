# 10: Die Turbine im Zahnarztbohrer

**Quelle:** To-Do „YT Shorts“: *Wie läuft die Turbomaschine im Zahnarztbohrer* und
*Und warum wird dort eine Radialturbine verwendet: Fliehkraft, hohe Umfangsgeschw., Bauraum*
**Arbeitstitel (EN):** *The fastest machine you own is in your dentist's hand*
**Format:** Short + Long-Form (Strömungsmaschinen-Nische, eigenes Fachgebiet)

## Kernaussage

Das hohe Pfeifen ist eine **Druckluftturbine** im Kopf des Handstücks: wenige Millimeter
Rotor, angetrieben von Druckluft aus der Behandlungseinheit, im Leerlauf **mehrere
hunderttausend U/min**. Darum braucht das Handstück keinen Motor und keinen Strom.
Es ist leicht, dünn und autoklavierbar.

## Richtiger Riecher bei „Fliehkraft, Umfangsgeschwindigkeit, Bauraum“

Genau diese drei Punkte sind die Begründung. Der wichtigste Mechanismus dahinter:

- Bei **radialen Schaufeln** wirkt die Fliehkraft **längs** der Schaufel, also als
  reiner Zug, kaum Biegung. Axialschaufeln werden durch Umlenkung und Fliehkraft auch
  auf Biegung belastet. Deshalb tolerieren Radialräder (wie im Turbolader) sehr hohe
  Umfangsgeschwindigkeiten.
- Eine radiale Stufe setzt ein **hohes Druckverhältnis** in einer Stufe um, also mit
  minimalem Bauraum.
- Bei einigen Millimetern Durchmesser gibt es für mehrere Axialstufen schlicht keinen Platz.

**Zu prüfen:** Viele Dental-Turbinen sind eher **tangential angeströmte Aktionsturbinen**
(Pelton-ähnlich: Strahl trifft auf Schaufeltaschen am Umfang) als klassische
Radialturbinen wie im Turbolader. Für die Bauart eine Patentschrift oder einen
Hersteller-Schnitt heranziehen. Diese Nuance ist für Fachpublikum der Unterschied
zwischen glaubwürdig und „eh, nicht ganz“.

## Zahlen mit Rechenweg

| Größe | Wert | Rechnung |
|---|---|---|
| Drehzahl Leerlauf | 300.000–400.000 U/min | Größenordnung laut Herstellerangaben. **Konkretes Modell zitieren** |
| Rotordurchmesser | ≈ 6–8 mm (annehmen, belegen) | |
| Umfangsgeschwindigkeit | **≈ 95–170 m/s** | π · d · n / 60, z. B. π × 0,007 m × 400.000 / 60 ≈ 147 m/s |
| Fliehkraftspannung im dünnen Ring (Stahl) | ≈ 70–220 MPa | σ ≈ ρ · v², ρ = 7.850 kg/m³ |
| zum Vergleich: Pkw-Rad bei 130 km/h | 36 m/s | Die Spitze der Dentalturbine ist 3–4× schneller |

## Beats (Short)

1. **Hook:** Das Pfeifgeräusch. „That sound is a turbine spinning 400,000 times a minute.“
2. Schnitt durchs Handstück: Luftkanal, Rotor, Lager, Bohrer. Rotation nach Muster von `bearing()` mit Achsen-Selfcheck.
3. Rechnung zur Umfangsgeschwindigkeit live: 147 m/s ≈ 530 km/h.
4. Warum radial: Fliehkraft-Pfeile längs der Schaufel (Zug) vs. quer (Biegung).
5. Schluss: „No motor, no electricity, just air.“

## Explosionsansicht

Gehäuse auf `ghost`, Innenteile per `move` auseinander. Werkzeug: `explode/` (NX →
STEP → Blender). Die Innenteile eines echten Geräts als Referenz zerlegen und
fotografieren, dann nachmodellieren. Keine heruntergeladenen Modelle mit unklarer Lizenz.

## Vor dem Skript prüfen

- [ ] Drehzahl, Antriebsdruck, Rotordurchmesser und Lagerart (Keramik-Kugellager
      sind verbreitet) für **ein reales Modell** aus Herstellerunterlagen.
- [ ] Bauart (Aktions- vs. Radialturbine) s. o.
- [ ] Alternative nennen: elektrische Handstücke mit Übersetzung (rotes Winkelstück).
