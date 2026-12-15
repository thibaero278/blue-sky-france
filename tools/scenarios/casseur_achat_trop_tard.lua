-- C-130 achete en route, le convoi reprend la base avant qu'il se pose : credits perdus, avec un message (choix de Thibaud du 14/12).
return { description = "reprise : achat en route, base reprise", scores = { Dex = { points = 100 } }, steps = {
  { t = 5, spawn = { player = "Dex", slot = "Apache Sukhumi" } },
  { t = 10, lua = function(F, env) env.BaseFallen("Sochi") end },
  { t = 315, menu = { player = "Dex", path = "MISSIONS > CAPTURE > Acheter C-130 IA (60 cr) > Sochi" } },
  { t = 320, lua = function(F) for n, u in pairs(F.units) do if n:find("^sochi convoie#") then u.x, u.z = -163474, 462236 end end end },
  { t = 340, check = { message = { player = "Dex", has = "Sochi est de nouveau russe" } } },
  { t = 400, lua = function(F) for n, u in pairs(F.units) do if n:find("^ACHAT CARGO") then
      u.x, u.z, u.air, u.y = -164474, 462236, false, 0 F.event("Land", { initiator = u, place = F.airbases["Sochi-Adler"] }) end end end },
  { t = 405, check = { stats = { Dex = { creditsSpent = 60 } }, message = { player = "Dex", has = "arrive trop tard, Sochi est de nouveau russe (credits perdus)" } } },
} }
