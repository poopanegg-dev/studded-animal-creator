-- Edit mode, separate baseplate only. Set the constants, then run with execute_luau. Uploads nothing.
local MODEL, BODY, VARIANT, NORMAL, HEIGHT = "Fire_Fox", "Fire_Fox", "Animal Studs", "rbxassetid://PUT_ID_HERE", nil
assert(game.PlaceId == 0 and workspace:FindFirstChild("Baseplate"), "STOP: not a separate unpublished baseplate")
assert(not NORMAL:find("PUT_ID"), "STOP: set the normal map id")
local model = assert(workspace:FindFirstChild(MODEL), "model not found")
local MS = game:GetService("MaterialService")
local v = MS:FindFirstChild(VARIANT)
if not v then
	v = Instance.new("MaterialVariant")
	v.Name, v.BaseMaterial, v.NormalMap = VARIANT, Enum.Material.Plastic, NORMAL
	v.Parent = MS
end
-- Stud size as in the video: about 70 rows over the height. The map holds 2x2 studs per tile.
-- One variant is one size: use a separate VARIANT for an animal of another height.
local height = HEIGHT or model:GetExtentsSize().Y
v.StudsPerTile = height * 0.11 / 4
local report, bones = {}, 0
local root = assert(model:FindFirstChild("RootPart"), "RootPart with the bones not found")
root.Anchored, model.PrimaryPart = true, root
for _, d in model:GetDescendants() do
	if d:IsA("Bone") then bones += 1 end
	if d:IsA("MeshPart") then
		-- Anchor only the root: a mesh that is anchored itself, or not joined to the root, stays stiff while the bones move.
		d.Color, d.Anchored, d.CanCollide, d.Massless = Color3.new(1, 1, 1), false, false, true
		if not d:FindFirstChild("RootWeld") then
			local w = Instance.new("WeldConstraint")
			w.Name, w.Part0, w.Part1, w.Parent = "RootWeld", root, d, d
		end
		if d.Name == BODY then
			assert(d.TextureID == "", "body has a TextureID, it would hide the studs")
			d.Material, d.MaterialVariant = Enum.Material.Plastic, VARIANT
		else -- eyes and glowing parts: never studs
			d.Material, d.MaterialVariant = d:GetAttribute("Glow") and Enum.Material.Neon or Enum.Material.SmoothPlastic, ""
		end
		table.insert(report, { d.Name, tostring(d.Material), d.MaterialVariant, d.TextureID, tostring(d.Size), d.HasSkinnedMesh })
	end
end
local c = model:FindFirstChildOfClass("AnimationController") or Instance.new("AnimationController", model)
if not c:FindFirstChildOfClass("Animator") then Instance.new("Animator", c) end
if HEIGHT then model:ScaleTo(model:GetScale() * HEIGHT / model:GetExtentsSize().Y) end
game:GetService("ChangeHistoryService"):SetWaypoint("Studded animal setup")
return { parts = report, bones = bones, idle = model:FindFirstChildWhichIsA("KeyframeSequence", true) ~= nil, studsPerTile = v.StudsPerTile }
