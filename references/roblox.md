# Phase 5: Roblox Studio

1. **Baseplate wählen.** Mit `list_roblox_studios` das Fenster suchen und mit `execute_luau` prüfen: `game.PlaceId == 0`, `workspace.Baseplate` vorhanden. Nie in der Spieldatei. Fehlt eine Baseplate, den Nutzer eine neue öffnen lassen.
2. **Import durch den Nutzer** (ein Upload über Open Cloud legt dauerhafte Assets an und braucht ein eigenes Ja): `X.fbx` in Studio ziehen, Scale Unit **Stud**, **Import Only As Model** an, **Ignore Vertex Colors** aus, Import.
   - Will der Nutzer nicht selbst importieren: computer-use, Knopf **Importieren** in der Leiste Start (braucht volle Steuerung), Pfad ins Feld Dateiname. **Auch mit „Auf Roblox hochladen“ aus bekommen die Meshes `rbxassetid`-Nummern**, sie landen also bei Roblox. Das vorher sagen.
3. **Einrichten:** [../scripts/setup_studio.luau](../scripts/setup_studio.luau) mit den Konstanten ausführen.
   - Körper: weiß, Plastic, MaterialVariant, keine TextureID (sie würde die Studs verdecken).
   - Studs: Basis Plastic, Normal Map, `StudsPerTile = Höhe × 0,11 / 4` (0,11 bei 4 Studs). Das ergibt rund 70 Reihen auf die Tierhöhe. Die Normal Map zeichnet `python scripts/stud_normal.py Stud_normal.png` (2x2 Studs je Kachel). Der Nutzer lädt sie bei Roblox hoch, die ID kommt in `NORMAL`.
   - Augen SmoothPlastic, leuchtende Teile Neon über das Attribut `Glow = true`. Beide ohne Variante. Leuchtende Teile müssen dafür schon in Blender ein eigenes Mesh sein.
4. **Größe** nur mit `Model:ScaleTo`, danach `StudsPerTile` neu ausrechnen. Tiere anderer Höhe brauchen eine eigene Variante.
   **Nur `RootPart` verankern** und jedes MeshPart daran schweißen (macht das Skript). Sonst bewegen sich die Knochen, aber nicht die Haut.
5. **Idle zuerst ohne Upload testen:** `KeyframeSequenceProvider:RegisterKeyframeSequence` gibt eine nur in Studio gültige ID. Die Sequenz liegt unter `ServerStorage.RBX_ANIMSAVES`.
   **Veröffentlichen:** Die `KeyframeSequence` liegt meist unter `AnimSaves`. Zum Abspielen im Spiel muss sie veröffentlicht werden (Nutzer oder nach Ja). Danach ein Script ins Modell, das die Animation über den `Animator` im `AnimationController` lädt, `Looped = true` setzt und abspielt.
6. **Prüfen:** Bilder von vorn, Seite, hinten und Kopf. Farben wie in Blender, Studs auf dem Körper, keine auf Augen und Leuchtteilen, Augen-Textur da, Füße am Boden, Loop ohne Sprung. Die Bewegung **im Bild** prüfen: Animation auf dem Server anhalten, zwei Zeitpunkte aufnehmen, Posen vergleichen. Knochenwerte allein beweisen nichts. Nach Play einige Sekunden warten, vorher fehlen Studs und Schatten.
