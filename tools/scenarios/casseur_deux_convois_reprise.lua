-- 14/12 (passe casseur) : le convoi d'Anapa effacait celui de Sochi (meme nom "sochi convoie#001").
-- Sochi puis Anapa blanchies a 5 min d'ecart : les deux reprises copient "sochi convoie".
return { description = "reprise : deux convois de reprise en meme temps", scores = { Dex = { points = 0 } }, steps = {
  { t = 5, spawn = { player = "Dex", slot = "Apache Sukhumi" } },
  { t = 10, lua = function(F, env) env.BaseFallen("Sochi") end },
  { t = 200, lua = function(F, env) env.BaseFallen("Anapa") end },
  { t = 315, check = { message = { player = "Dex", has = "part reprendre Sochi" } } },
  { t = 505, check = { message = { player = "Dex", has = "part reprendre Anapa" },
      ok = function(F) local n, s = 0, {} for name, g in pairs(F.groups) do if name:find("^sochi convoie#") and g:isExist() then n = n + 1 s[#s+1] = name end end
        return n == 2, "convois de reprise en vie : " .. n .. " (" .. table.concat(s, ", ") .. ")" end } },
} }
