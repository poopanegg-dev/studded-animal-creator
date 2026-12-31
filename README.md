# Studded Animal Creator

Ein Skill für Claude: Er führt dich Schritt für Schritt von der Idee bis zum fertigen Low-Poly-Tier mit Studs in Roblox Studio.

*English: A skill for Claude that takes you from an idea to a finished low poly studded animal in Roblox Studio. The instructions are in German, but Claude understands them and answers in your language.*

## Installieren
1. Oben auf den grünen Knopf **Code** klicken, dann **Download ZIP**.
2. ZIP entpacken und den Ordner in `studded-animal-creator` umbenennen (ohne `-main`).
3. Den Ordner nach `C:\Users\DEIN_NAME\.claude\skills\` legen (Mac: `~/.claude/skills/`). Darin muss direkt die Datei `SKILL.md` liegen.
4. In Claude Code einen neuen Chat starten.

Am einfachsten: Schick Claude Code den Link zu dieser Seite und schreib "Installier mir diesen Skill".

Der Skill braucht Claude Code, weil Claude damit Blender und Roblox Studio auf deinem Computer steuert.

## Das brauchst du
- Blender (gebaut und getestet unter Windows mit Blender 5)
- Roblox Studio, am besten mit verbundenem Roblox Studio MCP
- Python mit Pillow und numpy (`pip install pillow numpy`)
- Higgsfield oder Meshy für das 3D-Rohmodell. **Das kostet Credits auf deinem eigenen Konto.** Claude soll dir vorher den Preis zeigen und auf dein Ja warten.
- Ein Bildprogramm wie ChatGPT für das Referenzblatt

## Loslegen
Schreib zum Beispiel: "Mach mir einen Feuerfuchs als Studded Animal."

## Gut zu wissen
- Saubere Pfoten, Augen und Krallen brauchen meistens Nacharbeit in Blender. Der Skill leitet Claude dabei an, auf Knopfdruck geht das nicht.
- Der Ablauf ist angelehnt an "Studded Animals · Free Pack 01". Die Dateien aus dem Pack sind hier nicht enthalten.
- Kein offizielles Produkt von Roblox, Anthropic, Higgsfield oder Meshy. Skripte vor dem Benutzen gern selbst durchlesen.
