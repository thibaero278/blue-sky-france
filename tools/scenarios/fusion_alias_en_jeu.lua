-- 11/12 (demande de Weefe) : Joshua revient sur un ancien compte (« Menhir 1-1 », regroupé sur R2D2).
-- Avant : le script lui refaisait une fiche à 0 (« morts : 1 » au lieu de 51) jusqu'à la mission suivante.
-- Maintenant R2D2 envoie la liste des fusions avec le total (BSAlias) : tout va dans la fiche de Joshua.
-- Slots Aerobatics : mode Blue Sky d'office + trace dans le dcs.log à chaque apparition.
return {
    description = "fusion en jeu : ancien pseudo ecrit dans la fiche du pilote ; trace d'apparition Aerobatics",
    scores = { Joshua = { points = 59, deaths = 50 } },
    steps = {
        { t = 1, lua = function(F, env) env.BSAlias["Menhir 1-1"] = "Joshua" end },
        { t = 5, spawn = { player = "Menhir 1-1", slot = "Apache Sukhumi" } },
        { t = 6, check = { message = { player = "Menhir 1-1", has = "(59 pts)" },
                           log = { has = "apparition de Menhir 1-1 dans le groupe 'Apache Sukhumi' (slot Blue Sky : non)" } } },
        { t = 60, takeoff = { player = "Menhir 1-1", alt = 300, speed = 70 } },
        { t = 100, die = { player = "Menhir 1-1" } },
        { t = 101, check = { message = { player = "Menhir 1-1", has = "est tombe au combat (morts : 51)" } } },
        -- passe casseur : decollage pas detecte (aucun event), abattu en vol : la mort compte quand meme
        { t = 120, spawn = { player = "Menhir 1-1", slot = "Apache Sukhumi" } },
        { t = 130, lua = function(F) local u = F.units["Apache-1"] u.air, u.y = true, 300 end },
        { t = 140, die = { player = "Menhir 1-1" } },
        { t = 141, check = { message = { player = "Menhir 1-1", has = "est tombe au combat (morts : 52)" } } },
        { t = 200, spawn = { player = "Weefe", slot = "Aerobatics Team" } },
        { t = 201, check = { message = { player = "Weefe", has = "SLOT BLUE SKY" },
                             log = { has = "apparition de Weefe dans le groupe 'Aerobatics Team' (slot Blue Sky : oui)" } } },
        -- 11/12 (choix de Thibaud) : avion detruit au parking, peu importe comment = une mort
        { t = 210, lua = function(F) F.event("Dead", { initiator = F.units["Aero-1"] }) end },
        { t = 211, check = { stats = { Weefe = { deaths = 1 } } } },
        { t = 300, mission_end = true },
        { t = 301, check = { scores_file = { Joshua = { deaths = 52 } },
                             ok = function(F, env) return env.Scores["Menhir 1-1"] == nil, "fiche Menhir 1-1 recreee" end } },
    },
}
