# Phase 4: Blender

`S` ist der Ordner `scripts` dieses Skills. Alle Aufrufe über `bl.py` (Grund: Regel 3). Eine geöffnete Blender-Sitzung des Nutzers nicht verändern, außer er bittet darum.

## Reihenfolge des Entwicklers
Merge by Distance > Decimate > flach neu bemalen > Fehler von Hand > halbieren und spiegeln > Degenerate Dissolve und Delete Loose > Rig > Idle.

1. **Vorbereiten**
   `python S/bl.py prepare.py --input X_raw.glb --out X_A.blend --name X --tris 9000 --palette "#..,#.."`
   Das Tier muss nach -Y schauen, sonst `--turn 90/180/270`. Die Farben kommen aus der Meshy-Textur und werden auf die Palette gerundet.
2. **Ansehen**
   `python S/bl.py audit.py --blend X_A.blend --stage mesh --views bilder/X_A`
   Mit dem Blatt vergleichen: Umriss je Ansicht, Anzahl der Merkmale, Beinstellung, Schnauze, Farbgrenzen.
3. **Von Hand korrigieren** (als `X_A2.blend` speichern): Farben einzelner Flächen, verschmolzene Beine oder Schweife trennen, eingefallene Stellen, Merkmal nachformen. Nur die Seite bearbeiten, die beim Spiegeln bleibt. Augen: entweder saubere Vertex-Color-Flächen oder eigenes Mesh `Eyes` mit 512er Textur und eigenem Material.
   **Kleine Teile nicht nur reduzieren, sondern neu bauen** (sauber und leicht): Pfoten, Krallen, Bänder, Steine, Hörner, Zähne, Krone, Mähnenspitzen, Flügel als geschlossene einfache Körper am gemessenen Platz. Köpfe und Körper behalten und mit `dissolve_limit` glätten. Dafür je Tier ein eigenes Blender-Skript schreiben, das jedes Teil aus Maßen baut und am Ende spiegelt. So wurden aus 10.672 Dreiecken 4.818, und es sah sauberer aus.
4. **Fertigstellen, vor dem Rig**
   `python S/bl.py finish.py --blend X_A2.blend --body X --out X_B.blend --keep +x`
   Behalte die besser gelungene Hälfte (`+x` oder `-x`). Ergebnis: 4 Studs hoch, Füße auf 0, weiche Schatten. Danach Schritt 2 wiederholen und dem Nutzer zeigen.
   Eine asymmetrische Textur auf `Eyes` nach dem Spiegeln prüfen.

## Rig: 17-25 Bones, eine Armature `Rig`
| Bauart | Bones |
|---|---|
| Vierbeiner (23) | Root, Hips, Spine, Chest, Neck, Head, Ear L/R, je Vorderbein UpperArm-Forearm-PawF, je Hinterbein Thigh-Shin-PawB, Tail1-3 |
| Flaches Tier (17) | Hips, Chest, Head, vier Beine je 3, Tail1-2 |
| Aufrecht (20) | Hips, Chest, Neck, Head, Jaw, Arme je 3, Beine je 3, Zubehör (Cape1-2, Chain) |
| Viele Schweife (20) | Beine zusammenfassen, dafür je Schweif ein Bone |
| Schwebend (20) | Body, Chest, Head, Jaw, Crown, Arme je 3, je Ast ein Bone, Tail1-3 |

- Bones dort sparen, wo sich nichts bewegt. Namen mit `_L`/`_R`.
- Höchstens 4 Einflüsse je Vertex, normalisiert. Harte Teile (Krone, Zähne, Augen, Krallen) zu 100 % auf einen Bone. Der Pack nutzt an Gelenken 2-3.
- Jeden Bone einmal um 30 Grad drehen und auf Risse und mitgezogene Flächen schauen.

## Idle: 8-12 s, 30 fps, Action `Idle`, Start bei Frame 0
Gemessene größte Ausschläge im Pack:

| Teil | Drehung |
|---|---|
| Hips / Chest | 2-7 / 3-5 Grad, dazu höchstens 0,14 Studs Bewegung |
| Kopf | 9-20 Grad |
| Kiefer beim Brüllen | 20-24 Grad |
| Ohren | 10-33 Grad |
| Schweif, von Ansatz zu Spitze | 12-31 bis 32-46 Grad |
| schwebendes Wesen | Körper 11 Grad und 0,44 Studs, Äste bis 55, Schweifspitze 64 |

- Nur Drehungen, Verschiebung nur am Körper und an nachgeführten Füßen, keine Skalierung.
- Grundschicht aus Sinuswellen mit **ganzzahligen** Durchläufen je Loop. Folgeteile zeitversetzt, Spitze am spätesten.
- Eine tiertypische Aktion, oft nach der Mitte: brüllen, Pfote heben, Ohren zucken, Schwanz schlagen. Links und rechts nicht gleichzeitig.
- Standfüße rutschen nicht: Beine gegen die Hüftbewegung ausgleichen.
- Erstes und letztes Frame sind gleich, auch die Geschwindigkeit passt.

## Abschluss
`python S/bl.py audit.py --blend X.blend --views bilder/X` ohne FAIL, dann
`python S/bl.py export_fbx.py --blend X.blend --out X.fbx`. Die Einstellungen sind auf Roblox abgestimmt, nicht ändern. Das Skript liest die FBX wieder ein und vergleicht.

## Vor dem Export: Flächenrichtung
`python bl.py fix_normals.py --blend X.blend` meldet Teile, deren Flächen nach innen zeigen, mit `--out Y.blend` dreht es sie um. `INWARD` muss überall 0 sein. Danach das Bild mit `culling_bild.py --blend X.blend ABSOLUTER_PFAD/vorsatz` ansehen (zeigt nur Vorderseiten wie Roblox, Kamera im Skript auf die Köpfe richten): Die Zahl allein kann falsch liegen. Blender zeigt beide Seiten, Roblox nur die Vorderseite: Augenplatten verschwanden dort halb, obwohl Blender und audit.py in Ordnung waren. Schon importiert? `MeshPart.DoubleSided = true` behebt es ohne neuen Upload. In Studio jedes Auge jedes Kopfs von beiden Seiten nah ansehen.
