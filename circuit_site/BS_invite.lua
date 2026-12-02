------------------------------------------------------------
-- BLUE SKY - Hook d'un SERVEUR INVITE : envoie les scores et les joueurs en ligne au site Blue Sky.
-- A copier dans : Saved Games\DCS...\Scripts\Hooks\BS_invite.lua (creer Hooks s'il n'existe pas).
-- Lit Scores.lua (ecrit par la mission Blue Sky) et le depose, tel quel, au relais du site avec le
-- jeton invite donne par Thibaud. Rien d'autre : pas de Discord, pas d'acces au serveur Blue Sky.
------------------------------------------------------------

local CONFIG = {
    url       = "COLLE_ICI_L_URL_DU_RELAIS",   -- https://script.google.com/macros/s/.../exec (donnee par Thibaud)
    jeton     = "COLLE_ICI_TON_JETON_INVITE",  -- jeton invite (donne par Thibaud, ne le partage pas)
    interval  = 60,    -- secondes entre deux verifications
    heartbeat = 300,   -- envoi force toutes les 5 min (joueurs en ligne), meme sans changement
}

local S = DCS or Sim
local SCORES_FILE = lfs.writedir() .. "Scores.lua"
local PAYLOAD_FILE = lfs.tempdir() .. "\\BS_invite_payload.json"

local bs = {}
local lastCheck, lastSend, lastRaw, lastOnline = 0, -1e9, nil, nil

local function blog(msg)
    if log and log.write then log.write("BS_INVITE", log.INFO, msg) end
end

local function readRaw()
    local f = io.open(SCORES_FILE, "rb")
    if not f then return "" end
    local raw = f:read("*a") or ""
    f:close()
    if #raw > 90000 then blog("Scores.lua trop gros (" .. #raw .. " octets) : pas envoye") return nil end
    if raw ~= "" and not raw:match("}%s*$") then return nil end  -- en cours d'ecriture : on retentera
    return raw
end

local function onlineNames()
    local list = {}
    for _, id in ipairs(net.get_player_list() or {}) do
        if id ~= net.get_server_id() then list[#list + 1] = net.get_name(id) end  -- l'hote n'est pas compte (comme Blue Sky)
    end
    table.sort(list)
    return list
end

local function check(force, stopping)
    local raw = readRaw()
    if not raw then return end
    local online = stopping and {} or onlineNames()
    local key = table.concat(online, "\n")
    local now = S.getRealTime()
    if not force and raw == lastRaw and key == lastOnline and now - lastSend < CONFIG.heartbeat then return end

    local f = io.open(PAYLOAD_FILE, "w")
    if not f then blog("impossible d'ecrire " .. PAYLOAD_FILE) return end
    f:write(net.lua2json({
        type    = "invite",
        token   = CONFIG.jeton,
        mission = S.getMissionName and S.getMissionName() or "",
        online  = online,
        scores  = raw,
    }))
    f:close()
    -- start /B : curl tourne en arriere-plan, DCS n'attend pas la reponse
    os.execute(string.format(
        'start "" /B curl.exe -s -L -m 30 -o NUL -H "Content-Type: application/json" --data-binary "@%s" "%s"',
        PAYLOAD_FILE, CONFIG.url))
    lastRaw, lastOnline, lastSend = raw, key, now
    blog("envoye (" .. #online .. " en ligne, Scores.lua " .. #raw .. " octets)")
end

function bs.onSimulationFrame()
    local now = S.getRealTime()
    if now - lastCheck < CONFIG.interval then return end
    lastCheck = now
    local ok, err = pcall(check, false)
    if not ok then blog("erreur : " .. tostring(err)) end
end

function bs.onSimulationStop() pcall(check, true, true) end  -- fin de mission : derniers scores, plus personne en ligne

S.setUserCallbacks(bs)
blog("BS_invite.lua charge")
