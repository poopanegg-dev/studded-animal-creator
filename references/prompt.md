# Phase 2: Referenzblatt

Schreib den Prompt auf Englisch, individuell für das Tier, und ersetze alles in `<...>`:

```
<Image 1 is a STYLE reference only: copy its chunky low poly look, facet size and sheet layout, not its animal or colors.>

Generate a professional 3D model reference sheet of ONE <legendary> low poly <animal>, seen from multiple angles. It is ONE single 3D model: every view shows the exact same object, only the camera turns.

SHEET: landscape 3:2, plain dark charcoal background, thin gold frame, title "<NAME>", subtitle "MODEL REFERENCE SHEET · LOW POLY", a small label UNDER each view, never on top of the creature.

LOW POLY (most important): a real low poly game model of about <5,000> triangles. Every surface is made of large, flat, clearly visible facets with straight, crisp edges. Each facet is ONE solid flat color. Rounded shapes are built from a few big flat planes. No smooth shading, no subdivision, no texture, no gradients, no studs, no fur strands, no glow, no particles, no scenery, no ground. Soft neutral lighting that keeps every facet readable.

CHUNKY AND DETAILED: heavy, exaggerated volumes, <oversized parts>. Details are built from geometry, never painted. Bold, readable silhouette.

LOOK: <mood>. NOT cute, NOT chibi, no smile.

ANATOMY (very important): <real proportions, body length to height, legs, spine, tail, what it must NOT look like>.

CREATURE:
- HEAD: <skull, muzzle, brow, ears, mouth, fangs>
- EYES: narrow, sharp, slanted <color> eyes with thick black outlines under a heavy brow.
- BODY: <chest, back, legs, paws, claws>
- <FEATURE> (most important part): <exact count, shape, thickness, direction, gaps>
- TAIL: <...>

BUILT FOR 3D: every part is thick, solid and attached to the body: no thin strands, no floating pieces, no holes. Clear empty gaps between legs, tail and body.

SYMMETRY AND POSE: perfect left/right mirror images. Head straight forward, mouth <slightly open if it should roar>. Neutral standing pose, legs side by side, no walking pose.

COLOR BLOCKING: every body part has its OWN clearly different color, big clean blocks. Follow this map exactly; it overrides any color word above.
COLORS, only these <six>: <name #HEX (where)>, ...

VIEWS: the exact same creature, pose, proportions and colors in every view. Same scale, no perspective distortion, whole creature visible with generous margins, nothing cropped, views never overlap.
- Top row, large: 3/4 FRONT VIEW, FRONT VIEW, BACK VIEW.
- Middle row, large: LEFT SIDE VIEW, RIGHT SIDE VIEW.
- Bottom row, small panels: HEAD CLOSE-UP, HEAD SIDE, <FEATURE>, COLOR PALETTE with the HEX codes.
```

Wichtige Merkmale zählbar formulieren ("EXACTLY 9 tails: 1 center, 4 each side"). Sagt der Prompt nichts zu einer Stelle, erfindet der Generator etwas.

## Bild erzeugen
Gut funktioniert ChatGPT. Entweder fügt der Nutzer den Prompt dort ein, oder ein Bildmodell in Higgsfield erzeugt es (Kostenregel gilt).

## Blatt prüfen
Gleiche Anzahl von Merkmalen in allen Ansichten, gleiche Farbflächen, links und rechts gespiegelt, nichts abgeschnitten, keine Studs. HEX-Beschriftung mit dem Prompt vergleichen, denn für Blender zählen die Werte aus dem Prompt.

## Einzelansichten
Benötigt: 3/4, Front, Rück, links, rechts, je ein Bild ohne Text und Rahmen.
- Am besten jede Ansicht einzeln und groß erzeugen lassen, mit dem Blatt als Referenz. Das kostet je Bild.
- Kostenlos: `python scripts/crop_views.py blatt.png ordner front=x0,y0,x1,y1 ...`. Auf einem 1536er Blatt ist eine Ansicht nur etwa 300-430 px groß, das kostet Details. Ergebnis immer ansehen.
