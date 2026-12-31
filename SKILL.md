---
name: studded-animal-creator
description: Erstellt Roblox-Tiere, Pets und Kreaturen im Low-Poly-Studded-Stil - vom Referenzblatt über Higgsfield/Meshy Image-to-3D, Blender-Bereinigung, Vertex Colors, Rig und Idle bis zum Studs-MaterialVariant in Roblox Studio. Use automatically whenever the user wants a new Roblox animal, pet, creature, boss or mount modelled, a reference sheet or image prompt for one, a Meshy/Higgsfield model cleaned up, rigged or animated, or an animal given the studded look (z. B. "mach mir ein neues Tier", "studded animal").
---

# Studded Animal Creator

Ablauf angelehnt an "Studded Animals · Free Pack 01", mit Higgsfield statt Meshy direkt.

## Feste Regeln

1. **Kosten:** Vor jeder kostenpflichtigen Generierung (Bild und 3D) Modell, Einstellungen, Anzahl und genaue Credits zeigen und auf ein Ja warten. Ein Ja gilt für genau einen Auftrag. Ist der Preis vorab nicht abrufbar, nichts starten.
2. **Nie das ganze Referenzblatt** als 3D-Eingabe. Nur einzelne, freigestellte Ansichten.
3. **Blender im Hintergrund nur über `scripts/bl.py`.** Ein normales `blender -b` löscht die Python-Pakete von Erweiterungen, die nicht in den gespeicherten Einstellungen aktiv sind (so passiert mit der Higgsfield-Erweiterung).
4. **Nur in einer separaten Baseplate testen**, nie in der Spieldatei. Uploads und Veröffentlichungen brauchen ein eigenes Ja.
5. Rohmodell und jede Stufe behalten. Die Skripte überschreiben nichts.
6. Studs nie modellieren oder ins Bild zeichnen. Sie kommen erst in Roblox dazu.

## Ablauf

Lies jeweils nur die Datei der aktuellen Phase.

| Phase | Ergebnis | Anleitung |
|---|---|---|
| 1 Stil | Körperbau, Palette, Merkmal, Dreiecksziel | [references/style.md](references/style.md) |
| 2 Referenz | Prompt, Blatt, einzelne Ansichten | [references/prompt.md](references/prompt.md) |
| 3 Image to 3D | Rohmodell als GLB | [references/higgsfield.md](references/higgsfield.md) |
| 4 Blender | bereinigt, bemalt, geriggt, Idle, FBX | [references/blender.md](references/blender.md) |
| 5 Roblox | Studs, Idle, Prüfung in der Baseplate | [references/roblox.md](references/roblox.md) |

Halte nach Phase 2 und nach dem Mesh in Phase 4 an und zeige die Bilder. Fehlt eine Integration, sag welche, und arbeite bis zu diesem Punkt.

## Fertig heißt

- `audit.py` ohne FAIL, `export_fbx.py` meldet `FBX OK`
- alle fünf Ansichten neben dem Referenzblatt angesehen, Abweichungen genannt
- in der Baseplate geprüft: Farben, Studs, Augen ohne Studs, Idle läuft ohne Sprung
- verbrauchte Credits und erzeugte Roblox-Assets genannt
