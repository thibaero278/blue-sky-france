-- 11/12 (demande de Weefe) : une base blanche est reprise par un convoi russe s'il arrive avant la capture.
-- Sochi : convoi arrive -> rouge. Gudauta : convoi detruit -> reste blanche, capturable.
local function coal(F, name) return F.airbases[name].coal end
-- couleur du cercle de la base sur la carte F10 (Sochi = 2e base de la campagne : id 91000 + 2)
local function circle(F, i)
    local m = F.marks[91000 + i]
    local c = m and m.color
    return c and (c[2] == 1 and "blanc" or c[1] == 1 and "rouge" or "bleu")
end
local function units(F, g)
    local out = {}
    for name, u in pairs(F.units) do if name:sub(1, #g) == g then out[#out + 1] = u end end
    return out
end

return {
    description = "reprise : convoi russe vers une base blanche (arrive = rouge, detruit = reste blanche)",
    scores = { Dex = { points = 0 } },
    steps = {
        { t = 5, spawn = { player = "Dex", slot = "Apache Sukhumi" } },
        { t = 6, check = { ok = function(F) return circle(F, 2) == "rouge" and circle(F, 5) == "rouge", "carte F10 au lancement : " .. tostring(circle(F, 2)) end } },
        -- 14/12 : getPoint() = bout de piste dans DCS ; le cercle se met au milieu de la piste la plus longue, sans nom
        { t = 10, lua = function(F, env)
            F.airbases["Sochi-Adler"].runways = { { length = 2200, position = { x = -165000, y = 0, z = 464000 } },
                                                  { length = 2900, position = { x = -164000, y = 0, z = 463500 } } }
            env.BaseFallen("Sochi")
        end },
        { t = 11, check = { ok = function(F) return circle(F, 2) == "blanc" and F.marks[91002].p.x == -164000 and F.marks[91002].p.z == 463500,
            "cercle pas blanc ou pas au milieu de la piste la plus longue" end } },
        { t = 300, check = { message = { player = "Dex", lacks = "reprendre Sochi" } } },
        { t = 311, check = { message = { player = "Dex", has = "un convoi russe part reprendre Sochi" },
                             ok = function(F) return #units(F, "sochi convoie#") > 0 and F.groups["sochi convoie#001"].task ~= nil,
                                 "convoi de reprise absent ou sans route" end } },
        { t = 320, check = { ok = function(F) return coal(F, "Sochi-Adler") == 0, "Sochi plus blanche avant l'arrivee" end } },
        -- le convoi arrive a 1 km de l'aerodrome
        { t = 400, lua = function(F) for _, u in ipairs(units(F, "sochi convoie#")) do u.x, u.z = -164474 + 1000, 462236 end end },
        { t = 421, check = { message = { player = "Dex", has = "Sochi est de nouveau russe (rouge)" },
                             ok = function(F, env) return coal(F, "Sochi-Adler") == 1 and env.BaseState.Sochi == nil and circle(F, 2) == "rouge", "Sochi pas rouge" end } },
        -- Gudauta : convoi detruit en route
        { t = 500, lua = function(F, env) env.BaseFallen("Gudauta") end },
        { t = 811, check = { message = { player = "Dex", has = "un convoi russe part reprendre Gudauta" } } },
        { t = 850, lua = function(F) for _, u in ipairs(units(F, "Gudauta convoie#")) do u.life, u.exists = 0, false end end },
        { t = 871, check = { message = { player = "Dex", has = "convoi de reprise detruit. Gudauta reste neutre" },
                             ok = function(F) return coal(F, "Gudauta") == 0, "Gudauta plus blanche" end } },
        -- 11/12 : Anapa et Pashkovsky ont aussi leur convoi (copie de "sochi convoie" a 25 km), Krasnodar non (derniere)
        { t = 900, check = { ok = function(F, env)
            local r = env.RETAKE.Anapa
            return r and r.template == "sochi convoie" and env.RETAKE.Pashkovsky and not env.RETAKE.Krasnodar
                and math.abs(math.sqrt((r.x + 5000) ^ 2 + (r.y - 243500) ^ 2) - 25000) < 1, "RETAKE des autres bases" end } },
        { t = 910, lua = function(F, env) env.BaseFallen("Anapa") end },
        { t = 1221, check = { message = { player = "Dex", has = "un convoi russe part reprendre Anapa" } } },
    },
}
