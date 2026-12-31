# Phase 1: Stil, gemessen an fünf Beispieltieren

Gemessen an "Studded Animals · Free Pack 01". Die Bilder und Modelle daraus liegen nicht bei.

| Tier | Dreiecke | Bones | Idle | Größe B x T x H (Blender) | Augen |
|---|---|---|---|---|---|
| Gorilla King | 4.995 | 20 | 12 s | 5,8 x 4,8 x 4 | eigenes Mesh, 16 Dreiecke |
| Kitsune | 8.865 | 20 | 10 s | 5,7 x 6,9 x 3,9 | Vertex Colors |
| Magma Smilodon | 3.945 | 23 | 8 s | 2,8 x 7,0 x 4 | eigenes Mesh, 12 Dreiecke |
| Venom Platypus | 4.994 | 17 | 10 s | 6,4 x 13,7 x 4 | eigenes Mesh, 74 Dreiecke |
| Verdant Wraith | 11.912 | 20 | 10 s | 4,8 x 3,6 x 4,2 | Vertex Colors |

## Geometrie
- Ein zusammenhängendes, trianguliertes Körper-Mesh, optional ein Mesh `Eyes`. Alle fünf sind zu 100 % spiegelsymmetrisch, 0 bis 71 offene oder mehrfach belegte Kanten am Körper.
- Dreiecksziel: kompakter Vierbeiner 4.000-5.000, viele Einzelformen (Schweife) um 9.000, verdrehte Äste und Blätter bis 12.000.
- Dreiecke gehen in Kopf, Pfoten und Merkmal. Der Rumpf bleibt grob (Kitsune: das mittlere Fünftel der Länge hat nur 262 von 8.865).

## Silhouette
- Großer Kopf, breite Brust, dicke Gliedmaßen, große Pfoten und Krallen.
- **Ein** übergroßes Merkmal, das man als schwarzen Umriss erkennt: Krone mit Umhang, neun Schweife, Säbelzähne, Keulenschwanz, Geweih.
- Lücken zwischen Beinen, Schweifen und Körper frei lassen. Keine dünnen oder losen Teile.

## Farbe
- 6 klare Farben, bei sehr bunten Wesen bis 9 im Blatt (im Video 11 beim Bemalen). Nachbarteile kontrastieren stark, eine Farbe je Körperteil.
- Attribut `Col`, FLOAT_COLOR, je Ecke (CORNER). Keine UVs und keine Textur am Körper.
- Weiche Schatten sind in die Vertex Colors gemalt (83-88 % der Flächen haben einen Verlauf). Das macht `finish.py --ao`.

## Gesicht
- Schmale, schräge Augen unter einer schweren Braue, dunkler Rand. Nie rund, nie niedlich.
- Eigenes Augen-Mesh: flache Schalen, 512x512-Textur, folgt dem Kopf-Bone.
- Zähne und Krallen sind Geometrie.

Vor Phase 2 kurz festhalten: Tier, Haltung, Merkmal, Palette mit HEX, Dreiecksziel, bewegte Teile.
