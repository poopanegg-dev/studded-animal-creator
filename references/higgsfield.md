# Phase 3: Image to 3D mit Higgsfield und Meshy

Stand 30.12.2026. Modelle und Parameter vor jedem Auftrag live prüfen.

## Modelle
| Zweck | ID | Eingabe |
|---|---|---|
| Multiview (bevorzugt, Meshy 7.1) | `meshy_v7_1_multi_image_to_3d` | 1-4 Bilder, Rolle `image_references` |
| Multiview (älter, Ausweichlösung) | `multi_image_to_3d` | 1-4 Bilder, Rolle `image` |
| Einzelbild | `meshy_v7_1_image_to_3d` | nur die 3/4-Frontansicht, Rolle `image_references` |

Multiview nimmt höchstens 4 Bilder: **Front, Rück, links, rechts**. Die 3/4-Ansicht bleibt zum Vergleichen.

## Einstellungen
`should_texture=true`, `enable_pbr=false`, `topology=triangle`, `should_remesh=true`, `target_polycount=12000`, `symmetry_mode=on` (bei absichtlich ungleichen Tieren `off`), `enable_rigging=false`, `enable_animation=false`, eine Variante. Der Entwickler bekam ein sehr dichtes Rohmodell (1,68 Mio. Dreiecke) und reduzierte erst in Blender. Verliert das Ergebnis mit 12.000 Form, beim nächsten freigegebenen Auftrag höher ansetzen, denn `prepare.py` reduziert selbst.

## Wege, in dieser Reihenfolge
1. **Higgsfield-Connector in Claude**. Werkzeuge mit ToolSearch "higgsfield" laden:
   - `models_explore` (action `get`): Modell und Parameter prüfen
   - `media_upload`, Datei hochladen, `media_confirm`: ergibt die `media_id` je Ansicht
   - `estimate_3d_cost` / `estimate_image_cost`: genauer Preis, startet nichts. Für 3D müssen die Bilder schon hochgeladen sein.
   - `balance`: Guthaben
   - `generate_3d` / `generate_image`: **erst nach dem Ja**, mit exakt den geschätzten Parametern. Bei Zeitüberschreitung nicht neu senden, erst den Auftrag prüfen.
   Fehlt der Connector: Einstellungen > Connectors, `https://mcp.higgsfield.ai/mcp`, der Nutzer meldet sich selbst an.
2. **Higgsfield-CLI** (`npm install -g @higgsfield/cli`, nur nach Zustimmung). `higgsfield auth login` macht der Nutzer. Dann `higgsfield model get multi_image_to_3d`, `higgsfield generate cost --help`, `higgsfield account --help`. Die Kostenabfrage ist nur für Workflows dokumentiert, für 3D erst prüfen.
   `higgsfield generate create multi_image_to_3d --image front.png --image back.png --image left.png --image right.png --should_texture true ... --wait`
3. **Higgsfield-Erweiterung in Blender, vom Nutzer bedient:** 3D-Modus mit mehreren Bildern, der Preis steht im Generate-Knopf. Nutzer nennt den Preis oder klickt selbst. Danach das Modell als GLB speichern.
4. Higgsfield im Browser oder in Codex, GLB in den Projektordner legen.

**Nicht benutzen:** `fnf_image_to_3d`, `fnf_generate_3d` und `fnf_generate_image` der Blender-Brücke (`bridge.higgsfield.ai/mcp`). Sie senden den Auftrag sofort ab und nennen die Credits erst danach, und `fnf_image_to_3d` nimmt nur ein Bild. Auch `mcp__blender__generate_3d` nicht als Ersatz nehmen, das läuft über ein anderes Konto.

## Freigabe einholen
Zeig: Modell-ID, die Eingabebilder, Einstellungen, 1 Variante, **genaue Credits**, aktuelles Guthaben. Dann warten. Schlägt ein Auftrag fehl oder gefällt nicht, ist ein neuer Versuch eine neue Freigabe.

Rohdatei unverändert als `<Name>_raw.glb` ablegen.
