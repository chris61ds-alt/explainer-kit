# NOT JUST YOU – Regeln (gültig ab 25.11.2026)

**Diese Datei ist die einzige gültige Regelquelle.** Vor JEDER neuen Folge und jedem Remake komplett lesen.
`shared/rulecheck.py` prüft die mit ⚙ markierten Regeln automatisch beim Build (`build.py` → „rules PASS/FAIL“).
Alte, ersetzte Regeln stehen in `REGELN_ARCHIV.md` (nur zum Nachlesen, nicht anwenden).

---

## Ablauf jeder Folge (Pflicht)
1. `REGELN.md` lesen.
2. Quellen per Websuche prüfen, Zahlen notieren (Regel 1).
3. **Chris den Plan für die ersten 3 Sekunden zeigen** (Regel 11) – erst nach OK bauen. Läuft niemand mit: Plan oben in die Antwort schreiben und markieren.
4. `script.json` mit `"kind"` (Format, siehe Tabelle) + `caption.md` + `render.py`.
5. `python3 tools/preview.py epXX` ansehen → `python3 shared/build.py epXX` → muss **verify PASS** und **rules PASS** melden.
6. Veröffentlichen (Media-Repo, Sendeplan, Checkliste) und Caption mitliefern.

---

## A · Inhalt
1. **Keine erfundenen Zahlen.** Ehrliches Label (SURVEY · SMALL STUDY · PLATFORM DATA · MATH · ESTIMATE …). Vorbehalte in Fußzeile **und** Caption. Schematische Darstellungen als „schematic“ markieren. ⚙ (`sources` im script.json)
2. **Themen:** Daten, die überraschen – Psychologie, Geld, Beziehungen, Länder, Geschichte, Welt. Kein „sex“ im ersten Satz und auf dem Cover (Instagram).
3. **Cover = Frage** statt Behauptung („Is Black Friday really the cheapest day?“).

## B · Skript (Englisch)
4. **Hook spricht dich direkt an** (you / your), ohne Anlauf. ⚙
5. **Ein Gedanke pro Satz**, max. ~12 Wörter, Zahlen ausgeschrieben, Tempo `speed` 1.0 (Hook 1.05).
6. **Erst das Setup, dann die Zahl:** einmal gesprochen sagen, was ein Punkt / Balken / Korn bedeutet („Each dot is one child.“).
7. **Pausen:** 0,4–0,6 s zwischen Beats, **nach der Schlüsselzahl 0,8 s** (Beat in script.json mit `"key": true` markieren). ⚙
8. **Das Warum mit einem Alltagsvergleich** erklären, nicht nur mit Mathe.
9. **Pointe statt Loop:** letzter Satz ist ein vollständiger Schlusssatz; die Auflösung bleibt bis zum letzten Frame stehen; kein Rücksprung. Danach Beat `end` = „Not just you.“ – er wird automatisch **stumm** geschaltet (kurzes Halten auf dem Schlussbild, kein gesprochenes „Not just you“). ⚙
10. **Länge** je Format (Tabelle). ⚙

## C · Bild
11. **Die ersten 3 Sekunden** – die These als Mini-Film (1,5–2,5 s), **Bewegung ab Frame 0**, nah / Ich-Perspektive, ein Ereignis pro Satzteil mit Sound, ein plakatives Element IM Bild (Stempel, Zahl, Person) – kein leeres Erklär-Objekt, kein großer Titel. Dann Kamera raus ins Erklär-Objekt. **Plan vorher an Chris.** ⚙ (Bewegung ab Frame 0)
12. **Ein durchgehendes Objekt** trägt die Folge, alle Schnitte `"stay"`.
13. **Nichts steht still:** im Bildbereich nie länger als **1,5 s** ohne sichtbare Bewegung (Zähler, Wachsen, Schimmern, Kamera). ⚙
14. **Kamera zur Pointe:** in `why`/`end` fährt die Kamera (`fx2.camera` + `cam_path` bzw. `stand.payoff_cam`) – Rückzug aufs Gesamtbild oder langsames Heranfahren an die Antwort. ⚙
15. **Bild = Ton:** kleine Headline (BLK 84) zeigt genau, was gesagt wird, + ein Live-Zähler. Große Typo nur für die eine Zahl. Nie zwei neue Dinge gleichzeitig.
16. **Look (Chris, 13.11.2026):** außer Format `doku`: hell (Papier, weiche Schatten, `light_look` + `shadowed` bzw. `payoff_cam(..., ep=EP)`) für **alle** Formate, Reveal auf Schwarz, Orange nur als Akzent. Komplett dunkel nur, wenn die Geschichte es braucht (Nacht, Lichtkegel). *Offen (Entscheidung Chris):* Zeitreise-Linie dunkel wie die Referenz – bis dahin vorläufig erlaubt. ⚙
17. **Karten:** geht es um ein Land/eine Region, nur diesen Ausschnitt zeigen; Weltkarte nur bei echten Ländervergleichen.

## D · Caption
18. Aufbau: Hook-Frage + 1 Emoji · 2–3 kurze Absätze mit Ziffern · Pointe · Frage an die Zuschauer + 👇 · „Not just you (Vorbehalt)“ · „Source: …“. **Keine Hashtags.** ⚙

## E · Storytelling (Chris, 25.11.2026 – Referenz: Höhlentaucher-Video Boesmansgat)
19. **Startszene = Höhepunkt, nicht Frage:** Die Folge beginnt im spannendsten Moment (Ort, Zeit, Handlung), danach Rückblende. ⚙ (`story`: Beat `cold`)
20. **Einsatz-Satz in den ersten 10 s:** ein Satz, der eine Frage bis zum Ende offen hält („That one glance would cost him his life.“). ⚙ (Beat `stakes`)
21. **Eine Figur:** konkrete Person mit Name/Rolle/Zeit/Ort, der die Daten passieren; echt mit Quelle oder als „illustrative“ gekennzeichnet. Zahlen sind Kulisse, nicht Hauptsache.
22. **Aber / deshalb statt „und dann“:** jeder Abschnitt ist eine Wende (*But*) oder eine Folge (*So*). ⚙ (mind. ein „But“ und ein „So“)
23. **Früh platzieren, spät einlösen:** ein Detail aus den ersten 15 s kehrt in der Auflösung zurück. ⚙ (`"plant"` in script.json muss im Anfang und im `why`-Beat vorkommen)
24. **Licht erzählt mit:** Dunkel nur, wenn die Geschichte es verlangt (Nacht, Kerze, Höhle) – und dann bewusst als Dramaturgie (z. B. die Welt wird heller, wenn die Lösung kommt).

---

## F · Formate
| `kind` | Format | Länge ⚙ | Look | Pflicht-Bausteine |
|---|---|---|---|---|
| `standard` | Erklär-Folge | 24–32 s | hell | Regeln 1–18 |
| `stand` | Where do you stand? | 24–32 s | hell | Frage-Cover, „YOU?“-Marker (`stand.you_marker`) |
| `cliche` | Klischee-Check | 24–32 s | hell | Zitat → Daten → Stempel TRUE/HALF TRUE/FALSE |
| `riddle` | Rätsel | 24–34 s | hell | Frage → Regeln → kurzer 3-2-1 „Lock in your answer“ → Bauchgefühl → Lösung **im selben Video** |
| `pour` | Pour Test | 24–34 s | hell | wie `riddle`, Lösung als Sand, der in etwas Bekanntes rieselt |
| `board` | Beweiswand (Dyatlov-Referenz) | 45–120 s | dunkel | `shared/board.py`: eine durchgehende Wand, Kamerafahrt statt Schnitte, Fotos + Schreibmaschinenkarten + rote Fäden/Markierungen, echte PD-Zeitungsausschnitte, Stempel, Schluss-Zoom-out; **nie nur Karten (Chris 26.11.2026): etwa alle 8–12 s ein Zwischenschnitt – Archivfilm (`VideoInsert`), Bild/Zeichnung (`ShotInsert`), Zeitung auf dem Tisch (`BoardInsert`)**; Ton `audio="doku"` (durchgehendes Bett, Foley), −14 LUFS; Mythos nur als Behauptung |
| `top3` | Top-3-Legenden mit Schwarzblenden | 45–120 s | dunkel | Steigerung 3→1, jede Legende ehrlich als Legende markiert |
| `race` | Zeitreise-Linie | 24–40 s | dunkel vorläufig (offen) | `shared/race.py`: Scrubber + Ereignis-Marker, Fläche, Farbwechsel, Tempo bremst zum Höhepunkt; Stimme nur an 3–5 Stellen, dazwischen Musik |
| `map` | 3D-Karte | 24–32 s | hell | Regel 17, Blöcke = Werte |
| `story` | Geschichte mit Daten | 40–75 s | hell, dunkel nur szenisch (Regel 24) | Regeln 19–24: `cold` → `stakes` → Rückblende → *But* → *So* → Auflösung (`why`) mit eingelöstem Detail |
| `doku` | Doku-Look mit echten Bildern (Chris, 26.11.2026 – Referenz: Teotihuacan-Reel @jimswormhole) | 28–75 s, zügig: kein Bild steht und wartet | dunkel/erdig erlaubt, Licht erzählt mit (Regel 24) | wie `story` (Regeln 19–24) + `shared/doku.py`: Archivbilder (Wikimedia Commons: gemeinfrei/CC0/CC BY) mit langsamer Kamera, Orts-/Jahres-Tag oben links, **Quellenzeile pro Bild** (Titel · Urheber · Lizenz, klein und senkrecht am linken Rand) ⚙, Untertitel weiß + Gold. **Regel 12 hier:** Bildwechsel erlaubt, ein goldenes Element (Linie/Zähler) läuft über alle Bilder durch |
| `dokulong` | Lange Doku im Stil @jimswormhole (Chris, 07.12.2026 – Referenz: DMT-Reel, 131 s) | 90–135 s | Doku-Look | wie `doku` (alle Doku-Regeln, X4 ≤ 9 Beats/60 s) + **tiefes Thema** (echte Forscher, kühne Idee, ein konkreter Test, offene Frage als Cliffhanger, gern als Serie „Part n“) · Bildwechsel alle 2–3 s · gemeinfreie Gemälde/Archiv, Karten, Studien-Titel als Dokumentkarten; KI-Bilder nur über `publish/Imagen.gs` und als „AI-GENERATED“ markiert · Behauptungen von Firmen immer als Behauptung (X2) |
| `mystery` | Rätsel im Ancient-Aliens-Stil, echte Auflösung (Chris, 26.11.2026) | 28–75 s, zügig | Doku-Look | wie `doku` + **Spannungsbogen:** `cold` öffnet EINE Frage (offene Schleife, nicht im ersten Satz auflösen) → `stakes` macht sie groß → `back` nennt den Mythos nur als Behauptung (*„Some said: aliens.“*) ⚙ → *But* die echte Spur (eine Person, ein Fund, eine Zahl) → *So* was wir wirklich wissen → `why` schließt die Schleife und greift den ersten Satz auf ⚙. Der Mythos wird nie bestätigt, die Auflösung ist belegte Forschung. **Offenes Ende erlaubt (Chris 26.11.2026):** Manche Rätsel bleiben ein Mysterium – dann sagt `why` ehrlich, was man weiß und was nicht, und hält die Spannung (kein erfundenes „gelöst“, keine Alien-Bestätigung) |

Bausteine: `fx2.camera/cam_path/stamp/light_look`, `stand.shadowed/you_marker/dashed/stamp_box/payoff_cam`, `race.Race`, `doku.DokuEpisode/Shot/Meter/compare/paper_card` (Untertitel brechen automatisch um, max. 860 px breit – nie über den Rand oder unter die Instagram-Buttons, Chris 26.11.2026) (paper_card = Papier-Karte mit Marker, nur gemeinfreie Zeitungen vor 1930 oder neutrale Studien-Karte mit echtem Titel; Bilder laden: `tools/wikimedia.py`, nur Standardbreiten 500/960/1280/1920 px).


**Stimme (26.11.2026):** Standard `pocket:alba`. Letzte Caption-Zeile immer `Voice: Kyutai Pocket TTS (alba), CC BY 4.0` (Lizenz).

**Karten (27.11.2026):** `shared/maps.py` – Satelliten-Zoom und Routen als Zwischenschnitt (`MapInsert`). Bilder NUR EOX Sentinel-2 cloudless 2016/2017 (CC BY 4.0, Credit `maps.CREDIT`); 2018+ ist CC BY-NC-SA → verboten. Kein Google Maps (Nutzungsbedingungen).

**Vox-Standards (28.11.2026):** (1) Grafiken (Tags, Zähler, Karten, Stempel, Einblendungen auf der Wand) laufen mit 12 fps (`doku.gfx_t`), Bilder/Kamera/Untertitel mit 30 fps. (2) Bewegter Hintergrund: driftende Staubpartikel + atmendes Streiflicht (`doku.dust`) unter allen Doku-/Wand-Bildern – nichts wirkt eingefroren. (3) Musik als Struktur: vor jedem Schlüsselsatz fällt der Teppich 0,45 s fast weg (Stille vor der Pointe), mit „But“ und „Then“ wechselt die Akkordfolge + Glocken-Motiv (neues Kapitel hörbar). Außerdem: Lösung nie in den ersten 10 s; Orte immer mit Karte; für das Hören schreiben (ein Gedanke pro Satz).
(4) Hook-Regel: die ersten 3 s zeigen Bewegung + eine offene Frage/ein Rätsel, nie die Antwort; der Schlüsselsatz mit der Auflösung (Beat `today`/`reveal`) liegt nie in den ersten 10 s (rulecheck). (5) Eine echte Stimme pro Folge: mindestens ein echtes Dokument mit Originalwortlaut – Zeitungsausschnitt, Buch-/Studientitel, Zitat-Karte – und wo es gemeinfreien Originalton gibt (Wachswalzen/Schellack vor 1930, Internet Archive), 1–2 s davon (rulecheck: Doku/Wand/Rätsel brauchen `paper_card` oder einen Zeitungs-/Dokument-Einschnitt).

## Experten-Review 28.11.2026 (Story · Visual · Growth · Fact-Check, 2 Runden, Chris OK)
⚙ = rulecheck X1–X8, ab No. 183 FAIL, ältere Folgen als WARN.
- ⚙ X1 Claims-Ledger: jede Zahl im Sprechtext hat in script.json `claims` einen Eintrag (beat, say, src, url, accessed). Caveat-Zahlen (z. B. 4-t-Replik) nie streichen.
- ⚙ X2 Vorbehalt mitsprechen: hat die Caption einen Vorbehalt, sagt die Stimme ihn auch (max ~6 Wörter: „for now“, „not every expert agrees“, „claims“).
- ⚙ X3 Auflösung nie auf der Titelkarte; `why` wiederholt ≤ 40 % von cold/today und endet mit Wende/Ironie (skeptischer Schlusssatz = Handschrift).
- ⚙ X4 ≤ 9 Beats pro 60 s. Ziel: Daten 30–40 s, Doku ~40 s (max 50). Pausen nur an Beat-Grenzen, Fragmente verbinden.
- ⚙ X5 Caption: Bonus-Fakt (nicht im Reel) + echte Wahl „A) … B) … C) … 👇“ statt Skript-Kopie.
- ⚙ X6 Doku: stakes-Beat spricht „you“ an. „You + Zahl“ in Sekunde 0 nur für Daten-Formate.
- ⚙ X7 Thema Claude/Anthropic oder < 90 Tage alt: Disclosure in Caption + Credit-Zeile on screen, CLAIM-Stempel (roter Kicker), unabhängige Quelle, Re-Check 24 h vor Post.
- ⚙ X8 Lizenz: nur PD / CC0 / CC BY, nie „no known restrictions“ ungeprüft.
- Frame 0: `title_card` = Roboto Black ~150 px Caps, Keyword gold, kein Serif-Balken, y ≈ 720, als Frage/Hook.
- Zahlen nur solange gesprochen (≤ 6 s, `Meter(off=[…])`), nie auf Gesichtern; Zähler nie durch falsche Zwischenwerte (`from=0`).
- ILLUSTRATIVE/CLAIM-Tags bleiben stehen, solange das Material zu sehen ist; ab Frame 0.
- Ein Kicker pro Szene, lesbarer Text ≥ 34 px, Safe Area x 60–940, Untertitel-Zone frei.
- Bildwechsel / sichtbare Bewegung alle 3–4 s.
- Untertitel: Umbruch an Sinngrenzen, max 2 Zeilen.
- Mix (Growth): 50 % you-Daten (Geld/Beziehung), 20 % Klischee/Rätsel, 20 % Doku < 45 s, 10 % News (nur mit Re-Check).
- ⚙ X9 (29.11.2026, Chris): Nie mit einem Datum anfangen („Paris, 1838.“, „February, 1876.“). Der erste gesprochene Satz ist das Seltsamste an der Geschichte; Ort und Jahr stehen nur im Kicker der Titelkarte. Gilt für alle Folgen (FAIL).
- M (29.11.2026, Chris): Mythos nie als „Some said: X.“ – als Reaktion erzählen: wer glaubte es, wie stark, was es auslöste (Eltern sicher: Fluch; Bestseller; Zeitungen). Immer als Behauptung.
- ⚙ V6 Abwechslung (29.11.2026, Chris): pro Doku ≥ 5 Medienarten aus Foto · Karte · Film · Dokument · Zeichnung · Grafik, davon immer eine Zeichnung (`Shot("x@sketch")` = Foto als Tusche-/Bleistiftzeichnung). Symbolbilder (z. B. Hexen-Holzschnitt) sind willkommen, als ILLUSTRATIVE markiert.
- ⚙ V7 Zahlen sichtbar machen: Jahre/Zeitspannen als `year_strip` (Zeitleiste läuft mit), Mengen als `glass_grid`-artige Bildmengen (2 Gläser → 730 → 23.360), nicht nur sprechen. ≥ 3 Zahlen-Visuals pro Doku.
- Mehr Details: zu jedem Beat ein konkretes Bild-Detail (Gegenstand, Ort, Zahl), nicht nur Stimmungsbilder.

## Visuelle Debatte 30.11.2026 (4 Experten, 4 Runden, Chris OK) – siehe review2/debate/final_consensus.md
- Hook: echtes Foto vollflächig (bzw. Animation), Hook-Text Roboto Condensed 120 px, max 2 Zeilen, y≈960. Kein roter Ring mehr (Chris 08.12.2026).
- ~~„The Pin“ (`doku.Pin`)~~ **abgeschafft (Chris 08.12.2026: „Den roten Kreis nicht als Signatur lassen. Einfach entfernen und besser erklären“).** Kein roter Ring/Punkt mehr als Serien-Signatur. Die Auflösung wird im Bild selbst erklärt (Beschriftung, Bewegung zur Antwort, klarer Schlusssatz), nicht mit einem Kreis markiert. Kein Rücksprung (Regel 9). Schlussbild ≥ 25 % weiter als Frame 0.
- Untertitel: kein Balken; 84 px, 3 px Kontur + Schatten; Zone y 1290–1480, x 60–900; Kasten nur bei unruhigem Hintergrund (Luma-Std > 0,18), pro Zeile entschieden.
- ⚙ T1–T3: pro Bild ≤ 6 s am Stück (Schlussbild ausgenommen), ≤ 2 Einsätze, ≤ 25 % Laufzeit (Zeichnung „x@sketch/@lines“ = eigenes Bild). Ab No. 183 Pflicht.
- Keine dunklen Kästen: Grafiken mit weichem Verlauf (`soft_scrim`) direkt aufs Bild. Kicker ≥ 34 px.
- Unterbrechung: harter Schnitt auf dem Wort + Stempel ≤ 1/10 s; 6-Frame-Abblende nur bei But/So, max 2.
- Neue Grafik-Typen (nächste Folgen): Maßstabs-Geist, Lebenslinie, Einheiten-Raster mit „den wenigen“, Drift-Route, bemaßtes Foto. Bewegte Auflösung als SCHEMATIC.

## Reichweite 30.11.2026 (Chris OK)
- Mix: ~60 % „Wo stehst du / ist das normal?“ (Geld, Beziehung, Moral), Doku höchstens ~1×/Tag, Ziel 1–2×/Woche, ≤ 45 s, immer mit „you“.
- 2 Posts pro Tag (12:30, 18:30) statt 4.
- Cover: Folgennummer klein im Kopf; groß Frage + Antwort-Köder (`cover=dict(bait=[…])`), wie „ONLY 42% SAY YES“. TikTok: eigenes Cover (njNNN.jpg) beim Upload wählen.

### X10b · Freigabe durch Chris (04.12.2026)
Bleibt der Prüf-Agent nach mehreren Runden unter 4/5, kann Chris den Einstieg selbst freigeben: `hook_review.json` behält die echte Wertung und bekommt `"chris_ok": true`. Nur mit ausdrücklichem OK von Chris im Chat.

### Stil-Mix (Chris 04.12.2026: „gerne öfter die neuen Styles anwenden“)
Neben dem Standard-Look (Punkte, Bahnen, Karten, Archiv) regelmäßig die neuen Stile einsetzen, mindestens jede dritte Folge:
A isometrische Mini-Stadt · B Terminal/Glitch · C Blueprint · D Physik-Partikel · E Geldfluss (Sankey) · F Kalender-Kacheln ·
G echtes 3D (Blender, `ep190_blackout/city3d.py` als Vorlage; kurze Szenen, ~15 s Rechenzeit pro Bild) · H Nur-Typo · I handgezeichnet.
Zuordnung: Technik/Ausfall → A/B/G · „Wie funktioniert …“ → C · Geld/Zeit → D/E/F · Zitate/Aussagen → H.
3D im Einstieg: Szene mit `EP.bg[...] = "dark"` und Bild vorher in der Helligkeit umkehren (siehe ep190), sonst heller Rand.
Dunkle Stile (Terminal, Nacht-3D) sind von Regel 16 ausgenommen: in render.py `STYLE = "terminal"` bzw. `"night3d"` setzen (rulecheck erkennt das).

### Einplanen ohne Rückfrage (Chris 04.12.2026)
Fertige Folgen mit verify PASS + rules PASS direkt in den nächsten freien Slot einplanen (pub.sh) und Posting-Liste aktualisieren, ohne vorher zu fragen. Chris danach nur informieren (Termin nennen).

### 3D-Stil (G) über three.js (06.12.2026)
Für echtes 3D bevorzugt three.js statt Blender: Vorlage `ep192_phone/three/` (index.html mit `renderAt(t)`, `shoot.py all|range a b`, ca. 0,3 s pro Frame bei 1080×710). Zeiten kommen aus `cues.py` → `three/cues.json`; nach jedem TTS/Build die Cues prüfen und Frames neu rendern. Erde: NASA Blue Marble / Black Marble (gemeinfrei). Bilder werden im dunklen Stil helligkeits-vorinvertiert eingefügt. Verkehrswege unterscheidbar zeigen: Luft = hoher Bogen + Flugzeug, Land = Linie am Boden + Lkw, See = gepunktete Spur + Schiff.

### Animierte Doku (dokulong ohne Archivbilder, 08.12.2026 – Chris: „eher wieder animiert … Erzählfluss im Vordergrund“)
Vorlage `ep196_dreamads/`: eine durchgehende three.js-Szene (`three/index.html`, 720×1280, hochskaliert) statt Gemälden. `render.py` nutzt `AnimEpisode(DokuEpisode)`: jeder Kamera-Aufbau ist ein „Bild“ (Name aus `cues.SHOTS`, T1–T3 gelten), `name@sketch` zeigt die Szene als Bleistiftzeichnung (V6), Karten/Dokumentkarten/Zahlen-Grafiken wie gewohnt als Overlay. Ein Objekt trägt die ganze Folge (dort: der Schläfer aus Licht + Traumblase). Partikel-Bilder sind groß: `cute.CRF = 27` hält die Datei unter 95 MiB.

### Pointe verständlich (Chris 08.12.2026)
Der letzte Satz muss ohne Vorwissen verständlich sein: kein unklares „it“/„they“, die Folge für dich ausdrücklich sagen (z. B. „it sends your brain data to the company … someone may read your dream before you even wake up“) und im Bild zeigen, nicht nur andeuten.

### Erfolgsmuster No. 201 „Curves of life“ (Chris 21.12.2026: „das bisher erfolgreichste Video überhaupt“)
Was dort funktioniert hat, gilt als Vorlage für Lebens- und Beziehungsthemen (`ep201_lifecurves/`):
- **Thema = Lebensentscheidung im Vergleich:** Optionen, die jede:r selbst wählt (Kinder/keine Kinder, Paar/Single), über mehrere Achsen (Glück, Geld, Gesundheit). Viele kurze, gut belegte Befunde statt einer einzelnen Studie.
- **Ein „YOU“-Element trägt den Film:** ein Licht mit rotem Schild „YOU“ auf der Kurve, vom ersten Bild bis zur Pointe. Am Ende zeichnet es seine eigene Kurve.
- **Ein Diagramm als Bühne:** dieselben Achsen (Alter → Wert) durch alle Kapitel; die Kurven verwandeln sich, statt dass die Szene wechselt. Alles als „SCHEMATIC“ beschriftet.
- **Hook = Umbruch, den man sofort sieht:** „If you're young, your happiness curve just flipped“. Das Kippen ist in Sekunde 1–2 im Bild, erst danach kommt die alte Erklärung (Rückblende). Die Grafik sitzt über der Einstiegsschrift.
- **Ein Mythos-Twist in der zweiten Hälfte:** eine bekannte Schlagzeile, die widerlegt wird (dort: falsch gelesene Umfragefrage, Stempel „MISREAD“).
- **Pointe ohne Gewinner:** keine Lebensform gewinnt auf allen Kurven, entscheidend ist das Wie, mit Ankreuz-Boxen im Bild.
- **Caption endet mit A/B/C/D-Frage** („Which curve would you bet on?“).
- Hook-Prüfung brauchte 5 Runden: früh prüfen und das Bild umbauen, nicht nur den Text.

### Externe Ideen (ab 22.12.2026)
Vor jeder neuen Folge `IDEEN_EXTERN.md` lesen: ein täglicher Recherche-Task sammelt dort, was andere mit Claude bauen (Animation, Datenvisualisierung, Video-Techniken). Pro Woche mindestens eine Technik daraus ausprobieren.
