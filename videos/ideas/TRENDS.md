# Was auf YouTube gerade funktioniert (Stand: Ende November 2026)

Websuche vom 29.11.2026. **Vorab zur Qualität:** Die meisten Treffer stammen von
SEO-Blogs und Tool-Anbietern, die selbst Shorts-Generatoren verkaufen. Belastbar sind
nur die offiziellen YouTube-Hilfeseiten und die Berichterstattung darüber (TechCrunch).
Alle Zahlen zu Retention und CPM sind Folklore, solange sie nicht im eigenen
YouTube Studio auftauchen.

## 1. Die wichtigste Erkenntnis betrifft dieses Repo direkt

**YouTube demonetarisiert Massenware, nicht KI an sich.** Die Richtlinie „repetitious
content“ heißt seit dem 15.07.2025 **„inauthentic content“**. Gemeint sind Inhalte, die
„aussehen, als wären sie mit einer Vorlage gemacht, mit wenig bis keiner Variation
zwischen Videos, oder leicht in großer Menge reproduzierbar“
([YouTube Help, answer/1311392](https://support.google.com/youtube/answer/1311392?hl=en)).
Laut TechCrunch vom Juli 2026 gibt es inzwischen drei ausdrücklich nicht monetarisierbare
Typen: repetitive KI-Videos, verstörende oder emotional manipulative Clips und
synthetische KI-Personas zu sensiblen Themen wie Gesundheit und Finanzen
([TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/),
[Android Headlines](https://www.androidheadlines.com/2026/07/youtube-monetization-rules-ai-slop-inauthentic-content.html)).
Gegen die offizielle Seite habe ich diese drei Typen nicht geprüft.

**Was das für dich heißt:** MoneyPrinterTurbo „pur“ ist genau die Vorlage: Thema rein,
Stock-B-Roll gemischt, TTS drüber. Video #1 (`1_fan-stock-footage`) ist dieser Typ.
Deine eigene Pipeline aus geprüftem Skript, eigener Manim-Animation und Rechnung auf dem
Bildschirm ist das Gegenteil davon. **Dein Bauchgefühl, MoneyPrinterTurbo nur für
Skript, TTS und Cues zu nehmen, war nicht nur technisch richtig, sondern auch für die
Monetarisierung.** Bleib dabei. Stock-Material nur als Beleg (wie die drei Fotos im
Short), nie als Füllmaterial.

Konkrete Leitplanken daraus:
- Jedes Video braucht eine eigene Aussage oder Rechnung, die es so nirgends gibt.
- Keine Serie, deren Folgen sich nur im Thema-String unterscheiden. Gemeinsame
  Grafiksprache ist okay, gleicher Ablauf mit getauschten Wörtern nicht.
- Die TTS-Stimme ist kein Ausschlussgrund. Sie ist aber das Erste, was „mass-produced“
  signalisiert. Mittelfristig die eigene Stimme testen (siehe Abschnitt 4).

## 2. Was bei Wissens- und Technikkanälen funktioniert

- **Eine Frage pro Video, ein festes Format.** Kurzgesagt (10–15 min, eine große Frage),
  SciShow (eine praktische Frage pro Folge), Veritasium (lebt von der Überraschung)
  ([ChannelHunt](https://channel-hunt.com/blog/best-education-youtube-channels-2026),
  [AIR](https://air.io/en/trending/10-most-popular-educational-youtubers-in-2026)).
- **Physik und Mathe** werden als Nische mit hoher Sehdauer genannt. Ein Monatsreport
  gibt für Physik 3,46 % Engagement an, hinter Hardware (4,96 %) und Gaming (4,48 %)
  ([hype.ad](https://hype.ad/blog/trending-topics/science-and-tech/may-2026)).
  Das sind Einzelquellen, also mit Vorsicht.
- **Animierte Ingenieurskanäle** als Referenz: Branch Education (3D-Visualisierung),
  Real Engineering, MinutePhysics (minimalistisch), Eugene Khutoryansky, und im
  deutschsprachigen Raum 100SekundenPhysik
  ([autonolab](https://blog.autonolab.com/niches/2026-02-08-faceless-youtube-science/),
  [gauravtiwari](https://gauravtiwari.org/best-physics-youtube-channels/),
  [socialbook](https://blog.socialbook.io/blog/top-15-educational-youtube-channels-to-watch-in-2026/)).
  Wachstumsdaten liefert die Suche nicht, dafür bräuchte man Social Blade.
- **CPM:** 8–18 $ für allgemeine Wissenschaft, 12–25 $ für Medizin. Das stammt aus
  einem einzigen Blog ([clippie](https://clippie.ai/blog/faceless-ai-explainer-channel-youtube-science-tech-2026))
  und ist für einen deutschen Kanal mit englischen Videos nicht übertragbar.

## 3. Shorts vs. Long-Form

- **Shorts als Entdeckungskanal, Long-Form als Bindung und Einnahme.** Darin sind sich
  die Quellen einig ([trends.usa.one](https://trends.usa.one/75-youtube-trends-that-actually-exploded-in-may-2026.html)).
  Deine Aufstellung mit Short plus Long-Form zum selben Thema ist genau das Muster.
- **Die ersten 1–2 Sekunden** entscheiden. Mehrere Quellen sagen sinngemäß, dass
  bessere Retention in der ersten Sekunde mehr bringt als bessere Produktion
  ([TrueFuture Media](https://www.truefuturemedia.com/articles/youtube-shorts-algorithm-data-backed-guide),
  [SocialBee](https://socialbee.com/blog/youtube-algorithm/)).
- **Retention-Schwellen** („65 % unter 30 s“, „50 % bei 30–60 s“) sind **nicht offiziell**.
  Eine der Quellen sagt das selbst: Es gibt keinen universellen Schwellenwert
  ([reelforgeai](https://reelforgeai.io/blog/youtube-shorts-algorithm-2026-complete-guide)).
  Maßgeblich ist die Kurve „Weitergesehen vs. weggewischt“ im eigenen Studio.
- **Achtung, Fehler in den Quellen:** Ein Blog nennt 90 s als Maximallänge für Shorts.
  YouTube hat Shorts aber schon im Oktober 2024 auf **bis zu 3 Minuten** verlängert.
  Dein 88-s-Short liegt bequem darunter.
- Oktober 2026: Shorts-Empfehlungen sollen Originale gegenüber Re-Uploads bevorzugen
  ([AIR](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views)).
  Das ist eine Sekundärquelle, passt aber zu Abschnitt 1.

## 4. Was ich daraus für den Kanal ableite

1. **Format festnageln:** „Ein Ingenieur rechnet Alltagsdinge nach“, jede Folge endet
   mit einer Zahl in kWh oder €. Siehe [README.md](README.md).
2. **Pro Thema ein Short (≤ 90 s, Hook in Satz 1) und ein Long-Form (3–8 min)**, wie
   beim Ventilator. Der Short verlinkt auf das lange Video („Related video“).
3. **Der Hook ist eine überraschende Zahl**, keine Frage. *„Your workout makes 3 cents
   of electricity“* schlägt *„Can you power your home with a bike?“*
4. **Die eigene Stimme ausprobieren.** Edge TTS ist sauber, aber austauschbar. Die
   Pipeline hängt an exakten Cue-Zeiten. `narrate.py` misst ohnehin pro Zeile, das
   funktioniert genauso mit eigenen Aufnahmen pro Zeile.
5. **Die Rechnung auf den Bildschirm.** `review.py` prüft sie, und Zuschauer, die sie
   nachrechnen, kommentieren. Kommentare sind ein Signal für den Algorithmus.
6. **Nicht** auf 10 Videos pro Woche skalieren. Das wäre genau der Massenware-Pfad aus
   Abschnitt 1. Lieber ein geprüftes Video alle ein bis zwei Wochen.

## Quellen

- [YouTube Help: Inauthentic content (answer/1311392)](https://support.google.com/youtube/answer/1311392?hl=en)
- [YouTube Help: answer/87047](https://support.google.com/youtube/answer/87047)
- [TechCrunch, 20.07.2026: YouTube clarifies policies around AI slop](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)
- [TechCrunch, 09.07.2025: crackdown on mass-produced videos](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows)
- [Android Headlines, 07/2026](https://www.androidheadlines.com/2026/07/youtube-monetization-rules-ai-slop-inauthentic-content.html)
- [ChannelHunt: Best Educational YouTube Channels 2026](https://channel-hunt.com/blog/best-education-youtube-channels-2026)
- [AIR: Most popular educational YouTubers 2026](https://air.io/en/trending/10-most-popular-educational-youtubers-in-2026)
- [AIR: 2026 YouTube algorithm updates](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views)
- [hype.ad: Science & Tech trends May 2026](https://hype.ad/blog/trending-topics/science-and-tech/may-2026)
- [trends.usa.one: YouTube trends May 2026](https://trends.usa.one/75-youtube-trends-that-actually-exploded-in-may-2026.html)
- [clippie: Faceless AI explainer channel 2026](https://clippie.ai/blog/faceless-ai-explainer-channel-youtube-science-tech-2026)
- [TrueFuture Media: Shorts algorithm](https://www.truefuturemedia.com/articles/youtube-shorts-algorithm-data-backed-guide)
- [SocialBee: YouTube algorithm 2026](https://socialbee.com/blog/youtube-algorithm/)
- [ReelForge: Shorts algorithm 2026](https://reelforgeai.io/blog/youtube-shorts-algorithm-2026-complete-guide)
- [autonolab: Faceless science channels](https://blog.autonolab.com/niches/2026-02-08-faceless-youtube-science/)
- [gauravtiwari: Best physics channels](https://gauravtiwari.org/best-physics-youtube-channels/)
- [socialbook: Top 15 educational channels](https://blog.socialbook.io/blog/top-15-educational-youtube-channels-to-watch-in-2026/)
