-- 11/12 : tanker appele par F10 = copie du modele ; sa radio et sa TACAN (page 01 du kneeboard) sont reglees sur l'avion
-- apparu (la balise de la .miz vise l'unite du modele). Avant : frequence / TACAN du MPRS signalees fausses en jeu.
return {
    description = "tankers F10 : radio et TACAN du kneeboard reglees sur la copie (MPRS 255 / 44Y, IL-78 sans TACAN)",
    scores = { Dex = { points = 0 } },
    steps = {
        { t = 5, spawn = { player = "Dex", slot = "Hornet Kobuleti" } },
        { t = 10, menu = { player = "Dex", path = "TANKERS > KC-135 MPRS" } },
        { t = 11, check = { log = { has = "tanker KC-135 MPRS appele, radio 255 MHz, TACAN 44Y TKR" },
            ok = function(F)
                local g = F.groups["MPRS#001"]
                local c = g and g.commands or {}
                local f, b = c[1] and c[1].params, c[2] and c[2].params
                return f and f.frequency == 255000000 and f.modulation == 0 and b and b.channel == 44 and b.callsign == "TKR"
                    and b.unitId == g.units[1]:getID(), "MPRS : radio / TACAN pas reglees sur la copie"
            end } },
        { t = 20, menu = { player = "Dex", path = "TANKERS > IL-78" } },
        { t = 21, check = { log = { has = "tanker IL-78 appele, radio 249 MHz, TACAN aucune" } } },
    },
}
