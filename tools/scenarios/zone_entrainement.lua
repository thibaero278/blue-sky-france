-- 15/12 (demande de Thibaud) : le champ de tir autour du waypoint "train" de l'A-10 ne rapporte rien.
-- Cible de la zone : ni points ni kill. Meme type de cible a 3 km : compte normalement.
return {
    description = "zone d'entrainement : cibles du champ de tir sans points ni kill",
    mission = function(M)
        M.groups[#M.groups + 1] = { name = "champ-1", coal = 1, x = -293022, z = 651277,
            units = { { name = "champ-1-1", type = "Trolley bus", x = -293022, z = 651277 } } }
        M.groups[#M.groups + 1] = { name = "hors champ", coal = 1, x = -296022, z = 651277,
            units = { { name = "hors champ-1", type = "Trolley bus", x = -296022, z = 651277 } } }
    end,
    scores = { Dex = { points = 0 } },
    steps = {
        { t = 5, spawn = { player = "Dex", slot = "Apache Sukhumi" } },
        { t = 20, takeoff = { player = "Dex", alt = 300, speed = 70 } },
        { t = 60, kill = { by = "Dex", target = "champ-1-1", distance = 2000 } },
        { t = 61, check = { message = { player = "Dex", has = "ZONE D'ENTRAINEMENT" }, pending = { Dex = 0 } } },
        { t = 70, kill = { by = "Dex", target = "hors champ-1", distance = 2000 } },
        { t = 71, check = { pending = { Dex = 2 } } },
    },
}
