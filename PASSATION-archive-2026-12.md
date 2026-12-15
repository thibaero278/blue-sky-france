> **Archive figée le 04/12/2026.** La passation à jour est `PASSATION.md` (courte). Ici : tout l'historique du 18/10 au 03/12/2026, à consulter pour un détail ; les vieilles entrées du journal de `PASSATION.md` s'ajoutent à la fin.

# PASSATION — Projet site Blue Sky (DCS)

_Dernière mise à jour : 03/12/2026 (moteur DCSServerBot 3.0.5.2 → **3.0.5.6** : R2D2 et MSI passés vers 13 h 35 heure de Paris, Weefe à faire avant de relancer son agent ; voir la dernière section) ; avant : 02/12/2026 (serveurs invités : un serveur hors cluster envoie ses scores et joueurs en ligne au site par une « boîte aux lettres » du relais, sans accès à R2D2 ; **déployé le 02/12** (Code.gs recollé par Thibaud, plugin sur R2D2), pas encore d'invité ni d'essai réel : voir la dernière section) ; avant : 01/12/2026 (mission à part « Oil on the Fire » : script, 15 voix, briefing avec l'histoire et 3 kneeboards injectés, PAS testé en jeu ; voir la dernière section) ; avant : 30/11/2026 (images Docker du bot sur R2D2 : PostgreSQL 18.7, partage en `nginx:stable-alpine` ; voir la dernière section) ; avant : 29/11/2026 (alerte « pseudo Joshua utilisé par 2 comptes DCS » à chaque relance du bot : cas vérifié par Thibaud ; nouvelle option `known_accounts` de `bluesky.yaml` (`scores.shared_names`, `commands.py`), test dans `tools/test_fusion_scores.py`, passe casseur faite : 1 limite basse ouverte, détail hors dépôt dans `banc-casseur\failles-ouvertes.md` ; **déployé sur R2D2 le 29/11 à 18 h 04 UTC** : plugin par scp (md5 identiques), `known_accounts` ajouté à `config/plugins/bluesky.yaml` de R2D2 (anciens dans `~/backups/*.avant-known-accounts-2026-11-29_190425`), bot relancé, plugin chargé, 0 erreur, plus d'alerte Joshua au démarrage ; la config locale `config\dcssb\plugins\bluesky.yaml` diffère déjà de celle de R2D2, qui fait foi ; poussé, commit b76f43f ; puis, à la demande de Thibaud, commit suivant = le travail d'autres sessions déjà en ligne sur R2D2 mais jamais poussé (autorôles + `autoroles.py` + `tools/test_autoroles.py`, temps vocal, notes SEO du 28/11 dans cette passation), plugin identique à R2D2 (md5 des 5 fichiers comparés), tests OK. Restent non committés, pas touchés : `.gitignore`, `circuit_site/publier_maj.ps1`, `web/assets/leaflet/leaflet.css`, `web/data/stats.json`) ; avant : 28/11/2026 nuit (série v2 : atterrissage validé à 10 s au sol sous 50 nœuds, plus de coupure moteur, 2 min au sol, bonus sur la 1re heure ; injecté, poussé, envoyé à Weefe, PAS testé en jeu : voir la dernière section) ; avant : 28/11/2026 (bouton « remonter en haut » sur toutes les pages, `web/js/layout.js` + `web/css/style.css` + `web/css/ops.css`, vérifié en local PC et mobile, déployé (commit 8018e60) et vérifié en ligne le 28/11 ; le déploiement Pages a encore eu le hoquet « No artifacts », débloqué par un run neuf ; tri des idées « site qui rend bien » : FAQ, Discord flottant, dark mode, lien « aller au contenu », bandeau cookie et UTM refusés par Thibaud ou inutiles) ; avant : 27/11/2026 (passe sécurité « site + relais » : schémas d'URL validés dans les href + Content-Security-Policy sur toutes les pages, 2 trouvailles basse/moyenne corrigées, déployées et vérifiées en ligne le 28/11 ; détail hors dépôt) ; avant : 27/11/2026 (véhicules des missions qui apparaissent au lancement, tri de la DCA, campagne prolongée jusqu'à Krasnodar, Blue Sky au sol, mission Train ; injecté, PAS testé en jeu : voir la dernière section) ; avant : 26/11/2026 (temps vocal gonflé par les coupures Discord + autorôles cassés, corrigés et déployés ; avant : B-52 joueur qui explose au spawn, voir la dernière section) ; 25/11 : salon d'autorôles #roles ; avant : 24/11/2026 (menu LOGISTIQUE, avion du record sur le site ; capture, crédits et voix du 23/11 juste avant : voir les deux dernières sections ; pas encore envoyé à Weefe, `Code.gs` à recoller)_

> **27/11 après-midi, passe casseur « site + relais » (nouvelles classes, demandée par Thibaud) :** côté relais `Code.gs` rien de neuf (écritures token-gardées, formulaire plafonné + honeypot, formules Sheets échappées) ; côté site, échappement `esc()` solide partout (pseudo piégé `<img onerror>` neutralisé, prouvé). **2 trouvailles neuves, basse→moyenne, corrigées le 27/11 (à revérifier en vrai après déploiement) :** (1) les `href` construits à partir des données du relais/Discord ne validaient pas le schéma d'URL (un `javascript:`/`data:` passait, clic = exécution) → helper `safeUrl()` ajouté dans `web/js/data.js`, appliqué dans `pages/mission.js` et `pages/evenements.js` ; (2) aucune Content-Security-Policy → `<meta http-equiv="Content-Security-Policy">` stricte sur les 12 pages (hash des 2 scripts inline, 3 handlers `onerror=` passés en écouteurs JS). Vérifié au navigateur en local : aucune violation CSP, carte (tuiles OSM)/classements/événements/mission OK. **Détail hors dépôt public** : `banc-casseur\failles-ouvertes.md` + banc `banc-casseur\site\banc_schema_url.js` (AVANT 4 sinks → APRÈS 0). Clickjacking laissé de côté (en-tête impossible à poser via GitHub Pages). **Déployé (commit 393f1cd) et vérifié en ligne le 28/11** (CSP posée, aucune violation console, site OK). ⚠️ Le déploiement Pages était bloqué depuis le 24/11 : `deploy-pages@v4` échouait transitoirement (« Fetching artifact metadata failed… No artifacts named github-pages », hoquet du service Artifacts GitHub) ; **débloqué par un run neuf** `gh workflow run pages.yml`, **surtout pas** `gh run rerun --failed` (ça refait l'upload et crée un 2ᵉ artefact → échec « Multiple artifacts named github-pages »).
>
> **09/11, panne « plus rien ne se rafraîchit » :** depuis le 06/11 23 h 33, 5 lignes de `commands.py` sur R2D2 avaient perdu leur « r » final
> (`BlueSkyEventListene`), plugin `bluesky` non chargé. Probable `sed 's/\r$//'` au backslash mangé par PowerShell : déployer avec `scp` seul.
> Fichier recopié (ancien : `~/bluesky-bot/commands.py.casse-2026-11-06`), bot relancé à 01 h 53, plugin chargé, classement envoyé au site.
> ⚠️ Relancer le maître ou un agent **pendant une mission** : la mission continue, mais l'agent marque le serveur « Shutdown » dès que son test du port
> webgui échoue (`register_local_servers`, service.py) et le statut reste bloqué jusqu'au prochain chargement de mission ; le plugin n'envoie la carte live
> qu'en Running/Paused. Donc : lancer le bot **avant** la mission, ou recharger la mission après. Pourquoi l'agent de Weefe s'est arrêté à 01 h 53:55 : inconnu.
> Carte live à revérifier après le prochain chargement de mission sur le serveur de Weefe.

> **09/11, plan de mise à jour vers DCSServerBot 3.0.5.2 :** `bot BS\PLAN-MAJ-3.0.5.md`, rien d'appliqué. ⚠️ Une fois le maître à jour, un agent resté en 3.0.4.27
> lance `update.py` seul, même avec `--noupdate`, et perd ses patchs : tout passer dans la même soirée, agents en STOP.
> Banc d'essai fait le 09/11 (`serveur BS\banc-3.0.5.2`) : tous les contrôles OK, sans démarrage réel du bot (pas de base, Discord ni DCS). Paquet + `MAJ-MOTEUR.cmd` / `RETOUR-MOTEUR.cmd` prêts dans `banc-3.0.5.2\livraison\maj`, répétés sur copie ; image Docker testée sur R2D2. Paquet et scripts envoyés dans `partage/maj/` le 09/11. **R2D2 passé en 3.0.5.2 le 09/11 à 16 h 35** (base v3.23, plugin chargé, pas d'erreur) ; MSI et Weefe passés en 3.0.5.2 le 09/11, agents connectés. SRS, carte live et `/classement` validés le 09/11 ; reste à tester une mission sur le MSI et les autres commandes (voir la recette du plan).
> `/marker` et `/webadmin` ajoutées à `hide_commands` : **déployé** (vérifié le 20/11 : `commands.py` de R2D2 identique à la source, md5 `fde2df04…`, posé le 11/11, monté dans le conteneur, bot relancé le 18/11, 0 erreur depuis).

> **15/11 soir, Xerion revient en « Smokey | BlueSky 1-3 » :** Weefe a renommé la clé à la main dans son Scores.lua → R2D2 avait
> deux fiches de 32 pts (doublon). Fiche `Xerion I Smokey` supprimée de `bluesky_scores` (sauvegarde `~/backups/scores_avant-smokey_2026-11-15_2113*.tsv`),
> alias `'Xerion I Smokey': 'Smokey | BlueSky 1-3'` ajouté dans `config/plugins/bluesky.yaml` (ancien dans `~/backups/`) et dans `pilotAliases` du site.
> Bot R2D2 relancé à 21 h 21 (demande de Thibaud, serveur de Weefe en marche) : démarrage sans erreur, une seule fiche Smokey à 32 pts.
> À vérifier : statut du serveur de Weefe (peut rester « Shutdown » jusqu'au prochain chargement de mission) et classement du site.

> À lire en début de session. Mis à jour par Claude Code à chaque changement.
> `CLAUDE.md` : plus de version maître recopiée depuis le 15/11. Consignes du projet dans `site\CLAUDE.md` (site, bot) et `serveur BS\CLAUDE.md` (mission, déploiement) ; consignes générales dans `~/.claude/CLAUDE.md`.

03/12 : grill avec Thibaud, puis réinjecté (12 h 44). Date 14/04/2026, départ 16 h 30, SA-8 en alerte rouge dès le début, drone qui transmet = simple message, voix oof16 « feu vert GBU-10 » quand les 4 SA-8 sont morts, plan d'attaque (gauche 1-1/1-2 plateformes, droite 1-3/1-4 navires) dans le briefing, le kneeboard et `annonce_discord.md`. Jouée le 03/12 à 21 h 15 : la session suivante commence par le résultat et le `dcs.log`.
03/12 (12 h 57) : Oil on the Fire branchée au bot. Carte live : rien à faire (le bot lit les positions). Scores : `fabriquer_scores.py` coupe la partie scores de `script Caucase.lua` (avant « -- SPAWNS ») en `bs_scores.lua`, chargé après `Moose.lua` (pris dans la .miz DAY) ; heures, appontages, atterrissages, records de vol comptent ; kills, records de kill, points et série non (choix de Thibaud). Test : `test_scores.py`, lancé par `injecter.ps1`. Si la partie scores de la DAY change de forme, l'injecteur refuse.
03/12 après-midi : S-3B « S3b » mis en activation retardée par `injecter.ps1`, lancé par F10 > Autre > S-3B d'urgence ; menu « Secours » renommé « Debug (staff) » (visible par tous : un menu F10 ne se réserve pas à un joueur), + « SA-8 : compter les 4 détruits » (feu vert) et « Toutes les cibles » (sans les 7 voix). Banc 80/80. Injecté à 13 h 47 après les retouches de Thibaud dans l'éditeur (SA-8 `Sol_g-19-1` et son bateau déplacés de ~1,6 km vers l'ouest) ; motif du S-3B ancré en début de ligne (la ligne de l'unité, même nom, le doublait). Relu : `S3b` late=true, date 2026, 16 h 30. **Déposé pour Weefe le 03/12 à 13 h 50** : `partage/fichiers/Oil on the Fire.miz` (nom sans accent), md5 `e71e82d4…` des deux côtés, servi en HTTP. Les 7 Blue Sky Multi du partage (28/11) sont identiques au bit près aux locales, et le script de la DAY = celui du dépôt : rien à renvoyer. Weefe : FICHIERS / MAJ, MAJ-MOTEUR (3.0.5.6), GO, puis la .miz dans ses Missions.
03/12 21 h 21 : retouches de Thibaud (Hornet renommés thibaud/weefe/blackbird/Ybard, groupe toujours « Hornet » ; CAP joueurs « 18 cap » josh + gustave ; groupe rouge « 29 » de 2 MiG-29 en activation retardée). Script : MiG-29 activés au 1er SA-8 détruit (ou debug SA-8 / « MiG-29 : les faire décoller »), route vers le champ à 5 000 m, EngageTargets air 60 nm + orbite, voix oof17. Porte-avions : modèle `Stennis` (gratuit) à la place de `CVN_75`, même unité (nom CVN-75, id 98) ; Link 4 / ACLS sur Stennis pas vérifiés. Banc 85/85, injecté, redéposé pour Weefe (md5 `73b61f18…`, ancienne dans `~/backups/oil-on-the-fire-avant-2026-12-03-2121.miz`). **Reste** : déco du pont (AS32 + F-18 statiques livrée Blue Sky), demandée, pas faite.

## Contexte
- Communauté DCS francophone **Blue Sky France** (~140 membres), fondée par Thibaud.
- Serveurs multi : le MSI de Thibaud (« Blue sky ») et le PC de **Weefe** (admin BS, « Blue Sky France », appelé « Weefe le GOAT » jusqu'au 11/11),
  agents du bot DCSServerBot dont **R2D2** (serveur maison de Thibaud) est le maître (voir `bot BS\README.md`).
- Mission : `Blue Sky Multi-joueur DAY_Caucasus.miz` (Caucase).
- Script : `mission\script Caucase.lua` (basé sur **MOOSE** ; s'appelait `multi jours thib.lua` jusqu'au 18/10).

## Objectif final
Un site Blue Sky (fait : GitHub Pages, https://thibaero278.github.io/blue-sky-france/ ; Google Sites abandonné) avec :
1. Suivi de la progression : heures de vol, kills, points, appontages, grades de chaque pilote.
2. Pub / présentation de la Blue Sky, infos de missions, liens TikTok/YouTube/Discord, etc.

## Ce que fait le script Lua (analyse du 18/10/2026)
- **Scores persistants** dans `Saved Games\DCS...\Scores.lua` (`lfs.writedir()`), par pseudo :
  `traps, airair, airsol, airmer, points, grade, maxFlightTime`.
  ⚠️ Pas de temps de vol cumulé ni de nombre de vols/morts — seulement le vol le plus long.
- **Timer de vol** : démarre au décollage, s'arrête à l'atterrissage.
- **Atterrissage** : bilan du vol (kills A/A, A/S, A/M, points, durée). Sur CVN-74 / CVN-75 :
  +1 appontage, sauf si train cassé → message « troll » de l'AIRBOSS + son `troll.ogg`.
- **Kills** : A/A avion 3 pts, hélico 2 pts, navire 5 pts, sol 1 pt, défense aérienne/radar 3 pts,
  static 1 pt. Affiche distance impact-cible et avion-cible (tracking des armes via `land.getIP`).
- **Menu F10 « STATISTIQUES »** : mes scores, top 10 points, top 10 vol, top 10 temps de vol,
  choix du grade (Rookie / Intermediate / Expert).
- **Menu F10 coalition bleue** : spawn MiG-21 / MiG-29 / Su-27 (4 groupes chacun, zone « Spawn Air »),
  Clear hostile, tankers (S-3B, KC-135 MPRS, KC-135, KC-130, IL-78), reset cibles « Croix »,
  convoi aléatoire (8 itinéraires).

## Points faibles repérés dans l'original (corrigés en v2, sauf l'export)
- Stats de vol perdues si crash / éjection / déco (pas d'event Crash/Eject/PilotDead).
- `Top 10 vol` basé sur `FlightStats`, remis à zéro à chaque atterrissage.
- Pas d'export exploitable par un site (format Lua, pas JSON, local au serveur).
- `local Clear = MENU...` masque la fonction `Clear` (marche car déjà passée en argument, mais fragile).
- Menus/spawns très dupliqués (pourrait être factorisé).

## Réalisé
- 18/10/2026 : analyse complète du Lua, création de ce fichier.
- 18/10/2026 : **v2 du script** (`multi jours thib.lua`, original gardé dans `multi jours thib ORIGINAL.lua`).
  Syntaxe vérifiée (luaparse, Lua 5.1). **Pas encore testée en jeu.**
  - Nouveaux champs dans Scores.lua : `totalFlightTime, flights, deaths, teamkills, refuelTime`
    (les anciens profils sont complétés automatiquement au chargement).
  - Règle : kills/points **en attente** pendant le vol, validés à l'atterrissage.
    Mort (crash, éjection, pilote tué, avion détruit) → temps ajouté, +1 mort, kills du vol perdus.
    Quitter le slot en vol → temps ajouté, kills perdus, pas de mort.
    Kill au sol (pas en vol) → validé tout de suite.
  - Teamkill (même coalition) → +1 teamkill, 0 point.
  - Ravitaillement : events Refueling/RefuelingStop, durée cumulée + message à la fin du contact.
  - Air start : timer lancé à la naissance si l'avion est déjà en vol.
  - Fin de mission : temps des pilotes en l'air ajouté.
  - Menu STATISTIQUES : + Top heures de vol, Top vol le plus long, Top ravitaillement ; « Mes scores » complet.
  - Optimisations : un objet SPAWN par template (avant : noms de groupe réutilisés), « Clear hostile »
    détruit tous les hostiles, « Reset Croix » détruit aussi les anciens groupes, tracking d'armes
    limité aux joueurs + plus de fuite mémoire, plus de message parasite aux décollages IA,
    keyword SAM « tor » remplacé par « tor 9a331 » (attrapait « tractor »), menus générés par boucles.
  - 14/11 : « Reset Croix » refait sur le modèle « Zone Alpha » de Weefe : retire les 6 groupes `croix-N` et les
    12 statics `s-croix-N` (y compris ceux d'origine de l'éditeur), `world.removeJunk` (épaves, cratères) après 1 s
    sur un cercle calculé depuis les templates + waypoints (+ 500 m, rayon dans dcs.log `[CROIX]`), respawn après 2 s,
    verrou anti double-clic. Pas encore testé en jeu. Sauvegarde : `bakup\script Caucase_2026-11-14_avant-reset-croix.lua`.
    Injecté le 14/11 à 3 h 56, DCS fermé, dans `Saved Games\...\Blue sky multi\…DAY…miz` (seule l'entrée script change,
    88 entrées ; sauvegarde `Blue sky multi\bakup\…_2026-11-14_03-56-19.miz.bak`), script recopié à côté.
    .miz déposée pour Weefe dans `partage/fichiers/` (md5 44339ece…, HTTP OK ; ancienne dans
    `~/backups/mission-weefe-avant-2026-11-14-croix.miz`). MAJ du bot : rien de neuf, `partage/maj` identique à la source.
  - ⚠️ Weefe doit **réintégrer le .lua dans la .miz** (trigger DO SCRIPT FILE, après Moose.lua).
  - 14/11 soir : Thibaud a ajouté dans l'éditeur deux tankers de PA en activation tardive : **S3B** (Navy One 1-1,
    241.00, TACAN 3Y TKR ; avant 250.00 / 73Y) et **A6** (A-6E, Phoenix 1-1, 242.00, TACAN 6Y TKR). Script : ligne
    `{ label = "A-6", template = "A6" }` dans `TANKERS` (sinon jamais spawné). Kneeboard : page 01 à jour, page 02
    (menu TANKERS). Une page « Carte » a été faite puis **retirée à la demande de Thibaud** (25 pages, comme avant ;
    le HTML de la carte reste dans `bakup\` si besoin : à refaire depuis cette session). Injecté à 20 h 26 dans la
    .miz de Saved Games (sauvegarde `bakup\…_2026-11-14_20-26-19.miz.bak`), script recopié à côté. **Pas testé en jeu**.
    Poussé sur GitHub (commit 79fd32c, avec le Reset Croix de la nuit). .miz déposée pour Weefe à 20 h 52 dans
    `partage/fichiers/` (md5 4f401015…, HTTP 200 ; ancienne dans `~/backups/mission-weefe-avant-2026-11-14-tankers.miz`).

- 18/10/2026 : fichiers renommés par Thibaud → **`script Caucase.lua`** (actif) et `Script caucase ORIGINAL.lua`.
  v2 **testée en jeu par Thibaud : tout marche**.
- 18/10/2026 : ajout `completedFlightTime` (heures « complétées » = vols terminés par un atterrissage),
  ajouté dans le handler d'atterrissage via `CommitFlightKills(playerName, f, elapsed)`.
  `totalFlightTime` = toutes les heures, morts comprises. Affiché dans « Mes scores » + menu « Top 10 heures completes ».
  Syntaxe OK, pas encore retesté en jeu.

- 18/10/2026 : **outil kneeboard** `site\kneeboard\ajouter_kneeboard.bat/.ps1` : injecte les images du dossier
  dans la .miz (`KNEEBOARD/IMAGES/` pour tous, sous-dossier = type d'avion → `KNEEBOARD/<type>/IMAGES/`),
  remplace l'ancien kneeboard, crée une sauvegarde `.miz.bak`. Testé sur une copie : OK.
  Rappel : l'éditeur de mission n'a pas d'option kneeboard ; ne pas resauvegarder la mission dans l'éditeur après.
  ⚠️ La .miz actuelle contient encore l'ancien `multi jours thib.lua` : y mettre `script Caucase.lua`.

- 18/10/2026 : **dossiers réorganisés par Thibaud** → mission, scripts et kneeboard dans `site\mission\`
  (`.miz`, `script Caucase.lua`, `Script caucase ORIGINAL.lua`, `kneeboard\`, `kneeboard_source\`).
- 18/10/2026 : **kneeboard v2, style « carte de nav »** (demandé par Thibaud, réf. DimOn / notes F-14) :
  fond gris clair, chiffres en Consolas, police Bahnschrift, code couleur (TACAN magenta, ICLS vert,
  Link 4 orange, VHF noir, UHF bleu), onglets de section noirs, bandeau n° + jaune BLUE SKY, pied « PAGE 0X ».
  3 pages : `BS_01_comms-nav.png` (PA + tankers), `BS_02_menu-bareme.png`, `BS_03_briefing.png` (règles + situation).
  Source `site\mission\kneeboard_source\kneeboard.html` ; `generer_kneeboard.bat` → rendu Edge 1536×2048,
  ne supprime/régénère que les `BS_*.png` (images perso intactes).
  Page terrains Caucase : abandonnée (déjà fournie par le kneeboard de base de DCS).
- 18/10/2026 : **.miz mise à jour** : 3 pages kneeboard injectées (`KNEEBOARD/IMAGES/`) + script embarqué remplacé
  par `script Caucase.lua`, gardé sous le nom interne `l10n/DEFAULT/multi jours thib.lua` pour que le trigger
  DO SCRIPT FILE marche sans retoucher la mission. Vérifié : contenu identique, archive OK.
  Sauvegarde de la mission d'avant : `mission\bakup\Blue Sky Multi-joueur DAY_Caucasus.miz.bak`.
- 18/10/2026 : **dossier `mission\bakup\`** créé par Thibaud pour les sauvegardes (contient aussi
  `Script caucase ORIGINAL.lua`). `ajouter_kneeboard.ps1` y range maintenant ses sauvegardes,
  horodatées (`<mission>_AAAA-MM-JJ_HH-mm-ss.miz.bak`, jamais écrasées). Testé sur une copie : OK.
  Règle : toute sauvegarde future (scripts, .miz) va dans `bakup\`.
  Si on modifie le script plus tard : refaire ce remplacement (même nom interne) ou recharger le fichier dans l'éditeur.

- 18/10/2026 : **circuit stats → site** dans `site\circuit_site\` (voir `INSTALLATION.md`) :
  - `BS_site.lua` = **hook serveur DCS** (`Saved Games\...\Scripts\Hooks\`, doc : `DCS World\API\Sim_ControlAPI.md`).
    Il lit Scores.lua, le convertit en JSON (`net.lua2json`) et l'envoie avec `curl` en arrière-plan (`os.execute`), car Lua ne fait pas de HTTPS.
    Envoi quand Scores.lua change, battement toutes les 5 min avec les joueurs en ligne, et en fin de mission. Aucune modif du script de mission.
  - `Code.gs` + `Page.html` = Apps Script de la feuille « BS Stats » (onglets Pilotes / Serveur / Changelog),
    `doGet` = page classement à intégrer dans Google Sites (`?format=json` pour les données brutes).
  - `publier_maj.bat` = publie une version de `script Caucase.lua` dans le Changelog.
  - Un même token partagé est utilisé dans les 3 fichiers. Syntaxe vérifiée (luaparse, node). **Rien n'est encore déployé ni testé en réel.**

- 18/10/2026 : **grades automatiques aux points** (échelle Armée de l'Air, choisie par Thibaud) dans `script Caucase.lua`
  (sauvegarde d'avant : `mission\bakup\script Caucase_2026-10-18_avant-grades.lua`).
  - Paramétrage : table `RANKS` en haut du script (CONFIG), `{ min = points, name = ... }`, ordre croissant.
    Officiers seulement (demande de Thibaud) : Aspirant 0 → Sous-lieutenant 10 → Lieutenant 30 → Capitaine 60 →
    Commandant 120 → Lieutenant-colonel 200 → Colonel 350 → General de brigade aerienne 600 →
    General de division aerienne 1000 → General de corps aerien 1800 → General d'armee aerienne 3000.
  - Calculé à partir des points validés (`GetRank`) → changer les seuils s'applique à tous rétroactivement.
    Sauvegardé dans Scores.lua sous `rang` (pour le site). Message « PROMOTION » à tous quand on monte de grade (dans `CommitFlightKills`).
  - « Mes scores » affiche le grade + le suivant ; nouveau menu F10 « Echelle des grades ».
  - ⚠️ `s.grade` (ROOKIE/INTERMEDIATE/EXPERT, choix manuel F10) **non touché** à la demande de Thibaud (sert au spawn des bots selon lui).
  - Site : `Code.gs` colonne `rang` ajoutée en fin (en-tête « Grade », l'ancien « Grade » renommé « Niveau ») ; `Page.html` affiche `rang`.
  - Syntaxe OK (luaparse + JS). **Pas testé en jeu**, et la .miz contient encore l'ancienne version du script.
- 18/10/2026 : reset du score de vol au décollage : **déjà en place** (`StartFlight` crée un vol neuf à chaque Takeoff).
  Seul ajout : le message de décollage dit « Score de vol remis a 0 ».

- 19/10/2026 : **site codé** dans `site\web\` à partir de la maquette Claude Design (`Site web serveur Discord Blue Sky.zip`,
  format « dc » qui dépendait d'un runtime React/Babel → réécrit en HTML/CSS/JS statique, sans build).
  - 5 pages : `index.html` (Accueil), `aerobatics.html`, `carte.html`, `classements.html`, `discord.html`.
  - Réglages dans `web/js/config.js` ; une source vide = démo avec badge « Démo ».
    - Stats : `statsUrl` = URL Apps Script (lit `?format=json`). Pas encore déployé → démo.
    - Discord membres/en ligne : **réel**, via l'API publique de l'invitation `zVEsRbm8h2` (145 membres / 20 en ligne au test).
    - Planning : `web/data/evenements.js`, à remplir à la main (exemples pour l'instant).
    - Carte live et activité Discord (messages/jour) : démo, rien côté serveur pour l'instant.
  - Corrections par rapport à la maquette : paliers de grades alignés sur `RANKS` du script (la maquette avait 300/800/…),
    colonnes classement adaptées à Scores.lua (Appontages, Morts au lieu d'Éjections non suivies ; fiche pilote avec
    heures complètes, vol le plus long, ravitaillement, teamkills), textes « Your text here » parasites supprimés,
    phrase coupée du héros Aerobatics, fautes (« Phoénix », « Ventre »).
  - Images compressées en WebP : 61 Mo → 3 Mo (`web/assets`). Testé desktop + mobile 375 px, aucune erreur console.
  - Lancer en local : `python -m http.server 8080 --directory web` (config `serveur BS\.claude\launch.json`).
- 19/10/2026 : **token sorti des fichiers versionnés** : `Code.gs` lit la propriété de script `TOKEN`,
  `BS_site.lua` a `COLLE_ICI_LE_TOKEN`, `publier_maj.ps1` lit `circuit_site\secrets.local.ps1` (non versionné, contient le token).
  INSTALLATION.md mis à jour.
- 19/10/2026 : **dépôt git local** dans `site\` (branche `main`, 1er commit). Ignorés : CLAUDE.md, zip, `_design_zip\`,
  `image\` (sauf claude-design.md), `.miz`, `bakup\`, kneeboard PNG générés, secrets. Poussé sur GitHub le 19/10/2026.

- 19/10/2026 : **dépôt public https://github.com/thibaero278/blue-sky-france**, créé avec GitHub CLI (installé via winget, connecté).
  **Site en ligne : https://thibaero278.github.io/blue-sky-france/**, publié automatiquement depuis `web/`
  par `.github/workflows/pages.yml` à chaque push sur main.
  Graphify : le dépôt n'apparaît pas encore dans le workspace, il faut l'ajouter depuis Graphify.

- 19/10/2026 : **animations du site** (`web/css/motion.css`, `web/js/motion.js`) : transitions entre pages, apparitions au défilement,
  compteurs, tri animé, survols ; coupées si « réduire les animations ».
- 19/10/2026 : **Weefe utilise DCSServerBot**. Son plugin REST API (`restapi`) expose stats, serveurs et météo, mais aussi des
  commandes (start/stop, upload mission…) → ne jamais l'exposer au site public. Plan : script planifié chez Weefe qui lit l'API
  en local et pousse un JSON nettoyé (Apps Script ou fichier). Questions envoyées à Weefe : restapi activé ? api_key ? port ?
  server_name ? plugins actifs ? OK pour un script planifié ?
- 19/10/2026 : **vraies stats sur le site** : `tools/scores_to_json.py "Scores.lua"` → `web/data/stats.json` (Scores.lua du serveur,
  ancien format sans heures totales → heures = vol le plus long, signalé sur la page). Le site lit statsUrl, sinon stats.json, sinon démo.
  `config.js` : `pilotAliases` (fusion des pseudos d'une même personne) et `ignorePilots` (Player, Joueur). 25 pseudos → 19 pilotes.

- 19/10/2026 : **Scores.lua optimisé et migré v2**.
  - `script Caucase.lua` (sauvegarde d'avant : `bakup\script Caucase_2026-10-19_avant-sauvegarde-sure.lua`) :
    sauvegarde sûre (écrit `Scores.lua.tmp` puis remplace ; récupère le .tmp au chargement si crash entre les deux ;
    repli en écriture directe si le module `os` est bloqué par MissionScripting.lua), pilotes triés par points,
    pseudos par défaut (Player, Joueur, New callsign) jamais sauvegardés. Syntaxe OK (luaparse 5.1), **pas testé en jeu**.
  - `tools/migrer_scores.py "ancien Scores.lua"` → `mission\Scores.lua` au format v2 exact (champs lus dans le script,
    rang recalculé, tri, retire Player/Joueur/profils vides). Ancien format : vol le plus long (vol atterri) utilisé comme
    minimum pour heures totales/complètes, flights = 1. Généré depuis le Scores.lua du serveur : 22 pilotes (retirés : MR WHITE, Player, Joueur).
  - Les doublons de pseudos ne sont **pas** fusionnés dans le fichier (la clé doit rester le pseudo en jeu) : fusion côté site seulement.
  - À faire par Weefe, **serveur arrêté** : remplacer `Saved Games\...\Scores.lua` par `mission\Scores.lua`, et mettre le
    nouveau script dans la .miz (nom interne `l10n/DEFAULT/multi jours thib.lua`).

- 19/10/2026 : **paquet bot de Weefe reçu** : `site\BlueSky-Founder-Package-20261019-142713.zip` (1,4 Go, intact, SHA256 OK).
  (`Bot discord.zip` = juste Python 3.12, pas de code.) **CONFIDENTIEL** : vrai token Discord (`config\dcssb\.secret\token.pkl`),
  mots de passe PostgreSQL (`config\secrets\`), sauvegarde de la base. Ignoré par git (`*.zip`) : ne jamais le committer/partager.
  - Contenu : DCSServerBot v3.0.4.27 + plugin perso **`blueskytraining`** (cours T-45 : T45-01 actif, T45-02 à 08 vides ;
    demande d'instructeur sur Discord, liaison de compte `/linkme`, onboarding), config réelle (`config\dcssb`), installateurs
    hors ligne (Python, PostgreSQL 18, wheels, mod VNAO T-45), missions `BlueSky_T45-01_Marianas_CLEAN/DEV.miz`, docs, outils.
    Installation : `INSTALLER-FONDATEUR.cmd` puis `BLUE-SKY-CONTROL.cmd` (voir `README_FONDATEUR.md`). Un seul bot actif à la fois.
  - Ce qui n'y est pas : plugin **`restapi`** non configuré (seulement admin, blueskytraining, cloud, scheduler) ; salons
    status/chat/admin à `-1` dans `servers.yaml` ; aucun lien avec la mission Caucase / Scores.lua ; rien sur le vocal
    join-to-create ni l'autorole (YAGPDB est un bot séparé). DCS World non inclus.
- 19/10/2026 : **squelette du bot** dans `serveur BS\bot BS\` (hors dépôt git public, voir son `README.md`), demandé par Thibaud :
  structure du bot de Weefe **sans ses fonctionnalités** ni le mod T-45.
  - Gardé : moteur DCSServerBot 3.0.4.27 (avec les 3 petits correctifs de Weefe : mode sans Discord, scheduler),
    installateurs hors ligne (Python 3.12, PostgreSQL 18, wheels), panneau GO/STOP, scripts d'install/lancement.
  - Retiré : plugin `blueskytraining` (cours T-45, popups, appel instructeur), mod VNAO T-45, missions Marianas,
    sauvegarde de la base (base neuve), secrets (token/mots de passe à refaire), outils de mission/onboarding.
  - Nouveau plugin **vide** `plugins\bluesky\` (exemples en commentaire). Install : `INSTALLER.cmd` →
    `CONFIGURER-DISCORD.cmd` (token masqué, IDs serveur/propriétaire repris de Weefe) → `BLUE-SKY-CONTROL.cmd`.
  - **Aucun message automatique à la connexion** : DCSServerBot en envoie de base → patch « off » dans
    `plugins\mission\listener.py` et `plugins\cloud\listener.py` + `greeting_message_*: 'off'` dans `servers.yaml`,
    et plugin `help` retiré de `main.yaml` (il envoyait « Use -help for commands »).
  - Vérifié : install pip hors ligne OK (Python 3.12), configs générées validées par le schéma strict DCSServerBot,
    plugin importé avec le moteur, scripts PowerShell sans erreur de syntaxe (BOM UTF-8 ajouté pour les accents).
    **Pas installé ni lancé en réel** (PostgreSQL, token, connexion Discord non testés).
- 19/10/2026 : dossier **déplacé par Thibaud dans `site\bot BS\`** (dans le dépôt git : le `.gitignore` de `bot BS`
  exclut bien secrets, config générée, installateurs — vérifié avec `git check-ignore`). **Installé sur le PC de Thibaud** :
  Python 3.12 + venv `%USERPROFILE%\.dcssb`, PostgreSQL 18 (service `postgresql-x64-18`, auto), base `dcsserverbot`, plugin déployé.
  Corrigé dans `Initialize-PostgreSQL.ps1` (bugs du script de Weefe) : mot de passe généré avec des API PowerShell 7 seulement
  (`RandomNumberGenerator.Fill`, `Convert.ToHexString`) → version 5.1 ; chemin du fichier d'options non guillemeté
  (cassait avec les espaces de « serveur BS »/« bot BS »).
  Reste : `CONFIGURER-DISCORD.cmd` (Thibaud colle le token lui-même), puis lancer **seulement si le bot est arrêté chez Weefe**.
- 19/10/2026 : **config Discord faite par Thibaud** et vérifiée : nœud `MSI`, serveur DCS « Blue sky » (lu dans serverSettings.lua),
  configs validées par le schéma strict, `Test-BlueSkyEnvironment.ps1 -RequireDiscord` OK. Token valide (test REST lecture seule) :
  bot **BlueSkyDCSServeurBot**, présent sur le serveur « ~Blue Sky~ ». Aucun secret visible par git.
  **Bot jamais démarré** (GO non cliqué) : à faire seulement quand la copie de Weefe est arrêtée (même token).
  Salons status/chat/admin encore à `-1` dans `servers.yaml`.
- 19/10/2026 : **bot démarré et connecté à Discord** sur le PC de Thibaud (log : « Discord Bot started, accepting commands »,
  plugin BlueSky chargé, serveur DCS « Blue sky » détecté). Bug corrigé dans `tools\bluesky_control_center.py` : le bouton GO
  passait le chemin du lanceur sans guillemets → cassé par les espaces du chemin, le panneau tournait dans le vide.
  `CHANGER-TOKEN.cmd` ajouté (= `CONFIGURER-DISCORD.cmd -ReplaceExisting`). Intents du bot : Members + Message Content ON
  (Presence non requis par DCSServerBot).
  `cloud.yaml` (config + modèle) : `register: false` (plus d'envoi des stats d'usage / IP publique au cloud DCSServerBot,
  demandé par Thibaud) ; `upload_errors: true` gardé (rapports de plantage). Prend effet au prochain redémarrage du bot.

- 19/10/2026 : **commerce triangulaire DCS ↔ bot Discord ↔ site** (demandé par Thibaud), le bot est le pivot.
  Schéma et mise en route : `circuit_site\INSTALLATION.md` § 0.
  - Plugin `bot BS\plugins\bluesky` v1.1 : `scores.py` (lecture Scores.lua + grades), `commands.py` (boucles + slash),
    `listener.py` (chat en jeu), `lua\` (callbacks → charge `mission.lua` qui lit position/cap/alt/vitesse des joueurs,
    appelé par `send_to_dcs_sync({'command':'bsGetLive'})`), `db\` (tables activité/présence, `update_v1.0.sql` pour l'install existante).
  - DCS → site : stats (à chaque changement de Scores.lua), joueurs en ligne, carte live toutes les 30 s, heure in-game.
    DCS → Discord : fil promotions / bilans / vols perdus (diff de Scores.lua, salon `feed_channel`, coupé par défaut),
    `/pilote` (autocomplétion), `/classement [critère]`, `/enligne`.
    Discord → site : messages/jour (compteur `on_message`, démarre à 0 : pas d'historique), moyenne en ligne par heure
    (relevé toutes les 15 min), nouveaux membres 30 j, planning = **événements Discord** (lignes `Type :`, `Carte :`, `Places :`).
    Discord → DCS : `/annonce` (DCS Admin), popup en jeu à la création d'un événement (`announce_events_ingame`).
    Chat en jeu : `-discord`, `-site`, `-stats` (aucun message automatique à la connexion, conforme à la demande).
  - `Code.gs` : accepte `stats` (= `scores`), `live`, `discord` (gardés en propriétés de script, ≤ 9 ko), `?format=live`,
    `discord` ajouté à `?format=json`. **À redéployer** (nouvelle version) quand l'Apps Script sera créé.
  - Site : `data.js` une seule requête relais pour stats + Discord ; `loadEvents()` (événements Discord sinon `evenements.js`) ;
    carte : « Hors ligne » si données > 3 min, heure in-game réelle, noms d'avions lisibles, rafraîchie toutes les 15 s ;
    `config.js` : `liveFile`, `discordFile` (sources fichier optionnelles).
  - Config locale `bot BS\config\dcssb\plugins\bluesky.yaml` créée (valeurs par défaut, relais vide).
  - Vérifié : import du plugin avec le moteur (4 slash, 3 commandes chat), lecture du vrai Scores.lua (22 pilotes),
    fil simulé (promotion, bilan, vol perdu), événement Discord simulé, export fichier, syntaxe Lua (luaparse 5.1),
    Code.gs (node), pages Discord / Accueil / Carte testées dans le navigateur avec des JSON du bot simulés (+ cas hors ligne
    et mode démo sans source), aucune erreur console.
    **Pas testé en réel** : bot pas redémarré avec le plugin, Apps Script pas encore déployé, positions DCS jamais relevées en jeu.

- 19/10/2026 : **Apps Script déployé par Thibaud** (feuille « BS Stats », propriété TOKEN, Application Web « Tout le monde »).
  URL mise dans `web/js/config.js` (statsUrl), `bluesky.yaml` (relay.url + token) et `secrets.local.ps1`.
  Testé : POST stats (22 pilotes de `mission/Scores.lua`) et live → `ok`, mauvais token → `forbidden`,
  `?format=json` / `?format=live` OK, page Classements locale en vraies données. Site poussé (GitHub Pages).
  Reste : redémarrer le bot (STOP/GO) pour charger le plugin, `feed_channel` à remplir, test en jeu.

- 19/10/2026 (soir) : **premier test réel DCS ↔ bot ↔ site** (mission lancée en multi sur le PC de Thibaud). Diagnostic :
  - Le bot **s'est bien connecté** à DCS (événements, slot F/A-18, `bsGetLive`), mais `max_hung_minutes: 0` (censé désactiver,
    d'après la doc) était lu comme « 0 minute » par DCSServerBot 3.0.4.27 → serveur déclaré planté au bout d'1 min, passé en
    SHUTDOWN, plus aucune carte live / joueurs en ligne. **Corrigé** dans `bot\DCSServerBot\services\monitoring\service.py`
    (`if max_hung and …`). DCS lancé en client (pas `-w`) → le bot ne trouve pas le processus : normal, sans conséquence maintenant.
  - `/classement` « Thibaud 0 pt » : le bot lit le `Scores.lua` **du PC** (`Saved Games\DCS`), qui ne contenait que le vol du jour.
    Pire : au démarrage le bot l'a publié → le relais (et le site) n'avaient plus qu'1 pilote. **Corrigé** : `mission\Scores.lua`
    (22 pilotes) fusionné avec le vol du jour → `Saved Games\DCS\Scores.lua` (sauvegarde `bakup\Scores_PC-Thibaud_2026-10-19_avant-fusion.lua`),
    puis republié au relais (22 pilotes vérifiés). ⚠️ Le Scores.lua de la machine qui fait tourner le bot = la vérité du site.
  - La mission réellement lancée était une **vieille copie** : `Saved Games\DCS\Missions\multi\Caucasus\Blue sky multi\` (18/10 20:08,
    script sans grades ni sauvegarde sûre). La .miz de `site\mission\` contenait aussi un script antérieur → **script actuel injecté**
    (nom interne `l10n/DEFAULT/multi jours thib.lua`, sauvegarde `bakup\…_2026-10-19_17-51-26.miz.bak`). Lancer **cette** .miz.
  - Site : le point vert « Serveur · N en ligne » était **codé en dur**. Maintenant `loadServer()` (`data.js`) lit le live du bot :
    hors ligne si données > 3 min (point gris), sinon nombre de connectés. Le bot ajoute `online` (tous les connectés) et `mission`
    au live. Accueil (« En ce moment ») branché dessus aussi. Testé en local (cas hors ligne), **pas encore poussé**.
  - Serveur invisible en multi : pare-feu Windows OK (règles DCS TCP/UDP 10308 entrantes). Box **SFR**, PC en
    une IP en Ethernet **et** une en Wi-Fi → redirection 10308 TCP+UDP à faire sur la box vers la bonne IP + bail DHCP fixe.
    IP publique (à comparer avec l'IP WAN de la box pour écarter un CGNAT).
  - **Fait par Thibaud** (box GR140IG) : bail statique (câble) → IP fixe du PC (PC renouvelé, OK),
    anciennes règles (33674, 10308 UDP) supprimées, nouvelle règle « DCS » 10308 TCP/UDP → IP fixe du PC.
    ⚠️ La box avertit que l'IPv4 utilisateur peut ne pas marcher « en raison de l'architecture de routage IPv6 WAN »
    → IPv4 partagée probable (MAP-T / DS-Lite, plage de ports limitée).
  - **CGNAT confirmé** (menu WAN) : IPv4 WAN de la box = **privée** ; l'IP publique
    est partagée par SFR. **Aucune redirection de port ne peut marcher** : c'est la vraie raison pour laquelle personne
    ne voit le serveur. Solution : demander à SFR une **IPv4 dédiée / « full-stack »** (service client 1023). Ensuite la règle
    10308 → .200 déjà créée suffit. Plan B : tunnel (playit.gg, ZeroTier/Radmin) ou laisser Weefe héberger.

- 19/10/2026 (nuit) : **statut serveur et équipe corrigés** (analyse du code via Graphify, dépôt indexé à 284f85d).
  - Le bot publie le live dès que la mission tourne, même vide → le site mettait un point vert « 0 en ligne ».
    Maintenant (`data.js` `serverLabel`, `layout.js`, `accueil.js`, `carte.js`) : vert / « EN DIRECT » **seulement avec ≥ 1 joueur** ;
    mission vide = point gris « personne en ligne » / « SERVEUR VIDE » ; serveur éteint = « hors ligne », mission « Serveur DCS éteint ».
  - L'heure in-game de l'Accueil et de la Carte était une **fausse horloge** (heure locale + 6 h 17) affichée même serveur éteint :
    `fmt.gameClock` = heure envoyée par le bot (`missionTime`), horloge fictive seulement en démo, sinon `--:--:--`.
  - « L'équipe » : n'affiche plus les insignes de grade aux points mais les **rôles fixes du Discord BS**. Le bot exporte `staff`
    (`discord_data` → `staff_json`, réglage `staff_roles` dans `bluesky.yaml` : noms/IDs ; vide = auto, rôles affichés à part avec droits
    de modération ; couleur du rôle Discord). Site : `loadStaff()` + `roleBadge()`, repli sur `C.staff` de `config.js` tant que le bot
    n'a pas republié. Indicatif/prénom repris de `C.staff` si le pseudo Discord correspond.
  - Testé en local : cas réel (serveur éteint), mission vide simulée, rôles Discord simulés. **Bot pas redémarré** (nécessaire pour `staff`), rien poussé.
  - Lecture directe des rôles via le token du bot refusée par la sécurité de Claude Code : passer par le bot.
- 19/10/2026 : **audit conformité juridique (étape 0)** fait, en attente des réponses de Thibaud avant rédaction
  (mentions légales, confidentialité, cookies, CONFORMITE.md). Voir la session du 19/10.
- 21/10/2026 : **audit refait et enregistré dans `CONFORMITE.md`** (celui du 19/10 n'avait pas été écrit), analyse via Graphify (commit 249fa05).
  Site sans connexion, sans cookie, sans traceur, sans contenu publié par les visiteurs → pas de bandeau cookies.
  Tiers recevant l'IP des visiteurs : Google Fonts, unpkg, OpenStreetMap, Discord, Apps Script. Le bot stocke UCID + IP des joueurs.
  Prévu : liens « Mentions légales · Confidentialité · Cookies » dans le pied de page bleu. En attente des réponses de Thibaud (§ 2 de CONFORMITE.md).
- 21/10/2026 : **mise en conformité faite** (Thibaud : particulier, non monétisé, anonyme, hébergeur GitHub, pas d'âge minimum).
  - Pages `mentions-legales.html`, `confidentialite.html`, `cookies.html`, `mes-donnees.html` (formulaire « Supprimer mes stats ») ;
    liens dans le pied de page de toutes les pages (`layout.js` : colonne « Infos légales » + dernière ligne), « Beynost » retiré.
  - Polices (`web/assets/fonts/`) et Leaflet (`web/assets/leaflet/`) hébergés sur le site : plus d'appel à Google Fonts / unpkg.
  - `Code.gs` : type `suppression` sans token → onglet « Demandes » + e-mail. **À redéployer** (nouvelle version) par Thibaud.
  - `tools/supprimer_pilote.py` : retire un pilote de Scores.lua (sauvegarde dans bakup) et de stats.json.
  - Durées proposées (Thibaud voulait « à l'infini », non permis) : stats 3 ans sans connexion, base du bot 12 mois. À valider.
  - Testé en local (pages, mobile, formulaire simulé, carte, Code.gs simulé). Détails et reste à faire : `CONFORMITE.md`.
  - **Poussé et en ligne** (vérifié sur GitHub Pages). Une autre session avait mis en ligne une 1re version le 20-21/10
    (placeholders publics, Google Fonts) : remplacée à la fusion, ses remarques utiles reprises dans `CONFORMITE.md` § 7.
  - Apps Script **redéployé par Thibaud** + `testMail` lancé pour autoriser les e-mails : formulaire et mail testés, **tout marche**.
    Demandes → onglet « Demandes » de BS Stats + e-mail. Une ligne TEST y a été créée par Claude (à effacer).
- 21/10/2026 : **ménage des commandes du bot + missions/inscriptions + temps vocal** (plugin `bluesky` v1.2, demandé par Thibaud).
  - Commandes : plugins `creditsystem` et `cloud` retirés de `main.yaml` (config + modèle). Les autres restent chargés car requis
    (mission ← gamemaster et missionstats, monitoring ← userstats) ; leurs commandes inutiles sont **masquées** par `bluesky`
    avant l'enregistrement sur Discord (`hide_commands` / `hide_chat_commands` dans `DEFAULTS` de `commands.py`).
    Restent : `/pilote /classement /enligne /annonce`, modération `/player …`, `/watch …`, `/link /unlink /find /info /linkme`,
    `/dcs ban|unban|bans`, `/serverstats /serverload` ; en jeu `-ban -kick -spec -mute -unmute -linkme -911 -discord -site -stats`.
    `/node upgrade` (mise à jour du bot) masqué exprès : il écraserait les patchs locaux (max_hung, messages d'accueil).
  - Missions : clic droit sur le briefing dans #missions-dcs (`mission_channel` 1419768783282896987) → Applications →
    **Publier sur le site** (rôle `DCS Admin`) → liste des événements Discord à venir → le bot poste un **sondage Discord natif**
    (Présent / Peut-être / Absent, fermé à l'heure de l'événement) dans #inscriptions (`signup_channel` 1562459201618452540).
    Lien événement ↔ briefing ↔ sondage par **ID d'événement** (table `bluesky_missions`, purgée 7 j après l'événement).
    Les votes marchent même bot éteint (sondage Discord) ; le site se met à jour quand le bot tourne (toutes les 15 min).
  - Site : carte d'événement = pseudos Présent / Peut-être (Absent : nombre seulement), boutons **Voir la mission**
    (`mission.html?id=…`, nouvelle page : texte Discord mis en forme + photos) et **S'inscrire** (sondage, sinon salon #inscriptions,
    `C.signupChannel`). Nouveau graphique **Temps en vocal par jour** sous celui des messages (démo tant que le bot n'a rien compté).
  - Vocal : `on_voice_state_update`, total par jour (table `bluesky_voice`, secondes), hors salon AFK et casque coupé, aucun nom gardé.
  - `Code.gs` : type `missions` (une propriété `MISSION_<id>` par briefing, 9 ko max, texte raccourci si besoin) et
    `?format=mission&id=…` ; `voice` raccourci avec `days`. **À redéployer** (nouvelle version) par Thibaud.
  - Confidentialité : § 5 « Inscriptions aux missions », temps vocal (§ 4), 2 durées de conservation ; cookies : Discord sur page Mission.
  - Testé : import du plugin et masquage des commandes (arbre de commandes simulé), découpe du vocal par jour, sondage et menu
    discord.py 2.7.1 ; site avec relais simulé (desktop + mobile, page mission, mission introuvable, photo expirée → lien Discord).
    Plugin déployé dans `bot\DCSServerBot\plugins\bluesky`. **Pas testé en réel** : bot pas redémarré, Code.gs pas redéployé, rien poussé.
  - Limites : liens photo Discord valables ~24 h, renouvelés par le bot → si le bot est éteint plus d'un jour, la page mission
    affiche « Photo visible sur le Discord ». Même token que Weefe : si c'est sa copie du bot qui tourne, le clic droit
    « Publier sur le site » et les nouvelles commandes n'existent pas (ses commandes à lui reviennent).

- 21/10/2026 (fin d'après-midi) : **retours du premier test réel**.
  - « Réservé au rôle DCS Admin » : dans `config\dcssb\services\bot.yaml`, `DCS Admin` et `Admin` étaient **vides**
    (personne n'avait les droits, /annonce et la modération comprises). Mis : rôle `=✪=Blue Sky CAG=✪=` (Thibaud, Weefe), aussi dans
    le modèle. « Publier sur le site » accepte en plus le propriétaire du serveur et la permission Administrateur.
  - Graphique vocal en démo : le bot n'envoyait rien tant qu'aucune minute n'était comptée → il envoie maintenant des zéros dès le départ.
  - Lieu d'événement = lien Discord affiché comme carte (débordait) : le bot l'exporte en `link`, le site affiche un bouton
    « Voir le salon » / « Ouvrir le lien » (le site corrige aussi les anciennes données). Photos DCS de Thibaud en fond des cartes
    « Prochain vol » (`assets/ravito-b52.webp` accueil, `assets/cockpit-c130.webp` page Discord).
  - Il faut **redémarrer le bot** (STOP/GO) pour bot.yaml et le plugin.
- 21/10/2026 (soir) : **onglet Événements + équipe**.
  - « L'application ne répond plus » sur Publier sur le site : réponse Discord après 3 s (log : `Unknown interaction`) → le bot
    répond tout de suite (`defer`) puis envoie la liste.
  - Nouvelle page `evenements.html` (onglet « Événements » dans la barre) : bannière Apache (image 7 de Thibaud,
    `assets/vol-evenements.webp`), carte Prochain vol (B-52), « Comment ça marche », planning, bandeau C-130.
    Code du planning déplacé de `discord.js` vers `pages/evenements.js` ; la page Discord garde un lien vers l'onglet.
    Accueil, page mission et message du sondage pointent vers `evenements.html`.
  - Équipe : icônes de rôle (`C.roleIcons` : CAG =✪=, AWACS 📡, ATC 🌐), nom de rôle sans décorations, couleurs trop claires
    assombries, Joshua gardé finalement (rôle MIAOU, icône 🐱) ; `staff_roles` dans `bluesky.yaml` : CAG, AWACS, ATC, MIAOU ;
    `C.staffHidden` permet de masquer quelqu'un si besoin.
  - Communauté : Vétérans violet, Pilotes Blue Sky vert clair, Aviateurs bleu, Visiteurs vert foncé.
- 21/10/2026 (soir) : **premier vrai test de publication réussi** (sondage posté, 2 votes). Mais le site restait à « 0 présent » :
  le bot n'envoyait qu'au moment de la publication puis toutes les 15 min. Plugin **v1.3** :
  - chaque vote/retrait de vote dans un sondage d'inscription (`on_raw_poll_vote_add/remove`) déclenche un envoi au relais
    **1 min** après (réglage `vote_delay` ; tous les votes de cette minute = un seul envoi) ;
  - **nombre de places** demandé à la publication (fenêtre après le choix de l'événement, vide = illimité, prérempli par
    « Places : N » de la description) ; colonne `slots` de `bluesky_missions` (`update_v1.2.sql`), affiché dans le message du
    sondage et sur le site (« 2 présents / 8 », « Complet »).
  - Testé hors ligne (fenêtre, envoi groupé). Plugin déployé ; **STOP/GO du bot nécessaire**.
- 21/10/2026 (soir) : **liste d'attente + choix manuel des participants** (demande de Weefe ; les sondages Discord ne permettent
  pas de bloquer « Présent » ni de retirer un vote). Plugin **v1.4** :
  - Sans limite de places : tous les ✅ Présent participent (inchangé).
  - Avec limite : les ✅ Présent sont candidats ; le staff choisit par **clic droit sur le sondage → Applications →
    Choisir les participants** (cases à cocher, au plus N, 25 candidats max par liste Discord). Table `bluesky_selected`.
    Les non choisis = liste d'attente. Un choisi qui retire son vote sort des retenus.
  - Message « ✈️ Participants (x/N) / ⏳ Liste d'attente » posté en réponse au sondage (noms sans notification), modifié à
    chaque changement (`status_message_id`). Message du sondage : explique places limitées ou illimitées.
  - Site : « 1 retenu / 1 · 2 en attente », pastilles ⏳ jaunes, bouton « Liste d'attente » quand c'est plein.
    Bug corrigé : un vol ce soir affichait « Demain » (calcul en tranches de 24 h → jours calendaires).
  - Confidentialité § 5 : retenus / liste d'attente sur le site et dans le salon.
  - Testé hors ligne (répartition, message, liste à cocher) + site avec données simulées. Plugin déployé ; **STOP/GO nécessaire**.
- 21/10/2026 (soir) : **photo en fond des cartes d'événement** (onglet Événements). Le bot exporte `image` : bannière de
  l'événement Discord (`cover_image`, lien permanent), sinon 1re photo du briefing (lien ~24 h renouvelé par le bot), sinon rien.
  Site : classe `.event.has-img` (photo + voile sombre, texte blanc) ; si le lien ne charge plus, la carte redevient blanche.
  Testé avec données simulées (bannière, photo expirée, sans image). Plugin déployé ; **STOP/GO nécessaire**.

- 22/10/2026 : **référencement Google**. Propriété Search Console validée par fichier (`web/google39ebbca43b85ea0c.html`,
  **ne jamais le supprimer**). `web/sitemap.xml` (10 pages, sans mission.html) envoyé dans Search Console, indexation de l'accueil demandée.
  Sur les 10 pages : `canonical`, Open Graph (aperçu Discord, image `forma-eiffel.webp`), `twitter:card` ; accueil : JSON-LD `Organization`.
  Pas de robots.txt (Google ne le lit qu'à la racine de thibaero278.github.io). Nom « Bluesky » (réseau social) : pas de risque juridique
  a priori, mais viser « Blue Sky France DCS » plutôt que « Blue Sky » dans Google.
- 22/10/2026 : **audit d'optimisation** (Graphify, commit 6a43aa8), rien de modifié. Points relevés, par priorité :
  1. Quota Apps Script « Properties read/write » (50 000/jour en compte gratuit) : le bot écrit LIVE toutes les 30 s (2 880/jour)
     et chaque onglet ouvert lit LIVE + DISCORD toutes les 30 s (carte : toutes les 15 s) → passer par CacheService + n'envoyer le live
     vide que toutes les ~2 min. `?format=json` relit 3 onglets Sheets à chaque visite → mettre le JSON en cache.
  2. Carte : si le relais ne répond pas au 1er chargement, elle affiche 11 faux pilotes en démo et ne réessaie plus jamais.
  3. Code mort : `refreshSeconds` (inutilisé, 30 s codé en dur dans layout.js), `discordActivityUrl`, sources fichier
     (`liveUrl/liveFile/discordFile/missionsFile` + `export_dir` du bot), `Page.html` + page HTML de `doGet` (Google Sites abandonné),
     ~~`BS_site.lua`~~ : finalement **gardé** (seul moyen d'avoir les stats d'un serveur où notre bot ne tourne pas, ex. Weefe).
  4. Grades recopiés à 3-4 endroits (RANKS Lua, `data.js`, `scores.py`) ; rafraîchissements qui tournent onglet caché (carte) ;
     nombre de membres Discord relu sur l'API publique alors que le bot l'envoie déjà ; pas de météo réelle sur la carte.
  5. Ménage local : `BlueSky-Founder-Package-*.zip` (1,4 Go, **contient le vrai token**) à sortir du dossier du projet ;
     `_design_zip/` (60 Mo) et `Site web serveur Discord Blue Sky.zip` (62 Mo) devenus inutiles.
- 22/10/2026 : **optimisations faites** (suite de l'audit, demandées par Thibaud).
  - `Code.gs` : lectures du site servies par **CacheService** (live, `?format=json` complet, token) ; live copié dans les
    propriétés au plus toutes les 5 min (secours) ; feuille relue seulement après un envoi de stats/Discord/changelog.
    Page HTML de `doGet` et `Page.html` supprimées (`doGet` sans format = petit texte). Simulé dans node : 10 envois live = 2 accès
    propriétés, 20 visites = 1. Sauvegarde : `mission\bakup\Code_2026-10-22_avant-cache.gs`. **À redéployer** (nouvelle version) par Thibaud ;
    le fichier HTML « Page » peut être supprimé de l'éditeur Apps Script.
  - Bot (plugin, toujours v1.4) : serveur DCS sans personne → live envoyé toutes les `live_idle_interval` s (120) au lieu de 30 ;
    `export_dir` supprimé. Testé avec le moteur (5 tours vide = 1 envoi ; joueur = envoi à chaque tour). Déployé ; **STOP/GO nécessaire**.
  - Site : carte relue toutes les 30 s si le serveur tourne, 2 min sinon, rien onglet caché ; relais injoignable = « Hors ligne »
    (plus de faux pilotes de démo, la carte réessaie). Rafraîchissement général : 30 s serveur allumé, 2 min serveur éteint.
    Membres / en ligne Discord : chiffres du bot (s'ils ont moins de 30 min), sinon API publique des invitations.
    Réglages morts retirés de `config.js` (`refreshSeconds`, `liveUrl`, `liveFile`, `discordFile`, `missionsFile`, `discordActivityUrl`).
    Testé en local : carte (relais réel serveur éteint + relais coupé), Discord (143 membres du bot, 0 appel API), accueil,
    événements, mission introuvable, aucune erreur console.
  - Ménage : `BlueSky-Founder-Package-*.zip` déplacé dans `jeux\dcs\Archives Blue Sky (confidentiel)\` ;
    `_design_zip\` et `Site web serveur Discord Blue Sky.zip` mis à la corbeille.
  - Grades (3 copies) et météo de la carte : laissés tels quels (choix de Thibaud).
- 22/10/2026 (après-midi) : **« En vocal maintenant » ne s'affichait jamais** (page Discord). Le site (commit 6dcaf1d) attendait
  `voiceLive` dans les données Discord, mais le plugin ne l'envoyait pas. Ajouté au plugin (toujours v1.4) : `voice_live()`
  (nom du salon, nombre de connectés hors bots, depuis quand le salon est occupé, lien ; aucun pseudo ; salon AFK exclu),
  envoi groupé `voice_delay` s (30) après chaque entrée/sortie de vocal via `push_soon`, en plus de l'envoi des 15 min.
  « Depuis » repart de l'heure de démarrage du bot pour les salons déjà occupés à ce moment. Testé hors bot (salons simulés :
  entrée, AFK, salon avec bot seul, sortie). Déployé (`Install-BlueSkyPlugin.ps1`) ; **STOP/GO nécessaire**.
  `Circuit-Blue-Sky.pdf` (schéma complet du circuit, 18 p.) est à la racine du dépôt, non suivi : ne pas le committer.
- 31/10/2026 : **`troll.ogg` jouait en quittant le slot** (DCS envoie Dead/PilotDead pour l'avion retiré). Son retiré de
  `OnPlayerDeath` : il ne joue plus qu'au train cassé sur PA (une vraie mort ne le joue plus non plus).
  Sauvegarde `mission\bakup\script Caucase 2026-10-31_1541.lua`. **Validé en jeu par Weefe.**
- 03/11/2026 : **carte, atterrissages, SRS de l'hôte**.
  - Carte : silhouettes d'origine de tar1090 (ADS-B Exchange, GPL v2+, sélection dans `web/js/markers.js` avec la source),
    à la place des dessins maison (les porte-avions restent dessinés maison). Trajectoire lissée (Chaikin). Fiche d'un joueur = ses stats (grade, points,
    heures, victoires, appontages, atterrissages). Aérodromes : barre diagonale. Pseudo de la fiche moins serré.
  - `script Caucase.lua` : compteur `landings` (atterrissage sur base terrestre, même endroit que la musique PA.ogg),
    affiché au message d'arrivée et au kneeboard des scores. Sauvegarde `bakup\script Caucase_2026-11-03_avant-atterrissages.lua`.
    **Intégré dans la .miz du MSI** (`Saved Games\...\Blue sky multi\`, ancienne .miz dans `bakup\..._2026-11-03_00-33-48.miz.bak`) :
    elle contenait encore la version du 18/10 (sans grades), elle a maintenant la v2 complète. .miz déposée dans FICHIERS pour Weefe.
  - `Code.gs` : colonne `landings` / « Atterrissages » (en-têtes réécrits à chaque envoi). **À redéployer.**
  - SRS : le serveur SRS démarre bien, mais SRS n'envoie l'auto-connexion qu'aux joueurs qui rejoignent, jamais à l'hôte (id 1).
    `callbacks.lua` (plugin bluesky) lance le client SRS de l'hôte à `onSimulationStart` (srs.dll du mod DCS-SRS, 127.0.0.1:5002).
    Pas testé en jeu. Le hook auto-connexion de DCSServerBot n'est posé que si le bot démarre DCS lui-même.
  - Constat : `publish_stats` n'envoyait que le Scores.lua du serveur concerné et Code.gs écrase la feuille → quand Weefe
    hébergeait, ses scores remplaçaient ceux du MSI sur le site. Réglé par la fusion ci-dessous.
- 03/11/2026 : **scores fusionnés sur R2D2** (plugin bluesky v1.5, idée de Weefe adaptée : R2D2 au lieu de Google).
  - Tables `bluesky_scores` (total par pilote) et `bluesky_scores_base` (dernier Scores.lua lu par serveur), migrées sur R2D2.
  - Chaque lecture d'un Scores.lua ajoute au total ce que ce serveur a gagné depuis sa lecture précédente (une baisse
    n'enlève rien) ; un serveur jamais lu = import au **maximum par stat** (sans annonce de promotion). Base gardée en
    Postgres : ce qui est fait pendant une coupure de R2D2 est rattrapé. Site, `/pilote`, `/classement`, `-stats` = total.
  - En jeu : quand le script de mission est chargé (`scoresReady` dans bsGetLive), le bot envoie le total
    (`bsSetScores` → mission.lua remplace `Scores` et appelle `SaveScores`), confirmé par `scoresSynced` ; sans
    confirmation en 60 s ou mission finie : base d'avant remise, renvoi au tour suivant.
  - Testé hors bot (faux serveurs/base/DCS : départ au max, gains simultanés, envoi perdu, redémarrage de R2D2) et Lua (lupa).
    Première lecture réelle du MSI faite (22 pilotes importés). Pas encore vu : le serveur de Weefe lu par R2D2, l'envoi du total en jeu.
  - Sauvegarde du plugin d'avant : `~/backups/bluesky-plugin-avant-fusion-20261103.tgz` sur R2D2.
  - Suppression RGPD : étape SQL ajoutée dans `CONFORMITE.md` § 5 (sinon le pilote revient).
- 03/11/2026 : **Scores.lua de Weefe importé dans celui du MSI** (stats seulement : maximum par stat, grades du MSI gardés,
  « Player »/« Joueur » ignorés). 22 → 24 pilotes (MR WHITE, noxi), 1074 points, déjà repris par R2D2.
  Sauvegardes : `bakup\Scores_MSI_2026-11-03_avant-fusion-weefe.lua` et `bakup\Scores_Weefe_2026-11-03.lua`.
  Doublons de pseudo non fusionnés (ex. « Napster 1-1 | Lixx » / « Napster1-1 | Lixx »).
- 03/11/2026 : **SRS de l'hôte, vol en cours sur la carte, confidentialité, icône Google**.
  - SRS (logs client/serveur + bot) : le client de l'hôte était lancé à `onSimulationStart`, mais le serveur SRS (démarré par
    le bot avec la mission) n'écoute qu'après ~10 s (essai UPnP, `UPNP_ENABLED=true` dans `Config\SRS.cfg`) → refusé.
    Le serveur SRS s'arrête aussi en fin de mission et quand le bot est arrêté (STOP) : sans bot, pas de SRS.
    `callbacks.lua` attend maintenant que le port 5002 réponde (essai toutes les 2 s, 3 min max) avant de lancer le client.
    Testé hors jeu (lupa). Sauvegarde `mission\bakup\callbacks_2026-11-03_avant-attente-srs.lua`.
  - Carte : `mission.lua` envoie `flight` par joueur en vol (durée, points, ravitaillement, kills A/A, A/S, A/M en attente,
    lus dans `Flights` de `script Caucase.lua`) ; la fiche du joueur l'affiche (sans titre). Fiche allégée à la demande de
    Thibaud : grade = insigne à côté du pseudo, stats totales = points et heures seulement (plus de victoires, appontages, atterrissages). Testé dans le navigateur
    avec un faux relais. Relais (Code.gs) inchangé : il garde le JSON tel quel.
  - Plugin déployé : moteur local, R2D2, `partage/maj` (Weefe). **STOP/GO nécessaire** sur le MSI, MAJ chez Weefe.
  - `confidentialite.html` (3/11) : stats additionnées entre serveurs, atterrissages, vol en cours et trajectoire sur la carte,
    stockage sur un serveur personnel du fondateur en France. Sauvegarde `mission\bakup\confidentialite_2026-11-03.html`.
  - Icône grise dans Google : `https://thibaero278.github.io/` (racine) renvoie 404. Google prend l'icône et le nom du site
    (« GitHub Pages documentation ») sur la page d'accueil de l'hôte, pas sur `/blue-sky-france/`. Page racine préparée dans
    `serveur BS\racine-github-io\` (à publier dans un dépôt `thibaero278.github.io`). Favicon des pages passé à
    `icon-192.png` (Google veut un carré multiple de 48 px ; `ecusson.png` fait 800 px).
- 03/11/2026 : **menu STATISTIQUES par joueur + message d'accueil** (`script Caucase.lua`, chantiers 1 et 2 ci-dessous).
  `ForEachGroupPlayer` : « Mes scores » et « Echelle des grades » envoient à chaque joueur du groupe **ses** stats
  (`outTextForUnit`) ; Top 10 toujours au groupe. Sous-menu GRADES et `SetPlayerGrade` supprimés, « (ROOKIE) » retiré de « Mes scores ».
  Accueil dans `ScoreMenuHandler:OnEventBirth` (15 s, au joueur seul, à chaque apparition).
  Testé hors jeu (lupa, Lua 5.1, faux MOOSE : groupe de 2 joueurs + 1 place vide, accueil). **Pas testé en jeu.**
  Sauvegarde `bakup\script Caucase_2026-11-03_avant-menu-par-joueur.lua`. Injecté dans la .miz du MSI
  (`Saved Games\DCS\Missions\multi\Caucasus\Blue sky multi\`, + copie libre du script à côté), ancienne .miz :
  `bakup\Blue Sky Multi-joueur DAY_Caucasus_2026-11-03_11-55-38.miz.bak`. **Validé en jeu par Thibaud** ; .miz déposée dans FICHIERS pour Weefe.
- 03/11/2026 : **fusion des pseudos par UCID** (plugin bluesky, version laissée à 1.5 : pas de nouvelle table).
  - `bluesky_scores` reste **par pseudo** (c'est lui qui est fusionné, logique inchangée). Le regroupement est une vue :
    `sc.aliases` (tables `players` + `players_hist` de DCSServerBot : pseudo → pseudo actuel du même UCID ; pseudo porté
    par plusieurs UCID = ambigu, pas touché), `sc.group` (somme, max pour `maxFlightTime`). Utilisé par le site, `/pilote`,
    `/classement`, `-stats`, le fil des promotions. Alias relus à chaque tour de `stats_loop` (60 s).
  - En jeu : `sc.for_mission` = total regroupé sous le pseudo actuel + **anciens pseudos remis à 0** (`bsSetScores` ne
    retire pas de pilote du fichier : sinon recomptés en double). Ce qui est envoyé devient la base du serveur.
  - **L'hôte n'avait pas d'UCID en base** (DCSServerBot ignore l'id 1, `Player.prep`) : `record_host` l'enregistre dans
    `players` avec la même requête que le moteur, dans `live_loop`, avant l'envoi du total.
  - Constat au déploiement : `players` était **vide** (personne n'avait encore rejoint en client, seuls les hôtes jouaient)
    → aucun regroupement tant que les joueurs ne se sont pas connectés une fois avec le bot en marche.
  - Testé : simulation (renommage, envoi en jeu, gains sous le nouveau puis l'ancien pseudo, pseudo ambigu, sans alias =
    comportement d'avant) + aperçu lecture seule sur les vraies données de R2D2. Déployé sur R2D2 (bot redémarré, aucune
    erreur), moteur du MSI, `partage/maj` pour Weefe. Sauvegardes : `~/backups/bluesky-plugin-avant-ucid-20261103.tgz`
    et dump de la base du 03/11 midi sur R2D2. **Pas encore vu en réel** : un joueur qui change de pseudo.
- 03/11/2026 : **suppression RGPD en une commande** : `/supprimer_pilote pseudo` (DCS Admin, confirmation oui/non) efface
  du total tous les pseudos du même UCID, republie le site, trace dans l'audit. Avant, un serveur oublié dans la procédure
  manuelle faisait revenir le pilote avec toutes ses stats.
  - `sc.merge` : un pseudo absent du total mais présent dans la base d'un serveur (= supprimé) est ignoré tant qu'il ne
    gagne rien ; s'il rejoue, seuls les nouveaux gains comptent.
  - `push_scores` : base du serveur = ancienne base + envoi (les supprimés y restent), et liste `remove` envoyée à la
    mission → `bsSetScores(json, removeJson)` (`mission.lua`, `lua/commands.lua`) les retire de `Scores.lua`.
    Compatible avec un agent pas à jour (argument ignoré, fichier nettoyé plus tard).
  - Testé : simulation (fichier pas nettoyé, envoi, retour du joueur, ancien agent) + Lua (lupa). Déployé R2D2 (aucune
    erreur), moteur du MSI, `partage/maj`. Sauvegarde `~/backups/bluesky-plugin-avant-rgpd-20261103.tgz`.
    **STOP/GO du MSI nécessaire** pour les fichiers Lua. Commande pas encore utilisée en réel.
  - `CONFORMITE.md` § 5 réécrit.
- 03/11/2026 : **slots dynamiques des bases ignorés par le script** (vol de Thibaud en F-5E-3_FC dynamique à Kobuleti,
  mission BAD NIGHT : aucun message). Cause : DCS n'a envoyé **aucun décollage** (absent du debrief.log) → pas de vol en
  cours → atterrissage ignoré ; l'apparition reposait sur `EventData.IniUnit` de MOOSE, souvent vide pour ces avions.
  Les deux missions (DAY et BAD NIGHT) ont le spawn dynamique sur 29 bases. Corrigé dans `script Caucase.lua` :
  apparition et menu F10 par les objets DCS (`IniDCSUnit`, groupe ajouté à MOOSE par `_DATABASE:AddGroup`),
  `GroupPlayerName` / `ForEachGroupPlayer` lisent les unités dans DCS, **détection de décollage de secours** toutes les 5 s
  (joueur en l'air sans vol en cours, pas dans les 10 s après la fin d'un vol), et un vrai Takeoff ne remet plus à zéro
  un vol déjà lancé. Testé hors jeu (lupa : slot dynamique sans IniUnit ni Takeoff, rebond, groupe à 2 joueurs).
  Sauvegarde `bakup\script Caucase_2026-11-03_avant-slots-dynamiques.lua` ; injecté dans les 2 .miz (anciennes dans `bakup\`).
  **Validé en jeu par Thibaud** (03/11). Les 2 .miz (DAY + BAD NIGHT) déposées dans FICHIERS pour Weefe.
- 03/11/2026 : **poussé sur GitHub** (plugin, script, docs ; fichiers jamais suivis de `bot BS/` laissés hors dépôt) puis
  **historique Git nettoyé** (`git filter-repo --replace-text`) : IP publique, MAC, IP de la box et IP locales remplacées par
  « (masqué) » dans tous les commits, push forcé (0 fork). Contenu final identique (même arbre). Sauvegarde de l'ancien
  historique : `serveur BS\sauvegarde-git-blue-sky-france_2026-11-03.git` (contient encore ces données, hors dépôt).
  Purge du cache GitHub des anciens commits (756f466, 249fa05, 284f85d) demandée au support : **ticket #4945116**
  (03/11, réponse attendue par mail). Supprimer la sauvegarde locale une fois le ticket clos.
  Hôte : l'UCID passe désormais par l'événement `bsHost` (lua/commands.lua → listener) ; le 1er essai (`server.get_player(id=1)`)
  ne marchait pas, le moteur ignorant l'hôte aussi en mémoire. **Vérifié** : `[ BS ]Thibaud | Breakdown` est dans `players` (03/11).
  - Carte : **trajectoire colorée selon l'altitude** (comme ADS-B Exchange) : orange au sol → vert 10 000 ft → cyan 20 000
    → bleu 30 000 → violet 40 000 ft et plus. Chaque point de trajectoire du bot porte l'altitude (`[lat, lon, alt ft]`,
    `update_trails`) ; les anciens points sans altitude restent dorés. Testé en local avec un faux vol. `commands.py` déployé sur R2D2 (bot redémarré, 0 erreur).

- 03/11/2026 (nuit) : **SRS toujours KO, trajectoire, classement, bannière Événements**.
  - SRS : le nouveau `callbacks.lua` était bien installé (01:34) mais DCS tournait depuis 01:03 : les hooks ne sont chargés
    qu'au **démarrage de DCS**, l'ancien code tournait encore (client lancé avant le serveur SRS). Il faut fermer DCS en entier.
    `UPNP_ENABLED=false` mis dans `Saved Games\DCS\Config\SRS.cfg` du MSI (CGNAT : UPnP inutile, retardait le serveur de 10 s),
    sauvegarde `mission\bakup\SRS_2026-11-03_avant-upnp-off.cfg`. Serveur SRS = `C:\Program Files\DCS-SimpleRadio-Standalone\
    ServerCommandLine-Windows\`, lancé et arrêté par le bot avec la mission (port 5002).
  - Trajectoire gardée après l'atterrissage jusqu'au décollage suivant (bot `update_trails` + `carte.js`), effacée à la
    déconnexion. Testé hors bot. `commands.py` déployé sur R2D2 (bot redémarré, 0 erreur) et `partage/maj`.
    `confidentialite.html` mise à jour en conséquence.
  - Classements : colonne Atterrissages, tri par Atterrissages et par Morts (bouton et en-tête cliquable). Testé en local.
  - Page Événements : la carte « Prochain vol » prend la bannière de l'événement Discord (B-52 si aucune), comme l'accueil.
    Publié (commit 4d41692).
  - Garde-fou quota Apps Script (`carte.js`) : relais lent (> 3 s) → intervalle de la carte doublé jusqu'à 60 s, relais rapide →
    divisé par deux jusqu'à 5 s ; relais en erreur → « hors ligne », relu toutes les 2 min. Testé avec un relais lent simulé (5 → 10 s).

- 03/11/2026 (soir) : **FICHIERS / MAJ en 403 chez Weefe**. Tailscale s'est mis à jour sur R2D2 à 6 h 23 ; depuis, Docker
  présentait les clients du partage avec l'adresse `172.18.0.1` au lieu de leur IP Tailscale et `partage.conf` refusait tout.
  Le conteneur `partage` tourne maintenant en `network_mode: host` (nginx écoute 8099 directement, vraie IP du client).
  Vérifié : Tailscale → 200, réseau local → 403. Sauvegardes `~/backups/*.avant-partage-host-20261103`.

- 03/11/2026 (soir) : **Mode Blue Sky** (demande de Thibaud). Choix : ouvert à tous ; activable **au sol seulement** ;
  coupé à l'atterrissage, à la mort / au crash / à l'éjection, au changement de slot, par le bouton, et à chaque apparition.
  - Mission : menu F10 **MODE BLUE SKY** (Activer (au sol) / Desactiver), table `BSMode`, champ `bsFlightTime` dans Scores.lua
    (temps du vol ajouté à la fin du vol, y compris s'il finit par une mort ; « Desactiver » en vol compte le temps déjà volé).
    Le clic vaut pour tous les joueurs du groupe (DCS ne dit pas qui a cliqué). Ligne dans « Mes scores », « Top 10 heures
    Blue Sky », rappel dans le message d'accueil. Sauvegarde `bakup\script Caucase_2026-11-03_avant-mode-bluesky.lua`.
    Testé hors jeu (lupa, faux DCS/MOOSE : 7 cas). **Pas testé en jeu.** Injecté dans les 2 .miz (DAY de `Saved Games\…\Blue sky multi\`,
    BAD NIGHT reprise du partage R2D2 et rangée dans `mission\`) ; anciennes en `bakup\*_2026-11-03_19-52-53.miz.bak`.
  - Plugin : `lua/mission.lua` envoie `bs: true` pour la carte ; `/pilote` (Heures Blue Sky) et `/classement` (critère Heures Blue Sky).
  - Site : F-18 aux couleurs Blue Sky sur la carte pour les pilotes en mode (livrée « Blue Sky Aerobatics » dessinée par Thibaud :
    `web/assets/f18-bluesky.svg` = original (PNG dans un SVG), `f18-bluesky.webp` 160 px = ce qu'affiche la carte), « Mode Blue Sky »
    dans la fiche ; colonne et tri « Heures Blue Sky » + ligne dans la fiche pilote (Classements). Testé en local (faux live).
  - `Code.gs` : colonne `bsFlightTime`. **À redéployer** (sinon le site affiche 0).
    04/11 : constaté que le relais en ligne ne renvoie toujours pas `bsFlightTime` → « H. Blue Sky » = 0 pour tous.
    Thibaud doit faire Déployer → Gérer les déploiements → ✏️ → nouvelle version. Site : `fmt.h1` affiche « < 0,1 »
    au lieu de « 0 » pour un temps non nul sous 3 min (le vol test de Weefe, 1 min 40, aurait sinon affiché 0).
  - Déployé le 03/11 au soir : site (commit 04ea838), plugin sur R2D2 (bot redémarré, 0 erreur ; sauvegardes
    `~/backups/*.avant-mode-bluesky-20261103`), `partage/maj` (2 copies du plugin) et les 2 .miz dans `partage/fichiers`.
    Reste : Thibaud STOP → GO sur le MSI, Weefe FICHIERS / MAJ + STOP → GO + .miz dans ses Missions, test en jeu.
  - ⚠️ Réenregistrer la mission dans l'éditeur DCS y remet l'ancien script (vu le 03/11 à 21 h 21) : recharger le
    « DO SCRIPT FILE » avant d'enregistrer, ou faire réinjecter le script.

- 04/11/2026 : **Durée de la mission sur la carte + multi-équipage** (après une grosse session sur le serveur).
  - Carte : case « Mission lancée depuis » (`uptime` = `current_mission.real_time` de DCSServerBot, temps réel pauses comprises,
    relevé au keep-alive, à ~1 min près ; le site avance l'horloge entre deux envois).
  - Multi-équipage (Apache, F-14…) : DCS n'envoie les événements qu'au nom du pilote. `lua/commands.lua` (hook) lit les places 2+
    (`getMulticrewAllParameters`, comme DCSServerBot) et les passe à la mission toutes les 5 s (`dcsbot.bsSetCrew` → `BSCrew`).
    Le script donne à **chaque place** son vol : heures, vols, kills et points entiers (validés à l'atterrissage), atterrissages,
    appontages, morts, teamkills, ravitaillement, mode Blue Sky (le clic vaut aussi pour l'équipage). Place montée en vol :
    vol démarré à la détection suivante (5 s) ; place quittée en vol : vol fermé, temps compté, kills perdus. Messages et son
    restent ceux du pilote (même écran). Sans le bot, l'équipage ne gagne rien (comme avant). Carte : « Pilote + Gunner ».
  - Sauvegarde `bakup\script Caucase_2026-11-04_avant-multi-equipage.lua`. Testé hors jeu (lupa : 7 cas mode Blue Sky + 4 cas
    équipage). **Lecture des places côté DCS pas testable hors jeu** (protégée par pcall). **Pas testé en jeu : à tester à deux.**
    Injecté dans les 2 .miz (anciennes en `bakup\*_2026-11-04_02-01-47.miz.bak`).
  - Déployé le 04/11 (2 h) : R2D2 (bot redémarré, 0 erreur ; sauvegardes `~/backups/*.avant-equipage-20261104`),
    `partage/maj` (2 copies) et les 2 .miz dans `partage/fichiers`. Site : commit 2029f62.
    Reste : STOP → GO (MSI et Weefe), Weefe FICHIERS / MAJ + .miz, **test à deux dans un Apache**.
  - 05/11 : bug vu sur la carte après le vol Apache Dex + Weefe : un F-14 au sol affichait « DEX … + Weefe » avec la trace
    de l'Apache alors que Dex était parti. Causes : DCS garde parfois l'ancien pilote dans `getPlayerName()` des multi-places,
    et la trace était rangée par pseudo (suivait le pilote dans un autre avion). Corrigé : `BSCrew` contient maintenant
    **tous** les occupants vus par le serveur (pilote en premier) et la carte n'affiche que ça (avion sans occupant réel = caché) ;
    la trace repart de zéro au changement de type d'avion (`commands.py`), zoom carte max 18. Site : commit 6e0d96e.
    Déployé le 05/11 : R2D2 (bot redémarré, BlueSky chargé, 0 erreur ; sauvegardes `~/backups/*.avant-fantome-20261105`),
    `partage/maj` (2 copies). Reste : STOP → GO sur le MSI, Weefe FICHIERS / MAJ + STOP → GO. Pas testé en jeu.
  - 05/11 soir : session de 2 h sur « Weefe le GOAT » : IA visibles mais **0 joueur** dans presque tous les relevés (log R2D2).
    Cause probable : le filtre strict ci-dessus (avion absent de `BSCrew` = caché). Remplacé par un filtre prudent : nom DCS
    gardé par défaut, avion caché seulement si son pilote est vu assis dans un autre avion. Déployé R2D2 + `partage/maj`
    (sauvegarde `~/backups/lua_mission.lua.avant-prudent-20261105`). Reste : Weefe FICHIERS / MAJ + STOP → GO, MSI STOP → GO.

- 05/11/2026 : **Section « Les records » sur la page Classements** (site seul, phase 1).
  - 11 records tirés des scores existants (points, heures, vol le plus long, heures Blue Sky, kills air/sol/mer, appontages,
    atterrissages, vols, ravitaillement) : pilote en tête + valeur, clic = fiche pilote. Égalité : le premier trouvé garde le record.
  - 5 cases vides « Pas encore de record » en attente de la **phase 2** (script de mission + `scores.py`, pas commencée) :
    champs attendus dans Scores.lua `maxKillsFlight`, `maxKillDistance` et `minKillDistance` (m, reprendre `shooterDist`
    déjà calculé au kill), `maxAltitude` (m, affichée en ft), `maxSpeed` (m/s, affichée en km/h).
    Côté bot : les ajouter à `MAX_FIELDS` ; `minKillDistance` doit garder le **plus petit** (cas à coder dans `merge`).
    `data.js` les lit déjà (max/min aussi pour la fusion des pseudos). Ces records partent de zéro (pas d'historique).
  - Abandonné : avion le plus joué (trop de travail : champ non numérique dans Scores.lua).
  - Phase 2 commencée le 05/11 : **`maxKillsFlight` codé** (record mis à jour dans `CommitFlightKills`, donc seulement pour les
    kills validés à l'atterrissage), ajouté à `MAX_FIELDS` du bot. `Code.gs` a déjà les **5** colonnes de records
    (un seul redéploiement Apps Script pour toute la phase 2). Convention : **0 = pas encore de record** (y compris pour
    `minKillDistance`, que `data.js` traite comme vide). Sauvegarde `bakup\script Caucase_2026-11-05_avant-record-kills-vol.lua`.
    Testé hors jeu (lupa : syntaxe + calcul du record ; fusion du bot). **Pas encore déployé** : script à réinjecter
    dans les 2 .miz, `scores.py` sur R2D2, `Code.gs` à redéployer, site à pousser. Restent à coder : distances, altitude, vitesse.
  - 06/11 : **`maxKillDistance` et `minKillDistance` codés**. Distance avion-cible au moment du kill (même `Distance2D`
    que le message en jeu, en m, arrondie, au moins 1 m), sans repli sur l'impact. Rangée dans le vol (`killFar` / `killNear`)
    puis validée avec les kills (`CommitFlightKills`) : vol crashé = distances perdues, comme les points. Chaque membre
    d'équipage a la même distance. Bot : `MIN_FIELDS` + `best()` dans `scores.py` (plus petit non nul ; utilisé par
    `merge` et `group`). Vérifié : `dcsbot.bsSetScores` recopie tous les champs, donc le total renvoyé en jeu garde les records.
    Testé hors jeu (lupa + fusion du bot). Même sauvegarde que ci-dessus. **Toujours pas déployé.** Restent : altitude, vitesse.
  - 06/11 : **`maxAltitude` et `maxSpeed` codés** → phase 2 entièrement codée. Nouvelle boucle `SampleFlights` (toutes les 1 s,
    sous pcall) : pour chaque joueur en l'air, altitude au-dessus de la mer (`getPoint().y`, m) et vitesse sol
    (norme de `getVelocity()`, m/s), rangées dans le vol de chaque membre d'équipage. Validées dans `CloseFlight` comme le
    vol le plus long, donc **gardées même si le vol finit en crash ou éjection** (différent des kills). Site : ft et km/h.
    Ajoutées à `MAX_FIELDS`. Testé hors jeu (lupa avec unités simulées + fusion du bot).
    **À déployer d'un coup** : script dans les 2 .miz, `scores.py` sur R2D2 (bot redémarré), site poussé
    (`data.js`, `classements.html`), et **Thibaud** : coller `Code.gs` dans Apps Script et redéployer. Puis test en jeu.
  - 06/11 : **« RECORD BATTU » en jeu + date des records**.
    - Script : `SetRecord(pilote, s, champ, valeur)` (avant `PlayerFromEvent`) remplace les mises à jour des 6 records
      (vol le plus long, kills en un vol, kill loin / proche, altitude, vitesse). Si le pilote bat le **record du serveur**
      (meilleur de la table `Scores` de la mission), message à tous 12 s : `*** RECORD BATTU ***` / record : pilote /
      valeur / `(ancien : … par …)`. Pas d'annonce pour un tout premier record (évite le spam au déploiement).
      Pas sur Discord (choix de Thibaud, pour l'instant). Avec équipage : une annonce par membre.
    - Date : posée par le **bot** (`merge`, champ `<record>At` = AAAAMMJJ en nombre, pour que Sheets ne le transforme pas),
      seulement quand le record perso monte, jamais au premier import d'un serveur. Les anciens records n'ont pas de date.
      `group` : la date suit le pseudo qui détient le record. Pas écrite dans Scores.lua (la mission l'ignore).
      `Code.gs` : 6 colonnes de dates en plus. Site : « valeur · depuis le JJ/MM/AAAA ».
    - Testé hors jeu : annonces (lupa, 3 cas + 2 sans annonce), dates du bot (battu / inchangé / premier import / pseudos
      regroupés), lecture des dates par `data.js` (node). **Pas déployé.**
  - **Déploiement commencé le 06/11 vers 0 h 15, arrêté à la demande de Thibaud (Weefe jouait)** :
    - ✅ script injecté dans les 2 .miz : `Saved Games\DCS\Missions\multi\Caucasus\Blue sky multi\…DAY…miz` (celle du MSI)
      et `mission\…BAD NIGHT…miz` ; anciennes en `bakup\*_2026-11-06_00-12-46.miz.bak` ; `script Caucase.lua` recopié
      à côté de la .miz du MSI. (`mission\…DAY…miz` du dépôt date du 19/10, pas utilisée.)
    - ✅ `scores.py` sur R2D2 (sauvegarde `~/backups/scores.py.avant-records-20261106`), moteur local du MSI, et
      `partage/maj` (2 copies). Le bot R2D2 **a été redémarré** pendant que Weefe jouait (Thibaud a dit de continuer) :
      BlueSky chargé, 0 erreur, le serveur de Weefe s'est reconnecté seul et ses scores sont relus.
    - ✅ les 2 .miz dans `partage/fichiers` ; site poussé (même commit que cette ligne).
    - ❌ reste : **Thibaud** : redéployer `Code.gs` (Déployer → Gérer les déploiements → ✏️ → nouvelle version),
      sinon les nouveaux records et leurs dates restent vides sur le site ; STOP → GO sur le MSI.
      **Weefe** : FICHIERS / MAJ + STOP → GO + nouvelle .miz dans ses Missions. Puis test en jeu.

## Prochaines étapes (état au 03/11/2026)
1. ✅ `Code.gs` redéployé le 03/11 : les atterrissages arrivent sur le site (vérifié : 3 pour « [ BS ]Thibaud | Breakdown »).
2. **Thibaud** : STOP → GO sur le MSI puis lancer la mission, et vérifier en jeu :
   - ✅ client SRS de l'hôte : **validé par Thibaud le 03/11** (après redémarrage complet de DCS) ;
   - la fiche « Vol en cours » sur la carte du site une fois en vol ;
   - le compteur d'atterrissages (message d'arrivée, kneeboard des scores, RShift+K) ;
   - le total fusionné arrive dans la mission (`BlueSky : scores fusionnes recus de R2D2` dans `dcs.log`) ;
   - la carte live avec une mission lancée (envoi toutes les 2 min serveur vide, 30 s avec des joueurs).
3. **Weefe** : FICHIERS / MAJ puis STOP → GO ; copier la nouvelle .miz (dans `Recus de Thibaud\`) dans ses Missions
   (version du 03/11 midi : menu par joueur + accueil ; MAJ plugin : fusion UCID).
   Ensuite, vérifier sur R2D2 que son serveur est lu (`bluesky_scores_base` doit avoir une 2e ligne).
4. Retester rapidement les heures complétées (atterrir puis crasher → seul le total doit bouger).
5. **Search Console** (prévu vers le 29/10, pas fait à ma connaissance) : rapports « Pages » et « Sitemaps » (doit être vert).
   Vérifié le 23/10 côté code : pas de page orpheline, doublons couverts par les `canonical`. Lien Instagram du pied de page =
   page d'accueil d'Instagram (pas de compte renseigné).
6. **Icône Google** : dépôt public `thibaero278.github.io` créé par Thibaud le 03/11 (contenu de `serveur BS\racine-github-io\`),
   page en ligne, 2e propriété Search Console `https://thibaero278.github.io/` validée par fichier HTML
   (**ne jamais supprimer le fichier `google….html` de ce dépôt**). Indexation demandée le 03/11 : reste à attendre
   (jours à semaines) que Google affiche l'écusson et « Blue Sky France ». Contrôler vers le 17/11 en cherchant « blue sky dcs ».
7. Doublons de pseudo : réglés par UCID (03/11) dès que le joueur se connecte avec le bot en marche. À vérifier plus tard :
   `players` se remplit (clients) et l'hôte y apparaît après une mission ; un ancien pseudo sans UCID reste séparé en jeu
   (le site garde `pilotAliases`).

Fait depuis (retiré de la liste) : Apps Script déployé et relais branché (19/10), carte live et activité Discord par le bot,
publication des missions testée en réel (21/10), dépôt ajouté dans Graphify, .miz v2 envoyée à Weefe (03/11).

## Chantier décidé le 03/11/2026 (grill-me avec Thibaud), dans cet ordre
Avant de toucher au script, faire une sauvegarde dans `mission\bakup\`.
Déjà validé en jeu par Thibaud le 03/11 : vol en cours sur la carte, compteur d'atterrissages, total fusionné R2D2, heures complétées.
1. ✅ codé le 03/11, à tester en jeu. **Menu STATISTIQUES partagé** (bug) : 3 groupes de la .miz ont 4 places joueur ; menu et messages sont par groupe
   (`ToGroup`) et « Mes scores » montre le 1er joueur du groupe. DCS ne dit pas qui a cliqué. Décision : **option B**,
   « Mes scores » envoie à **chaque** joueur du groupe ses propres stats (`outTextForUnit`) ; Top 10 inchangés (groupe).
   Sous-menu GRADES (ROOKIE/INTERMEDIATE/EXPERT) **retiré** : utilisé nulle part ; champ `grade` gardé dans Scores.lua.
2. ✅ codé le 03/11, à tester en jeu. **Message d'accueil** à **chaque** apparition, au joueur seul :
   `Bienvenue sur Blue Sky, <pseudo> !` / `GRADE : <grade> (<points> pts)` (pas le prochain grade) /
   `Frequences PA / tankers : sur le kneeboard` (pas de touche, chacun a la sienne) / `Tes stats : F10 > STATISTIQUES` /
   `Discord : discord.gg/zVEsRbm8h2` (lien du site, à changer si Thibaud en donne un autre).
3. ✅ codé et déployé le 03/11. **Fusion des pseudos par UCID** sur R2D2 (plugin bluesky) : regrouper les pseudos d'un même UCID (`players` +
   `players_hist` de DCSServerBot) en un pilote ; total renvoyé en jeu sous le pseudo actuel ; site = pseudo le plus récent,
   **UCID jamais publié**. Anciens pseudos sans UCID : rattachés d'eux-mêmes si le joueur revient avec le même pseudo,
   sinon `pilotAliases` du site. Tester sur une copie de la base avant la vraie.
Abandonné : notes d'appontage LSO (le LSO les affiche déjà, menu encombré pour rien).
Fait avant : annonce des promotions (« PROMOTION » à tous + fil Discord du bot).
Pas retenu pour l'instant : nouveaux modules air-air / air-sol, nettoyage automatique, kill feed.
Après modif : remettre le script dans la .miz (nom interne `l10n/DEFAULT/script Caucase.lua` depuis le 03/11).

## Chantier annoncé le 05/11/2026 : page « Blue Sky Ops » (plan seulement, rien codé)
Idée de Thibaud : un onglet qui fait changer d'univers. On quitte les couleurs Blue Sky pour du noir et du bleu nuit,
avec l'ambiance d'une salle de briefing ou d'archives militaires classées (un côté CIA, aéronautique).
- **Nom validé : Blue Sky Ops.**
- **Intro animée** (~3 s) au chargement de `web/ops.html` (pas au clic, pour marcher aussi depuis un lien direct) :
  terminal, « AUTHENTIFICATION… OK », tampon « ACCÈS RESTREINT », dossier qui s'ouvre. Bouton « Passer »,
  jouée une fois par visite, version courte si l'appareil demande moins d'animations.
- **Pas de son** (décision de Thibaud : les sons sur les sites, c'est pénible).
- **Contenu** : en-tête « DOSSIER BSO-001 », présentation et doctrine, livrets PDF, types de missions (CAP, SEAD, CAS, appontage…),
  archives des missions avec vidéos YouTube, prochaine opération (tirée de `data/evenements.js`, type « Opération »),
  comment nous rejoindre (Discord → rôle → SRS → sondage du bot). Contenu d'exemple accepté en attendant le vrai.
- **« Dernière mission effectuée »** : à trancher plus tard (on la met ou pas ; à la main ou depuis R2D2).
- **Fichiers prévus** : `ops.html`, `js/pages/ops.js`, `css/ops.css`, `data/ops.js` (édité à la main), onglet dans
  `js/layout.js`, encart sur l'accueil (comme Aerobatics), `sw.js`, `sitemap.xml`, puis les .md (CLAUDE.md maître + copies, README, CONFORMITE).
- **Points de vigilance** : vidéos YouTube en miniature, chargées en `youtube-nocookie` seulement au clic (RGPD) ;
  aucun vrai insigne militaire ni vraie mention « Confidentiel Défense », l'univers reste fictif.
- **06/11 : maquette faite en local, PAS poussée.** Fichiers créés : `web/ops.html`, `web/css/ops.css`, `web/js/pages/ops.js`,
  `web/data/ops.js` (contenu d'exemple, `demo: true`). Onglet ajouté dans `js/layout.js`. Le menu burger bascule désormais
  sous 1120 px (au lieu de 900) : avec 7 onglets la nav débordait. Versions alignées sur toutes les pages : `style.css?v=9`, `layout.js?v=8`.
  Testé dans le navigateur (intro, page, mobile 375 px). « Prochaine opération » lit le planning Discord (vide pour l'instant).
- **Reste à faire** : retours de Thibaud sur la maquette, vrais textes et vidéos dans `data/ops.js`, encart sur l'accueil,
  `sitemap.xml`, CLAUDE.md maître + copies, README, CONFORMITE (vidéos YouTube chargées seulement au clic), puis push.
- **06/11 (suite) : refonte « anti-IA » en deux variantes à comparer, PAS poussées.** Thibaud trouvait la 1re maquette trop « IA »
  (cadres fins, étiquettes mono, numérotation). Thème passé au **noir et vert vision nocturne** (plus de bleu).
  - `web/ops.html` = **planche contact** (anneau de photos autour du titre, une bande de photos par opération, liste des missions).
  - `web/ops-tuiles.html` = **tableau de tuiles** (blocs bord à bord, onglets des types de missions). En `noindex`.
  - Communs : `css/ops.css`, `js/pages/ops.js`, `data/ops.js` (photos déclarées en tête, opérations d'exemple).
    Bouton « Vision nocturne » : passe les photos de jour en vert (choix retenu dans le navigateur). `?intro=0` dans l'adresse saute l'intro.
  - Photos de Thibaud dans `web/assets/ops/` (Hornet devant la lune, pilote sous la verrière, cockpit C-130, vision nocturne, cockpit Hornet de nuit).
  - Vidéos : Thibaud a surtout des **TikTok** (champ `tiktok` des opérations, lien sortant, pas de lecteur intégré pour éviter les traceurs).
    Présentation de la livrée : https://www.tiktok.com/@_thibaero_/video/7672770407853739296 (photos de la livrée à venir).
  - Contrôlé avec l'outil design-taste-frontend (dossier `.taste-skill/`, à ne pas committer) : il reste l'icône ☰ du menu commun du site.
  - **À faire** : Thibaud choisit une variante → supprimer l'autre, puis vraies opérations/photos, encart accueil, sitemap, .md, push.

## 06/11/2026 : kneeboard « Mémo radio » (phraséologie ATC humain)
- Source : `formation/Blue_Sky_Phraseologie_ATC_Humain_Memo_Radio_Complet.pdf` (PDF de Thibaud, 21 p., guide v1.8),
  mis de côté pour la future rubrique **Formation** du site (pas encore publié, pas dans `web/`).
- **21 pages kneeboard ajoutées** (04 à 24), **une par page du PDF**, texte complet, dans `mission/kneeboard_source/kneeboard.html`,
  même style DimOn que les pages 01-03 : 04 décollage piste, 05-07 catapultage CASE I / II / III, 08 atterrissage piste,
  09-11 appontage CASE I / II / III, 12 AWACS, 13-16 JTAC (contact, 9-Line à remplir, attaque Type 2, après la passe),
  17-23 lexiques (radio-nav, AWACS, air-air, PA départ, appontage, JTAC, tir JTAC), 24 alphabet + acronymes.
  Calls écrits en `<pre class="calls">` (`ROLE|texte`), lexiques en `<pre class="gloss">` (`terme|définition`) :
  le script de la page fabrique les tableaux, bandeau et pied. Pages chargées : classe `dense` (11 à 14).
- Couleurs demandées par Thibaud : `[valeur]` et types d'avions / armes (F/A-18, Hornet, Su-27, GBU-12, AGM-65, Shilka) en **bleu** = à adapter ;
  indicatif **Weefe 1-1 / Weefe flight en vert** ; pastille contrôleur (TWR, MAR, APP, DEP, LSO, AWX, JTAC) en **bleu Blue Sky #2a5ca8** ; pilote en noir.
  Le bandeau jaune « BLUE SKY » en haut est resté jaune (comme pages 01-03).
- `generer_kneeboard.ps1` génère les 24 `BS_*.png`. Vérifié : aucune page ne déborde, bandeaux sur une ligne.
- Sauvegarde avant modif : `mission/bakup/kneeboard_2026-11-06_avant-phraseo.html`.
- **Page 01 « Comms & Nav » refaite** à partir des deux .miz (DAY et BAD NIGHT), lues directement (tâches ActivateBeacon / ICLS / Link4,
  fréquences des unités) : le script Lua ne contient aucune fréquence. Ajoutés : Essex (TACAN 2X, ICLS 1 en DAY / 2 en NIGHT),
  Kuznetsov « Ruskov » (130.00), AWACS Overlord 1-1 (251.00), drone MQ-9 Colt 1-1 FAC (251.00), indicatifs TACAN.
  **Erreurs corrigées** : ICLS Truman 22 → 20 ; Texaco 244 → 255 et Shell 255 → 246.
  À signaler à Thibaud (pas modifié dans la mission) : Truman et Stennis tous les deux en ICLS 20 ; Shell 2-1 et Arco 2-1 tous les deux
  sur 246.00 ; AWACS et drone tous les deux sur 251.00.
  Copie des PNG aussi dans `serveur BS\kneeboard\` (à refaire après chaque régénération).
  **Mise à jour 06/11 16 h** : la vraie mission DAY est `Saved Games\DCS\Missions\multi\Caucasus\Blue sky multi\` (8 Mo) ;
  celle de `site\mission\` date du 19/10 et est **périmée** (c'est elle qui donnait Essex ICLS 1 et KC-135 TKR). Page 01 alignée :
  Essex ICLS 2, KC-135 indicatif KC1, MQ-9 Colt 1-1 sur 244.00 (changé par Thibaud), Stennis **ICLS 19** (vérifié dans la .miz
  de 16 h 20). IL-78 Arco 2-1 passé sur 249.00. B-52 Buff 1-1 passé sur 111.00 (plus de doublon avec l'AWACS), pas mis sur le kneeboard.
- **06/11 16 h 27 : 24 pages injectées** dans la vraie mission `Saved Games\DCS\Missions\multi\Caucasus\Blue sky multi\Blue Sky Multi-joueur DAY_Caucasus.miz`
  (`KNEEBOARD/IMAGES/`, pour tous les avions). Archive vérifiée. Sauvegarde : `bakup\` à côté de la .miz (16-27-23).
  **La NIGHT n'existe plus** (dixit Thibaud) : rangée dans `mission\bakup\..._ancienne-version.miz`. La DAY de `site\mission\` (19/10) est périmée.
  Rappel : après une sauvegarde dans l'éditeur, relancer l'injection.
- **06/11 16 h 42 : mission DAY (avec kneeboard) envoyée à Weefe** dans `partage/fichiers/` sur R2D2 (somme de contrôle identique),
  ancienne NIGHT retirée du partage. **16 h 55 : Thibaud a resauvegardé dans l'éditeur → kneeboard effacé** ; réinjecté et renvoyé
  (somme 284e4651…). À chaque sauvegarde dans l'éditeur, il faut réinjecter. MAJ du bot : rien de neuf (mission.lua et scores.py déjà identiques sur le partage).
- (ancien) Thibaud voulait d'abord faire les kneeboards de pistes (il va montrer un modèle), puis tout injecter
  dans la mission (`ajouter_kneeboard.bat`).
- **06/11 (fin) : variante unique, épurée selon les retours de Thibaud. PAS poussée.** `ops-tuiles.html` supprimée.
  `web/ops.html` = anneau de photos autour du titre (gardé) → L'unité (texte + **la livrée** : photo, TikTok, téléchargement à venir)
  → Ce qu'on vole (CAP, CAS, SEAD, Strike, Interception ; survoler une ligne change la photo ; pas de niveaux, pas de Case I)
  → Dernière opération (photo en tuiles, plus petite, à côté du débrief) → Prêt pour le briefing (+ prochaine opération du planning).
  Supprimé à sa demande : bandes de photos par opération, bouton vision nocturne, livrets, galerie, soirée type, onglets, « réserver ».
  **Plus aucune photo de jour passée au filtre vert** (il trouve ça moche) : uniquement ses captures de nuit dans `assets/ops/` (9 photos).
  Thibaud va envoyer d'autres captures. Reste : vraie dernière opération, photos de la livrée, encart accueil, sitemap, .md, push.
- **06/11 (retouches) :** la page reste **bloquée sur l'anneau** tant qu'on n'a pas cliqué « Ouvrir le dossier » (une fois par visite,
  `sessionStorage` `bso-open`). Au clic : on traverse l'anneau (photos qui s'écartent, titre qui grossit), l'écran se ferme sur
  « Dossier BSO-001 » puis s'ouvre sur l'unité. `?intro=0` saute l'intro ET le blocage (pour les tests).
  Livrée en **deux versions** (Blue Sky Ops Visibility / Low Visibility), photos à mettre dans `data/ops.js` → `livery.versions[].photo`.
  « Ce qu'on vole » renommé « Ce qu'on fait ».
- **06/11 (suite) :** l'intro et le blocage se rejouent maintenant **à chaque arrivée sur la page** (plus de `sessionStorage` :
  le navigateur de Claude gardait la session même après fermeture de l'onglet). Intro ralentie, environ 7 s, bouton « Passer l'intro » et Échap.
- **06/11 (fin) :** tampon rouge « Accès autorisé » supprimé de l'intro (elle s'ouvre 1,4 s après la dernière ligne, ~6 s au total).
  L'écran « Dossier BSO-001 » à l'ouverture reste affiché ~1,2 s (au lieu de ~0,3 s). Thibaud valide la page ; reste les vraies données et le push.
- **06/11 : EN LIGNE** (commit db8905e) : https://thibaero278.github.io/blue-sky-france/ops.html — ajoutée au sitemap, README, CONFORMITE,
  CLAUDE.md maître + copies à jour. Reste : vraie dernière opération, photos de la livrée (2 versions), éventuel encart sur l'accueil.

## 06/11/2026 : livrées voltige téléchargeables sur le site
- Zip `Blue-Sky-Aerobatics-Livrees.zip` (437 Mo) : 9 dossiers de livrées F/A-18C à la racine + `LISEZ-MOI.txt`, `LISEZ-MOI.pdf`,
  `PROMPT POUR TON IA.txt`. Source locale : `serveur BS\livrée\New\` ; notice éditable dans `livrée\New\aide\notice.html`
  (PDF imprimé avec Edge headless, style mémo radio). Pas d'exécutable (choix de Thibaud).
- Hébergé en **Release GitHub** `livrees-voltige` du dépôt public (GitHub Pages refuse les fichiers > 100 Mo).
  Lien direct : https://github.com/thibaero278/blue-sky-france/releases/download/livrees-voltige/Blue-Sky-Aerobatics-Livrees.zip
- Bouton « Télécharger les 9 livrées » dans `web/aerobatics.html` (carte « La livrée Blue Sky »).
  **10/11 :** + bouton contour « Voir la présentation sur TikTok » juste dessous (vidéo de Weefe :
  https://www.tiktok.com/@weefe_/video/7505668783676165398). Publié le 10/11 (commit 67e08d8), vérifié en ligne.
  Push depuis WSL : `wsl.exe -e git -c "credential.helper=" -c "credential.helper=!'/mnt/c/Program Files/GitHub CLI/gh.exe' auth git-credential" push origin main`
  (sans ça, `git push` attend un identifiant et bloque).
- Bon dossier d'installation : `Saved Games\DCS\Liveries\FA-18C_hornet\` (à créer, n'existe pas par défaut).
  Pas `Program Files\...\CoreMods` (écrasé aux MAJ), pas `Saved Games\DCS\Mods` (DCS n'y lit pas les livrées).
- Mettre à jour le zip : `gh release upload livrees-voltige <zip> --clobber -R thibaero278/blue-sky-france` (même nom de fichier = même lien).
- **Blue Sky Ops fait aussi (06/11)** : `Blue-Sky-Ops-Livrees.zip` (168 Mo, 7 livrées : hight vis, low vis, Weefe, Thibaud, Dex,
  Xerion, Joshua + notice/prompt adaptés). Source : `serveur BS\livrée\livrée terminier\` (aide dans `aide-ops\`).
  Release `livrees-ops`, bouton « Télécharger les livrées » + TikTok en contour dans `web/ops.html`.
- **06/11 :** photos de la livrée ajoutées : **High Visibility** (blanc et rouge) et **Low Visibility** (gris), dans
  `web/assets/ops/livree-*.jpg`. Seules photos de jour de la page (ce sont les livrées, sans filtre).

## 07/11/2026 : nouvelle carte F10 + front russe dynamique
- **Nouvelle carte** faite par Thibaud dans l'éditeur (`Saved Games\...\Blue sky multi\…DAY…miz`, 07/11 15 h 59) : est = entraînement
  et camp bleu (tankers au menu, convois / bateaux / Mi-8 d'entraînement, PA, croix) ; zones **Dogfight** (bleus de Tbilissi-Lochini,
  rouges de Soganlug), **BVR** (rouges de Beslan, bleus de Minvody, ~45 NM avant le croisement ; Minvody sert aussi pour la HOST A/A AERA),
  Mozdok = base Blue Sky. **Frontière** Soukhoumi → Minvody → nord : difficulté croissante vers l'ouest (Gudauta strike léger, Sochi,
  SAM au centre (« SAM GG »), bateaux côtiers, Maykop SA-3, Krasnodar-Pashkovsky SAM moderne, Krasnodar-Centre AA d'époque, Top Gun Zone
  Anapa SA-10, Krymsk / Novorossiysk / Gelendzhik SA-8 / SA-22 / SA-9). HOST Naval AERA (groupe « Admiral » autour d'un Kuznetsov),
  Naval AERA non offensive, convois d'entraînement non retardés au nord des montagnes (« sochi convoie-1 » à « -6 »), zone industrielle
  (GCI-2) défendue aux manpads, pads hélico près des bases russes. Les zones dessinées (Dogfight, BVR…) sont des dessins, pas des zones
  de trigger : seules `Spawn Air`, `Spawn ENI`, `fumi red`, `fumi white` existent. `Spawn Air` a été déplacée au nord (HOST A/A AERA).
- **Codé (script Caucase.lua)**, sauvegarde `bakup\script Caucase_2026-11-07_avant-front-russe.lua` :
  - **Renforts au premier kill** (table `BASES`, rayon 8 km, une fois par mission) : premier véhicule / statique / bateau détruit
    → activation des groupes retardés. Gudauta → `Gudauta convoie` + `KA 50 gudauta` ; Sochi → `sochi convoie` +
    `hélico sochi convoie` (son escorte) + `helico sochi` ; Anapa → `hélico anapa` ; **Soukhoumi** (base bleue) → `sukumi convoie`
    (contre-attaque partie de Gudauta). Avions abattus ignorés. Nouveau convoi = une ligne dans `BASES`.
  - **Spawn ENI** (F10 AIR-AIR > Spawn ENI > Activer / Desactiver, **désactivé au lancement**) : un groupe tiré au sort apparaît
    n'importe où dans la zone quad `Spawn ENI` (Anapa–Pashkovsky–Gelendzhik) et suit sa route de l'éditeur. Une vague à la fois :
    la suivante quand chaque avion est détruit, posé, sous 15 % de carburant ou sans armement (canon seul = sans), ou après 1 h.
    10 tirages (`ENI_WAVES`) : mig29s, mig21, su33, jf17, Aérien_g-1, su34, su25, l39, tu95 + escorte 95, tu160 + escorte 160
    (bombardiers vers le SAM de Soukhoumi ; escorte respawnée à côté et retaskée en Escort, sa tâche « Follow » de l'éditeur visait le modèle).
    Les avions ENI sont aussi effacés par « Clear hostile ». Aucun message aux bleus à chaque vague (surprise), seulement à l'activation.
  - Au chargement, tout nom de groupe absent de la mission est signalé dans `dcs.log` (`BLUESKY : groupe absent de la mission`).
  - `GetSpawner(template, zone)` prend maintenant une zone MOOSE ; les hostiles gardent `ZONE:New("Spawn Air")` (cercle de 3 km au centre).
- Testé hors jeu (lupa, DCS/MOOSE simulés : renforts par base, une seule fois, avion ignoré ; vagues ENI, escorte, fin de vague, désactivation,
  limite 1 h ; 19 noms vérifiés dans la .miz du 07/11). **Pas testé en jeu.**
- **Injecté** dans `Saved Games\...\Blue sky multi\…DAY…miz` à 16 h 22 (sauvegarde `bakup\…_2026-11-07_16-22-46.miz.bak` à côté, kneeboard
  24 pages toujours présent) + copie du script à côté. ⚠️ Si Thibaud resauvegarde dans l'éditeur, réinjecter le script.
- **07/11 16 h 39** : Thibaud a resauvegardé dans l'éditeur ouvert avant l'injection → ancien script remis ; réinjecté.
  Leçon : l'éditeur réécrit le script qu'il a chargé à l'ouverture. Fermer l'éditeur avant d'injecter, puis rouvrir.
- **07/11 17 h 30, premier test en jeu** : les MiG-29 ENI sont partis droit vers la zone BVR au lieu de suivre leur route.
  Cause : la tâche CAP auto `EngageTargets` de l'éditeur n'a pas de distance max, l'IA va chercher tout bleu vu par l'A-50.
  Corrigé : `LimitEngage` borne `EngageTargets` à 60 km de la route (`ENI_ENGAGE_M`) dans les modèles MOOSE des groupes ENI
  (les hostiles du menu AIR-AIR ne sont pas touchés). Message réduit à « SPAWN ENI ACTIVE / DESACTIVE ».
  `Aérien_g-1` renommé `su27` par Thibaud ; zone `Spawn ENI` redessinée (Anapa – Krasnodar – Maykop).
  Injecté éditeur fermé (sauvegarde de la .miz de 17 h 27 dans `bakup\` à côté), kneeboard 24 pages intact.
- **À faire** : test en jeu ; convois / hélicos de renfort pour les autres bases (Maykop, Krasnodar, Pashkovsky, Gelendzhik, Novorossiysk,
  Krymsk, SAM GG) quand Thibaud les aura posés en activation retardée ; envoyer la .miz à Weefe (partage R2D2) après validation.

## 08/11/2026 : templates de slots dynamiques, points strike, interception
- **Slots dynamiques** (fait par Thibaud, validé en jeu) : waypoints pré-rentrés via un groupe Client « Template de spawn dynamique »
  + activation retardée par type et par base, relié dans l'entrepôt de la base (colonne « Modèle de groupe »). Route de base, pas la DTC.
- ⚠️ La .miz sauvegardée le 08/11 à 1 h 09 contenait de nouveau **l'ancien script** (avant `LimitEngage`) : l'éditeur était ouvert
  pendant l'injection du 07/11. À réinjecter éditeur fermé.
- **Codé (script Caucase.lua)**, sauvegarde `bakup\script Caucase_2026-11-08_avant-interception.lua` :
  - **Points strike** (`StaticPoints`) : derricks et plateforme gaz (`Oil rig`, `Gas platform`, cercle Petrol Strike) **5 pts** ;
    statiques du cercle à 27 objets (dépôt de munitions, PC, pompes… centre x -33689 / y 587156, r 969 m, repris du dessin F10)
    **2 pts** ; tous les autres statiques 1 pt (inchangé). Si le dessin bouge, mettre à jour `STRIKE_ZONES`.
  - **Interception** (F10 > INTERCEPTION > Lancer / Appel radio) : tirage dans `INTERCEPTS` (pour l'instant `Yak 40`). Alerte aux
    bleus, route au sud par les montagnes (-250000 / 680000) vers Tbilissi-Lochini, FL200, 150 m/s (~35 min). Appel radio seulement
    à 500 ft (3D) du Yak, 20 s entre deux appels, par n'importe quel bleu (DCS ne dit pas qui clique : les bleus à 500 ft sont
    les appelants). 40 % muet : 3 appels (générique, avertissement, dernier avertissement) puis TIR AUTORISÉ, il fuit bas (600 m sol)
    vers Tbilissi. 60 % répond à un appel au hasard, puis 50/50 : panne moteur → atterrissage à **Beslan** (base rouge), ou erreur de
    navigation → retour à son point de départ (10 km). Points : hostile abattu après autorisation = kill + 5 ; dérouté arrivé =
    5 pts par appelant ; tir non autorisé = 0 pt + message à tous ; Tbilissi atteint = interception ratée. Une à la fois.
- Testé hors jeu (lupa) : points strike, hostile, tir non autorisé, Beslan, frontière, ratée, détruit ; tests du front russe toujours OK.
- **Mis de côté** : onglet Missions (interception / strike / anti-navire avec points), voix IA, Tu-95 / chasseurs avec leur histoire.
- **Injecté** le 08/11 à 1 h 40, éditeur fermé (sauvegarde `bakup\…_2026-11-08_01-40-12.miz.bak` à côté de la .miz) : interception,
  points strike et `LimitEngage` présents, kneeboard 24 pages intact.
- **08/11, premier test en jeu** : marche. Thibaud a mis le Yak en « réaction aux menaces : aucune » dans l'éditeur (sinon il fuyait
  en rase-mottes dans les montagnes). Tirage panne de nav obtenu. Retours corrigés (pas encore injectés) : vitesse 150 → 190 m/s
  (il volait à ~200 kt indiqués) ; panne de nav = il demande un cap, l'appel suivant lui donne le cap vers sa frontière (calculé),
  puis il rentre et continue se poser à **Maykop-Khanskaya** ; les fins réussies ne le font plus disparaître (Beslan compris).
- Injecté le 08/11 à 2 h 08, éditeur fermé (sauvegarde `bakup\…_2026-11-08_02-08-09.miz.bak`), kneeboard 24 pages intact.
- **Menu F10 MISSIONS** (08/11) : contient INTERCEPTION (Lancer / Appel radio) et **HOST Naval AERA**, qui active une fois
  le groupe `Admiral` (porte-avions et escorte, beaucoup de bateaux : passé en activation retardée par Thibaud pour ne pas charger
  le serveur). Autres groupes à ajouter dans `NAVAL_HOST`. Pas encore injecté.
- **Tu-95** (08/11, pas encore injecté) : interception réorganisée, chaque avion a ses fonctions `call` / `tick` dans `INTERCEPTS`,
  « Lancer » tire Yak-40 ou Tu-95 au hasard. Groupes de l'éditeur : `TU95 inter` (6 Kh-555, FL300, 230 m/s) et
  `Escorte tu95 inter` (Su-27), en activation retardée. Route : nord des montagnes (-170000 / 820000) puis plein sud sur Tbilissi.
  1er appel : il ment (erreur de nav) et garde son cap. 2e appel (« demi-tour, cap X ») : 30 % il rentre (point de départ puis
  Maykop, 10 pts par appelant), 70 % il refuse et appelle le Su-27, qui part de sa position de l'éditeur, escorte le Tu-95 en
  tir interdit et passe en tir libre une fois à 2 km : TIR AUTORISÉ sur les deux (escorte abattue avant = 0 pt, puis tir autorisé
  sur le Tu-95). Tu-95 abattu après autorisation = kill + 10. À **60 NM de Tbilissi** sans demi-tour : tâche Bombing
  (arme Auto, tout) sur l'aéroport, interception ratée (environ 14 min de vol jusque-là).
- Menu MISSIONS + Tu-95 **injectés** le 08/11 à 2 h 47, éditeur fermé (sauvegarde `bakup\…_2026-11-08_02-47-27.miz.bak`),
  kneeboard 24 pages intact.
- **Retours du test Tu-95** (08/11, injectés à 12 h 09, éditeur fermé, sauvegarde `bakup\…_2026-11-08_12-09-29.miz.bak`) : plus aucune indication dans les réponses (il ment : « petit problème
  d'autopilote, nous allons changer de cap », le Su-27 reste secret jusqu'au tir autorisé) ; à 15 km de son virage vers Tbilissi,
  si l'escorte n'est pas arrivée : « l'autopilote est réglé, nous tournons ». Tu-95 à 255 m/s (quasi son maxi réel). Su-27 déplacé par
  Thibaud (x -135076 / y 746077) : il fonce sur le Tu-95 à 600 m/s (route recalculée toutes les 15 s), passe en Escort à 10 km,
  ouvre le feu à **500 m** du Tu-95 (au lieu de 2 km). Appels sur **121.5** (Guard VHF, 243.0 en UHF). Impossible de conditionner
  l'appel à la radio du joueur : un script de mission ne lit pas la fréquence d'un avion joueur.
- 08/11 à 12 h 22 (injecté éditeur fermé, sauvegarde `bakup\…_2026-11-08_12-22-10.miz.bak`) : Su-27 à pleine vitesse jusqu'à 15 km, puis vitesse du Tu-95 + 100 m/s (route recalculée à chaque
  tick), formation à 2 km au lieu de 10. Appels sur **243.0** ; `Yak 40`, `TU95 inter` et `Escorte tu95 inter` passés sur 243 AM dans la .miz.
- 08/11, retours du 2e test Tu-95 (injectés à 12 h 56, DCS fermé, sauvegarde `bakup\…_2026-11-08_12-56-52.miz.bak`) : tirage **sans répétition** (`IcptBag`, chaque avion une fois puis on repart de zéro) ;
  Su-27 créé par `SpawnFromVec3` **15 km derrière le Tu-95, dans son axe** (sa position dans l'éditeur ne sert plus), plein gaz jusqu'à 4 km ;
  plus de message à son arrivée (seule la surprise de son tir l'annonce) ; annonce du virage à 8 km (au lieu de 15).
  **Kh-555 non tirés au test** : la tâche envoyée n'avait que `point`, DCS attend `x` / `y` (comme l'éditeur) ; passé par `TaskBombing` de MOOSE,
  type d'arme missile de croisière (2097152), porté par un waypoint 3 km devant lui ; ensuite retour à son point de départ et atterrissage à Maykop (plus Beslan). Aucun avion d'interception n'est plus effacé (abattu il tombe, posé il reste).
- 08/11 à 14 h 02 (injecté DCS fermé, sauvegarde `bakup\…_2026-11-08_14-02-53.miz.bak`) : appel radio à **1000 ft** (305 m, 3D) au lieu de 500 ; Su-27 ouvre le feu à **800 m** du Tu-95 au lieu de 500 (à 500 m il plongeait dans le relief, effet à confirmer en jeu) ;
  messages radio réécrits en phraséologie (« Parlez », indicatifs `RA-87412` pour le Yak et `Strela 21` pour le Tu-95, contrôleur `BLUE SKY CONTROL`, Guard 243.0, MAYDAY).
- 08/11 à 14 h 22 (injecté DCS fermé, sauvegarde `bakup\…_2026-11-08_14-22-36.miz.bak`) : Kh-555 **tir et retour Maykop validés en jeu** ; impact visé sur le parking du terminal de Tbilissi (`aim`, X -314935, Z +896939) ; Su-27 ouvre le feu à **1500 m** (à 800 m il plongeait encore, à tester).
- 08/11, dernier retour (injecté, DCS fermé) : indicatifs **I-JAKE** (Yak) et **RF-59** (Tu-95), appels sans type ni niveau ; Kh-555 et combat du Su-27 **validés en jeu**.
  Bug : Tu-95 abattu en retraite compté en kill normal. Le tick voyait l'avion mourant (vie < 1) et fermait l'interception avant l'événement Kill ; il attend maintenant jusqu'à 120 s (`ICPT_LOST_S`), et le tir non autorisé annonce « Interception ratee ».
  Tu-95 perdu : `IcptEnd` renvoie le Su-27 se poser à Maykop (sauf s'il est au combat quand le Tu-95 tire ses Kh-555).
  Su-27 parti vers Mozdok **après avoir abattu le joueur, Tu-95 intact** : à 1500 m il sautait souvent la tâche Escort (ouverture du feu dès le tick où il passe sous 1500 m), donc plus rien à suivre après son kill. Dès qu'aucun joueur bleu n'est à moins de 20 km de lui (`TU_REJOIN_M`), il reçoit une fois la tâche Escort du Tu-95 ; rien pendant le combat, qui marche bien sans. Cause probable, à tester en jeu comme les corrections ci-dessus.
- 08/11 soir (injecté, DCS fermé) : **3e interception Su-34**, groupe `Su34 inter` (2 avions, n° 034 et 035, 243 MHz, FL270, 231 m/s), indicatif **VVS 34/35**. Alerte au lancement ; appel possible seulement hors frontière.
  Trajet rouge (franchissement puis Mineralnye). 1re interception : détour jaune par le nord et 2e sortie annoncée par le contrôleur. 2e interception : flèche verte, retour Maykop, **+15 pts** aux appelants quand ils repassent la frontière.
  Non interceptés : largage à 25 km de la cible (centre de l'aéroport), **tir autorisé après largage** (kill normal, sans bonus), fuite vers le nord puis Maykop. Tir avant largage sur l'un des deux = 0 pt et mission ratée.
  Coordonnées relevées sur une capture peinte (dessin absent de la .miz), calées sur la boîte BVR, précision environ 2 km. Non testé en jeu : largage réel de l'IA (KAB-1500Kr et charge de l'ailier), points du trajet, détection du largage par baisse de munitions (sinon délai de 180 s).
- 08/11 soir (injecté, DCS fermé) : Su-34, **vengeance** : dès que l'un des deux est abattu (autorisé ou non), le survivant passe en tir libre et attaque le joueur bleu le plus proche dans 100 km (tâche `AttackUnit`), tir autorisé sur lui ; plus de joueur à portée = retour Maykop. Le kill avant largage reste à 0 pt et « Interception ratee ». `GroupUnit` prend désormais le premier avion vivant du groupe. Non testé en jeu.
- 08/11 à 22 h 20 : **.miz envoyée à Weefe** dans `partage/fichiers/` sur R2D2 (somme de contrôle identique, version du soir avec les 3 interceptions). Fichiers du bot dans `partage/maj` déjà à jour, rien d'autre à envoyer. Reste : Weefe FICHIERS / MAJ puis .miz de `Recus de Thibaud\` dans ses Missions.
- Traînées (réglé par Thibaud à 15 °C, condensation OK en jeu) : mission à 23,2 °C au sol, soit environ -36 °C au FL300, sans doute trop chaud ; à essayer vers 10 °C (non vérifié).
- **À faire** : retester (vitesse suffisante ? Beslan ? fuite hostile à 600 m sol) ; Tu-95 : vérifier que l'IA tire vraiment ses
  Kh-555 avec la tâche Bombing (sinon essayer le type d'arme « missile de croisière ») et que le Su-27 attaque bien en tir libre.

## 09/11/2026 : corrections de bugs (après le grill-me de la liste de 37 tâches)
- `Code.gs` : déjà à jour en ligne (les 30 colonnes sortent de `?format=json`), pas de redéploiement à faire.
- **Carte, mode Blue Sky** : `sync` (`carte.js`) force `bs: !!n.bs`. Le champ est absent du JSON quand le mode est coupé et `Object.assign` gardait l'ancien `true`. Vérifié dans le navigateur (faux live : icône retirée).
- **Barre de navigation** : `serverLabel` court (« Hors ligne », « N en ligne », « Serveur vide ») et pastille masquée sous 1280 px. Vérifié à 1120, 1200, 1279, 1280, 1440 px. `?v=` montés dans les pages HTML (`style.css`, `data.js`, `carte.js`).
- **Kill loin / proche** (0 pilote renseigné sur le relais) : `GetTargetPoint` renvoyait nil quand la cible avait déjà disparu au moment du kill. Le script garde maintenant la position de la cible au dernier coup au but du tireur (`LastHit`, 30 s), ce qui sert aussi aux points des zones strike. Choix de Thibaud : distance **au tir** pour les armes suivies (`Shots`, par `id_` de l'arme : distance de la cible verrouillée, sinon position du tireur au tir → cible) ; canon : distance au moment du kill. Test hors jeu : `python tools/test_kill_distance.py`. Sauvegarde `bakup\script Caucase_2026-11-09_avant-records-distance.lua`.
- **Altitude / vitesse comptées seulement après crash ou éjection (selon Thibaud)** : cause **non trouvée**. Le message d'atterrissage s'affiche et le code passe par `CloseFlight` dans les deux cas. Ajout d'une ligne dans `dcs.log` à chaque fin de vol (`BlueSky records : fin de vol …`), à retirer une fois résolu. À faire : un vol, atterrissage, puis lire cette ligne et comparer à `Scores.lua`.
- Injecté le 09/11 à 14 h 12, DCS fermé (sauvegarde `bakup\…_2026-11-09_14-12-53.miz.bak`), kneeboard 24 pages intact. La .miz envoyée à Weefe le 08/11 n'a pas ces corrections.
- **Test en jeu du 09/11 vers 15 h** (`dcs.log` + `Scores.lua`) : 2 kills AIM-120 sur Mi-8 tirés à environ 35 km, posé à Kutaisi → `maxKillDistance` 35218, `minKillDistance` 34463, `maxKillsFlight` 2 : distances et records de kills **validés**. Les atterrissages passent bien par `CloseFlight` (ligne de log à chaque fin de vol). Non vérifié : un record d'altitude ou de vitesse **battu** au moment d'un atterrissage (28447 m / 754 m/s venaient d'une éjection, les vols posés étaient en dessous). Ligne de diagnostic gardée jusque-là.
- **Formats des records** (demande de Thibaud, 09/11) : distances en NM, en mètres sous 1 NM (1852 m) ; altitude en ft + km ; vitesse en km/h + Mach. Site (`classements.js`, `?v=12`) et script (`RECORDS`, `FormatDistance`, message de kill). Mach approché avec le son en haute altitude (295 m/s) : le vrai Mach demanderait un champ en plus (script, bot, `Code.gs`). Sauvegarde `bakup\script Caucase_2026-11-09_avant-formats-records.lua`. Script injecté le 09/11 à 16 h 20, DCS fermé (sauvegarde `bakup\…_2026-11-09_16-20-16.miz.bak`), kneeboard 24 pages intact ; site poussé le 09/11.
- **Fiche pilote** (`classements.js`, `?v=13`) : bloc « Records personnels » (7 records, date, ★ si record du serveur) ; ligne « Niveau des bots (F10) » retirée, « Vol le plus long » déplacé dans le bloc. Vérifié en local.
- **Kills air-air / air-sol séparés** (09/11, choix de Thibaud : 4 records) : `maxKillDistance` / `minKillDistance` = **air-air** (seul le Mi-8 du 09/11 y figurait) ; nouveaux `maxKillDistanceAS` / `minKillDistanceAS` = air-sol, bateaux compris. Script, `scores.py`, `Code.gs` (4 colonnes en fin), `data.js`, `classements.js`. Sauvegarde `bakup\script Caucase_2026-11-09_avant-kills-air-sol.lua`. Testé hors jeu et dans le navigateur (données simulées). `scores.py` déployé sur R2D2 (sauvegarde `~/backups/scores.py.avant-air-sol-20261109`, bot relancé à 16 h 40, aucun serveur connecté), moteur local et `partage/maj` (2 copies). Script injecté à 16 h 41, DCS fermé (sauvegarde `bakup\…_2026-11-09_16-41-06.miz.bak`), kneeboard 24 pages intact. ⚠️ Le zip `moteur-3.0.5.2-bluesky.zip` contient encore l'ancien `scores.py` (sans effet tant que la fusion tourne sur le maître, à refaire si le paquet resert). `Code.gs` redéployé par Thibaud le 09/11 vers 20 h (selon lui ; à confirmer : 34 colonnes dans `?format=json` après le prochain envoi de scores).
- **Mission envoyée à Weefe** (09/11, 19 h 48) : .miz du 09/11 16 h 41 déposée dans `partage/fichiers/` (distances + air-sol, vérifiée par téléchargement HTTP, kneeboard 24 pages). Ancienne copie : `~/backups/mission-weefe-avant-2026-11-09.miz`. Cause du « kills proche / loin vides » : sa .miz du 08/11 sans le correctif. Reste Weefe : FICHIERS / MAJ, remplacer la mission du serveur, la relancer. Les anciens kills resteront sans distance. Livrées, zips et `PROMPT-WEEFE.md` sortis du partage le même soir (`~/partage-retire-2026-11-09` sur R2D2) : `fichiers/` ne contient plus que la mission.

## 10/11/2026 : heures Blue Sky, distances, kills en un vol, barème (codé, PAS déployé, pas testé en jeu)
Sauvegarde `mission\bakup\script Caucase_2026-11-10_avant-kills-separes.lua`. Tests hors jeu : `python tools/test_kill_distance.py` OK, page Classements vérifiée en local.
- **Heures Blue Sky** : Weefe a 72 vols pour 82 s de mode Blue Sky, donc le mode était déjà retiré à la fin de ses vols (le temps BS et le compteur de vols sont ajoutés au même endroit). Bug trouvé : `CloseFlight` retirait `BSMode` même sans vol actif, et DCS envoie de faux Land au sol sur PA. Corrigé (retrait après le test du vol actif). Cause la plus probable, **pas prouvée** : `dcs.log` de Weefe non lu. Nouvelles traces dans `dcs.log` : `mode Blue Sky active par …` et `mode BS oui/non` sur la ligne de fin de vol.
- **Distances** : site et base concordent (Weefe : air-sol 8 484 m et 2 394 m). Les **350 km (SLAM-ER) et 0 m (canon d'Apache) sont réels selon Thibaud** et absents des scores. Deux défauts corrigés pour les longues portées : `Shots` était purgé après 5 min (`SHOT_KEEP_S`, passé à 1 h) alors qu'un SLAM-ER vole plus de 20 min ; une cible détruite d'un coup n'a plus de position, donc plus de distance (repli : dernière position du missile, `shot.last`). Canon : pas de cause prouvée (pas de suivi d'arme ; Weefe, hôte de son serveur, n'est pas dans `missionstats`) ; vol non validé (crash, slot quitté) ou cible non localisée. Nouvelle ligne `BlueSky kill : …` dans `dcs.log` à chaque kill (arme, distance, cible localisée, tir suivi). Un kill à moins de 1 m est enregistré à 1 m (0 = pas de record). Message en jeu : impact de moins de 30 s et jamais à la place de la cible ; il affiche « Distance de tir », la valeur des records. Un missile en vol quand le pilote quitte son avion, ou un vol qui finit mal, ne compte toujours pas (règle des kills validés à l'atterrissage).
- **Kills en un vol séparés** : `maxKillsFlightAA` et `maxKillsFlightAS` (bateaux compris) remplacent `maxKillsFlight`, qui reste en base mais n'est plus affiché. Les deux records repartent de zéro (l'ancien cumul ne se découpe pas). Script, `scores.py`, `Code.gs` (4 colonnes en fin), `data.js`, `classements.js` (`?v=15`).
- **Barème** (choix de Thibaud) : véhicule 2 (avant 1), défense aérienne 5 (avant 3), navire 8 (avant 5) ; dépôt de munitions, poste de commandement, réservoir (`Tank 2`) 5 ; avions parqués statiques 2 ; autres statiques 1 ; A/A inchangé. S'applique aux nouveaux kills seulement. Kneeboard page 02 modifié dans la source.
- **Déploiement** : ✅ `scores.py` sur R2D2 (10/11 à 1 h 35, sauvegarde `~/backups/scores.py.avant-kills-separes-20261110`, bot relancé, BlueSky chargé), `partage/maj` (2 copies) et moteur local ; site poussé (commit 3c4de71, vérifié en ligne ; `kneeboard.html` laissé hors du commit car il contient le mémo radio jamais publié). Git : plus de git sous Windows, utiliser `wsl.exe -e git` (dépôt sous `/mnt/c/...`) avec le jeton de `gh auth token`. Script + page 02 du kneeboard injectés le 10/11 à 1 h 43, DCS fermé (sauvegarde `bakup\…_2026-11-10_01-43-58.miz.bak` à côté de la .miz, 24 pages intactes) ; .miz déposée dans `partage/fichiers` (ancienne : `~/backups/mission-weefe-avant-2026-11-10.miz`). `Code.gs` redéployé par Thibaud, vérifié le 10/11 (38 colonnes dans `?format=json`). Restent : Weefe : FICHIERS / MAJ, remplacer la mission du serveur, relancer ; test en jeu (mode Blue Sky, tir longue portée, canon). Le bot doit garder le nouveau `scores.py` avant toute mission avec le nouveau script (sinon il additionne les nouveaux records comme des compteurs).
## 10/11/2026 : onglets F10 SPAWN / MISSIONS / CODE, missions à code (codé, injecté, PAS testé en jeu)
Sauvegardes : `mission\bakup\script Caucase_2026-11-10_avant-missions-code.lua` et `bakup\…_2026-11-10_11-39-59.miz.bak` à côté de la .miz. Injecté DCS fermé, kneeboard 24 pages intact (page 02 refaite). La .miz de Weefe n'a pas ces changements. Test hors jeu : `python tools/test_missions_code.py`.
- **SPAWN** (coalition bleue, remplace AIR-AIR et AIR-SOL) : Spawn ENI, HOST A/A AERA (MiG-21/29, Su-27, Clear hostile), HOST Naval AERA (active `Admiral`), Reset Croix, Spawn Convoi.
- **MISSIONS** (menu par groupe, pour savoir qui lance) : INTERCEPTION (Lancer / Appel radio), Petrol Strike, HOST Naval AERA, Rappel de mes missions.
- **CODE** (menu par groupe) : chiffres 1 à 9 + Effacer, code à 3 chiffres. Le lanceur est inscrit d'office et reçoit briefing + code à donner à ses équipiers. Une seule mission de chaque type à la fois.
- **Privé aux membres** : briefing et messages de mission, appel radio, bonus. Bonus égal à chaque membre encore en vie (mort ou slot quitté : rien), validé à l'atterrissage. Interception : tous les membres ont le bonus (avant : seulement ceux qui appelaient, ou le tireur). Pilote hors mission qui abat la cible : kill normal, pas de bonus, interception finie.
- **Petrol Strike** : détruire les 3 derricks et la plateforme (`Oil rig` / `Gas platform` à moins de 3 km du champ), **+20 pts**. **HOST Naval AERA** : couler le Kuznetsov (`CV_1143_5` du groupe `Admiral`, activé par le lancement), **+50 pts**. Autre mission = une entrée dans `STRIKES`. Cibles détruites : mission non relançable jusqu'au redémarrage. Plus aucun membre en slot pendant 10 min : mission fermée.
- **À tester en jeu** : menus de groupe sur slot dynamique, code à plusieurs joueurs, détection des derricks détruits (`getLife` sur statiques) et du Kuznetsov coulé, bonus à l'atterrissage.
- Tu-95 (10/11, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_11-44-59.miz.bak`) : message du dernier virage (`turning`) envoyé dans tous les cas sauf en plein combat (avant : seulement si le Su-27 était appelé et pas encore arrivé). Spawn : position de l'éditeur, x -77375 / y 645263 (reculée d'environ 60 km par Thibaud), aucun changement de code. À faire par Thibaud dans l'éditeur : retirer canon et R-73 du Su-27 `Escorte tu95 inter`. Textes radio du Tu-95 à réécrire avec lui.
- Textes des interceptions (10/11, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_11-57-06.miz.bak`) : « BLUE SKY CONTROL » remplacé par **SCRAMBLE** (alertes) et **COMMANDEMENT** (le reste), « chasse Blue Sky » par « chasseur d'interception », mentions de 243.0 retirées, frontière au lieu de zone, plus de destination annoncée en fin de mission. Tu-95 : alerte avec le cap du lanceur vers l'avion (`cap %03d depuis pseudo`), « dans quelques instants » ajouté, ordre de tir du COMMANDEMENT à la mort du Su-27 (une fois, avant ou après son ouverture du feu). **10 s** entre deux appels ; plus d'appel à faire = « Personne ne repond ». **Punition** (`TuPunish`) : Tu-95 abattu sans autorisation par un membre : le Su-27 attaque le tireur (créé 15 km derrière lui s'il n'est pas en vol), sans annonce, puis rentre à Maykop. Test hors jeu : `tools/test_missions_code.py`. Pas testé en jeu.
- Yak-40 et Su-34 alignés sur le Tu-95 (10/11, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_11-58-47.miz.bak`) : cap du lanceur dans l'alerte, ordres de tir reformulés (plus de « déclaré HOSTILE »), « Personne ne repond » quand aucun appel n'est possible (`noCall` du Su-34 retiré), plus de destination annoncée. Pas testé en jeu.
- **Anti-triche des bonus** (10/11, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_12-05-39.miz.bak`) : un membre n'a le bonus que s'il est venu au moins une fois sur zone (`OpMarkPresent`, vérifié toutes les 5 s, message de confirmation au joueur). HOST Naval : zone d'éditeur `Host naval aera` (45,7 km, 25 NM). Petrol : cercle du dessin F10 (`PETROL`, 7,6 km, 4 NM). Interception : moins de 20 NM de l'avion (`ICPT_NEAR_M`). Les absents vivants sont nommés dans le message de fin. Pas testé en jeu.
- Zone du bonus d'interception ramenée à **3 NM** de l'avion (`ICPT_NEAR_M`, 10/11, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_12-09-22.miz.bak`). À trancher par Thibaud : condition de zone de Petrol Strike une fois son cercle F10 retiré (10 NM, 4 NM ou aucune).
- Petrol Strike (10/11, choix de Thibaud, injecté DCS fermé, sauvegarde `bakup\…_2026-11-10_12-11-26.miz.bak`) : **aucune condition de zone**, tout membre vivant a le bonus (`STRIKES` sans `zone`). `PETROL` ne sert plus qu'à trouver les derricks. La condition de présence reste pour HOST Naval (25 NM) et les interceptions (3 NM). Remplace la décision « à trancher » ci-dessus.

## 10/11/2026 : voix IA des interceptions (essais, PAS intégré à la mission)
Dossier `serveur BS\voix-ia` (hors `site`, pas dans le dépôt) : Chatterbox Multilingual en local sur la RTX 4070 (`.venv` Python 3.11, projet abandonné depuis 08/2026 : garder le dossier tel quel, `setuptools<81` obligatoire). `generer.py` génère, `references\` contient les voix modèles.
- **Validé par Thibaud** dans `voix-ia\validees` (.wav + .ogg, ne jamais les régénérer, le résultat change à chaque passage) : `tu95_refus` (voix russe), `yak_mayday` (version forte) et `yak_nav` (version lointaine), voix de Thibaud.
- Réglages retenus : exaggeration 0.6, cfg 0.7, temperature 0.6, voix baissée de 1,5 demi-ton, durée recalée à 7 s. Pas de mot anglais dans une phrase française (ça fait bégayer).
- Seule une voix dont la personne est d'accord sert de modèle (refus de cloner une voix YouTube). La voix russe vient de la démo Chatterbox : droit de réutilisation non vérifié.
- Indicatifs épelés à la voix (demande de Thibaud) : « India Juliette Alpha Kilo Écho », « Ромео Фокстрот пять девять », « Виктор Виктор Сьерра три четыре » ; les messages texte du script gardent I-JAKE, RF-59, VVS 34. Verrouillés le 10/11 dans `voix-ia\validees` : `yak_mayday`, `yak_nav`, `yak_cap`, `tu95_refus`, `tu95_mensonge`, `tu95_demitour`, `tu95_virage`, `su34_recu`, `su34_base`. Les caps variables ne sont pas dits à la voix (« ce cap », « demi-tour »), le chiffre reste dans le texte.
- Voix françaises décidées : chasseur = voix de Titirex `references\fr_titirex.wav` (accord donné sur Discord le 10/11), 1 demi-ton plus bas, effet radio fort avec souffle (entrée `fr_chasseur` de `generer.py`), `chasseur_tu95_1` verrouillé dans `validees` ; COMMANDEMENT = voix de Weefe `references\fr_weefe.wav`, débit +15 % (`atempo=1.15`, entrée `fr_commandement` de `generer.py`), décidé pour tous ses messages présents et futurs. `commandement_tir` est verrouillé dans `validees`. L'extrait vient d'un texte lu par Weefe pour un TikTok : obtenir l'accord de Weefe avant l'intégration à la mission. Appellations du script : « chasseur d'interception », COMMANDEMENT, SCRAMBLE (plus de « Blue Sky Control » ni de « chasse Blue Sky »).
- Décisions du 10/11 : SCRAMBLE dit par la voix du COMMANDEMENT, pas de voix pour les messages AIRBOSS d'appontage, tous les indicatifs à la voix en alphabet OACI, en français pour le COMMANDEMENT et le chasseur (« Roméo Foxtrot cinq neuf », « Victor Victor Sierra trois quatre »). Yak-40 retiré : ses 3 voix de `validees` ne servent plus. Russes à refaire en anglais avec un fort accent russe (voix retenue le 10/11 : `references\en_accent_russe.wav`, enregistrée par un ami de Thibaud, accord de cette personne à obtenir avant intégration ; langue `en`, essais dans `essais_bluesky\russe_en`, réglage normal ou fort à choisir) ; les 6 voix russes de `validees` restent en attendant la validation.
- 10/11 : textes validés par Thibaud, toutes les répliques générées (4 prises, meilleure gardée à la transcription) dans `voix-ia\a_ecouter`, nommées par numéro de call (`cNN_...`), avec un fichier `*_complet.wav` par voix. Pas encore validées à l'oreille.
- **Injecté le 10/11 à 19 h 04**, DCS fermé (sauvegarde `bakup\…_2026-11-10_19-04-52.miz.bak`, script `bakup\script Caucase_2026-11-10_avant-voix.lua`). Les 31 calls sont verrouillés dans `validees` (`cNN_*.wav/.ogg`, numéros = liste des calls), copiés dans la .miz et référencés dans `mapResource` et le déclencheur de départ, comme PA.ogg (sinon l'éditeur les supprime). Script : table `VOIX` (fichier, durée) et `OpVoice` (sons à la suite, aux seuls membres de la mission, `outSoundForUnit`) ; chaque texte d'interception, strike et CAP a son champ `voice`. Alertes des calls 1 et 12 : « COMMANDEMENT : » au lieu de « SCRAMBLE : » ; 3 espaces manquantes corrigées. Accords : Titirex (capture Discord), Weefe et l'ami confirmés par Thibaud le 10/11. Test hors jeu `tools/test_missions_code.py` (voix incluses) OK.
- **Déployé le 10/11** : site poussé (commit cefc29f : script, test, passation ; le reste non commité du dépôt, dont `commands.py`, `bot BS/README.md` et le kneeboard, laissé de côté) ; .miz déposée à 19 h 12 dans `partage/fichiers` sur R2D2, vérifiée par HTTP (même somme SHA-256) ; ancienne : `~/backups/mission-weefe-avant-2026-11-10-voix.miz`.
- **Test en jeu du 10/11 soir (Thibaud)** : voix OK pour HOST Naval et CAP. Interception : aucun message, cause trouvée = `IcptLaunch` redéclarait `local group` pour l'avion IA, la mission était ouverte au nom de l'IA (aucun membre) ; corrigé (`ai`). Petrol Strike « déjà détruit » avec derricks présents dans la .miz : `getLife()` des statiques non fiable en jeu (supposé, pas prouvé) ; désormais statique détruit = événement Dead (`StrikeDead`), ligne `BLUESKY : Petrol Strike sans cible…` dans `dcs.log` si ça recommence. Pas de voix au spawn : normal, l'accueil n'a pas de voix. Corrigé dans le script du site, tests hors jeu OK, injecté à 21 h 22 DCS fermé (sauvegarde `bakup\…_2026-11-10_21-22-03.miz.bak`). Pas encore redéposé pour Weefe ni poussé ; à retester en jeu.
- **Petrol Strike, vraie cause** (dcs.log : seul le Mi-8 statique trouvé) : derricks et plateforme sont des statiques de catégorie **Heliports**, donc des `Airbase` pour DCS. `PetrolTargets` lit maintenant `world.getAirbases()` dans le rayon du champ ; détruit = événement Dead (`StrikeDead`) ou vie tombée à 0 depuis le lancement (`op.life0`). Ligne `BLUESKY : Petrol Strike, cibles du champ : …` dans dcs.log à chaque lancement.
- **Voix d'accueil** `c00_accueil` (commandement, « Blue Sky » prononcé à l'anglaise, choix de Thibaud) : jouée 2 s après la première apparition de chaque pilote depuis le lancement de la mission (`WelcomeVoiced`). Injecté avec le script à 21 h 45, DCS fermé (sauvegarde `bakup\…_2026-11-10_21-45-25.miz.bak`), 34 sons référencés dans le déclencheur de départ. Tests hors jeu OK. À retester en jeu. Poussé (commit 4116bc6) et .miz redéposée pour Weefe à 21 h 46, vérifiée par HTTP (ancienne : `~/backups/mission-weefe-avant-2026-11-10-accueil.miz`).
- **Console web DCSServerBot** (10/11, 20 h 37) : `http://r2d2.tail5d7d84.ts.net:9876`, Tailscale seulement, compte `thibaud` (Admin). Détail et retour arrière dans `bot BS\README.md`. Bot relancé, Discord et nœud de Weefe OK.
- Reste : Weefe : FICHIERS, remplacer la mission de son serveur, relancer ; test en jeu (sons entendus, enchaînement appel / réponse / ordre du COMMANDEMENT) ; voix de l'accueil à trancher. Un joueur qui rejoint par code n'entend pas le briefing déjà joué.


## 10/11/2026 : zone CAP en vagues + mission CAP à code, Yak-40 retiré (codé, injecté, PAS testé en jeu)
- Thibaud a supprimé le groupe `Yak 40` de la .miz : son code et son entrée `INTERCEPTS` sont retirés du script. Restent Tu-95 et Su-34.
- Zone polygonale `spawn cap` (autour de Maykop), 10 groupes dans `CAP_GROUPS`. Une vague = 1 groupe tiré au sort, position aléatoire dans la zone. Vague suivante quand tous ses avions sont abattus, posés, à court de carburant ou sans missile (`EniWaveOver`, 1 h maxi). Une vague finie encore en l'air rentre à Maykop.
- Patrouille : le script donne des points au hasard dans la zone (240 m/s, tick 15 s). Sorti de la zone : retour sans engager, puis 90 s avant de réengager (`CAP_BACK_S`), ce qui évite les allers-retours sur la limite. Altitude de l'éditeur bornée entre 5000 m (sommets) et 12000 m (le MiG-31 était à 21000 m).
- F10 SPAWN > Zone CAP > Activer / Desactiver. F10 MISSIONS > CAP : code, 5 avions de la zone abattus par les membres, +30 pts par membre vivant passé au moins une fois dans la zone. La mission fait tourner les vagues ; à la fin elles s'arrêtent sauf si Activer a été cliqué.
- Kneeboard : page 01, Reaper 244 -> 227 (valeur de la .miz) ; page 02, Zone CAP et CAP ajoutés. Injecté avec le script, sauvegarde `Blue Sky Multi-joueur DAY_Caucasus_2026-11-10_16-54-44.miz.bak`.
- Tests hors jeu : `python site/tools/test_missions_code.py` (CAP inclus). À vérifier en jeu : tenue dans la zone en combat, engagement du `su34 cap` (tâche Ground Attack dans l'éditeur).
- Même jour : les 21 groupes rouges qui n'étaient pas sur 300 MHz y sont passés dans la .miz (HOST A/A, interceptions, `su30 cap`, `awacs-red`, hélicos), seul changement vérifié par comparaison complète de la mission. Sauvegarde Blue Sky Multi-joueur DAY_Caucasus_2026-11-10_16-59-38.miz.bak.


## 11/11/2026 : fusion UCID réparée après le changement de pseudo de Thibaud et Weefe (déployé)
- Nouveaux pseudos : Thibaud `Breakdown | BlueSky 1-1` (UCID 1fdeb9…), Weefe `Branch | BlueSky 1-2` (UCID b8162c…).
- Cause 1 : `players` contient une ligne à **UCID vide** (`''`) qui a ramassé ~50 pseudos le 04/11 (dont `[ BS ]Thibaud | Breakdown`, `Sage1`, `pika`) → ces pseudos étaient « ambigus » pour `sc.aliases`. Corrigé : `aliases` ignore les UCID vides. Ligne laissée en base (inoffensive maintenant).
  Vérifié sur les vraies données : `[ BS ]Thibaud | Breakdown` → `Breakdown | BlueSky 1-1`, `Branch 1-1 | Weefe` → `Branch | BlueSky 1-2`, `Sage1` → `Joshua`.
- Cause 2 : les anciens pseudos `Breakdown`, `Breakdown 1-1 | Thibaud`, `Branch` n'ont pas d'UCID (d'avant le bot) → seul `pilotAliases` (`web/js/config.js`) les rattache, et il ne connaissait pas les nouveaux pseudos. Ajoutés.
- Pseudos courts demandés par Thibaud : le site affiche `Breakdown` / `Branch` (clé de `pilotAliases`) au classement, et maintenant aussi sur la **carte live** (`carte.js`, `short`) et la liste « en ligne » de l'accueil (`data.js`, `loadServer`).
- Déployé : `scores.py` sur R2D2 (sauvegarde `~/backups/scores.py.avant-ucid-vide-20261111`, bot redémarré, aucune erreur nouvelle ; `WebService: Could not bind to port 9876` à chaque démarrage, déjà là avant), copie du moteur du MSI, site poussé (commit 77dd5a6).
- Limites : en jeu (kneeboard, grades), les vieux pseudos sans UCID restent séparés ; Discord (`/classement`) affiche le pseudo actuel complet. À chaque futur changement de pseudo d'un pilote ayant des stats d'avant le bot, ajouter le nouveau pseudo dans `pilotAliases`.
- Pas vérifié : carte live avec un joueur connecté (serveur éteint pendant le test) ; regroupement de `Sage1` visible au prochain export du bot.

## 11/11/2026 : kneeboard 25 pages, mémo radio en anglais (PDF de Weefe), pages numérotées 001… (injecté, PAS testé en jeu)
- **Source radio** : nouveau PDF de Weefe `Downloads\Blue_Sky_Radio_Phraseology_EN_Logo_Link_Bars_Fixed.pdf` (21 p., guide v1.8) : **calls en anglais**, titres et « À retenir » en français, lexiques quasi inchangés. Pages radio refaites d'après lui : collationnements complets, Kobuleti Ground / Tower piste 07 / 25 et mission CAS (décollage, atterrissage), radio check JTAC, readback 9-Line complet, « Laser on, laser spot captured » et « splash » dits par le pilote. Lexiques : « 180 » remplace « The 90 », « Bomb on Target (BOT) », Type 3 « engagements multiples », Grand Slam. Collationnements que le PDF colle à l'appel suivant : séparés en deux lignes.
- **Indicatif** : le PDF dit **« Branch One One »** sur les pages décollage et atterrissage piste, **« Weefe One One »** partout ailleurs (et une ligne « Weefe » au milieu de la page décollage, corrigée en Branch). Gardé tel quel, les deux en vert. À trancher avec Thibaud / Weefe : un seul indicatif partout ?
- **Comms réalistes** : encadré rouge page 01 (pas de canal magique : régler soi-même sa radio SRS sur la fréquence de l'autre, changer de fréquence ou passer sur la 2e radio), règle 4 page 03, « À retenir » page 05, lexique « Contact » reformulé.
- **Nouveautés de la mission** : nouvelle **page 04 « Missions à code »** (lancer / rejoindre par code, bonus validés à l'atterrissage, Tu-95 +10, Su-34 +15, Petrol Strike +20, CAP +30, HOST Naval +50, conditions de présence 3 NM / zone CAP / 25 NM, appel radio à moins de 1000 ft, tir seulement après TIR AUTORISÉ, Zone CAP, Spawn ENI, renforts, voix radio réservées aux membres). Page 02 : lignes CODE et MODE BLUE SKY. Page 03 : INTERCEPTION dans les missions. Page 01 revérifiée dans la .miz du 10/11 21 h 45 : **Essex 127.50 → 133.00** (seule différence), « avions russes (IA) : 300.00 », DAY seule (plus de BAD NIGHT).
- **Noms des fichiers** : `001_comms-nav.png` … `025_alphabet-acronymes.png` (plus de `BS_`), numéro = ordre des pages. `generer_kneeboard.ps1` efface les anciens `BS_*` et `NNN_*` ; `ajouter_kneeboard.ps1` inchangé (il remplace tout `KNEEBOARD/*` et trie par nom). Toutes les pages radio ont pris +1 (05 à 25).
- Vérifié : aucune page ne déborde (contrôle automatique dans le navigateur, marge ≥ 3 px, bandeaux sur une ligne) et pages 01, 02, 04, 05, 09, 10, 12, 14, 15 regardées en image. Classes CSS ajoutées : `ms` (page 04), `mb` (page 02), `dense2` (pages 12 et 15).
- Sauvegardes : `mission\bakup\kneeboard_2026-11-11_14-25-12_avant-phraseo-EN.html`, `generer_kneeboard_2026-11-11_14-25-12_avant-numeros.ps1`, `Blue Sky Multi-joueur DAY_Caucasus_2026-11-11_14-35-34_avant-kneeboard-EN.miz.bak` (copie de la .miz du 10/11 21 h 45) + `bakup\…_2026-11-11_14-35-34.miz.bak` à côté de la .miz ; anciennes copies PNG de `serveur BS\kneeboard\` rangées dans `mission\bakup\kneeboard-copie-avant-2026-11-11\`.
- **Injecté le 11/11 à 14 h 35**, DCS fermé, dans `Saved Games\...\Blue sky multi\…DAY…miz` : 25 pages, le reste de l'archive identique (50 entrées, même CRC). Copie des PNG faite dans `serveur BS\kneeboard\`.
- Reste : **.miz pas redéposée pour Weefe** (FICHIERS sur R2D2, à faire avec l'accord de Thibaud) ; `kneeboard.html` toujours hors du dépôt public (mémo radio non publié) ; vérifier en jeu l'ordre des pages et la lisibilité des pages 12 et 15 (police un peu plus petite).

## 11/11/2026 : équipier monté en vol dans un multi-places (Apache) sans vol ni points (codé, injecté, PAS testé en jeu)
- Bug signalé par Thibaud : en AH-64, un joueur qui rejoint l'équipage après le décollage n'est pas compté dans le vol et ne gagne pas les points.
- Cause trouvée (testée hors jeu, pas prouvée en jeu faute de dcs.log de la session) : DCS n'envoie pas de Birth à celui qui monte dans un multi-places, donc son `PlayerLife.dead = true` de sa vie d'avant (mort, ou slot quitté) restait. Quand DCS le donne comme pilote de l'avion (`getPlayerName()`, peu fiable en multi-places, cf. 05/11), `CheckAirbornePlayers` refusait de démarrer son vol.
- Corrigé dans `CheckAirbornePlayers` : une place prise dans un nouvel avion (vue dans `BSCrew`, table `SeatUnit`) = nouvelle vie (`dead = false`). Une mort en restant assis ne relance pas de vol.
- Diagnostic dans `dcs.log` : `BlueSky equipage : X assis dans <unité>` et `BlueSky equipage : vol demarre pour X dans <unité>`. Si le bug revient, chercher ces lignes : aucune ligne « assis » = le bot n'envoie pas l'équipage (`BSCrew`).
- Test hors jeu : `python site/tools/test_equipage_en_vol.py` (4 cas : équipier normal, bug de la vie d'avant, mort en vol, place quittée). L'ancien script échoue au cas 2.
- Sauvegarde : `bakup\script Caucase_2026-11-11_avant-equipage-en-vol.lua` (= le script de la .miz du MSI, vérifié octet par octet).
- **Injecté le 11/11 à 16 h 01**, DCS fermé, dans `Saved Games\...\Blue sky multi\…DAY…miz` : seule l'entrée `l10n/DEFAULT/script Caucase.lua` change (75 entrées, les 74 autres même CRC). Sauvegardes `Blue sky multi\bakup\…_2026-11-11_16-01-17.miz.bak` et `mission\bakup\…_2026-11-11_16-01-17_avant-equipage-en-vol.miz.bak` ; `script Caucase.lua` recopié à côté de la .miz.
- Reste : redéposer la .miz pour Weefe (FICHIERS sur R2D2, avec l'accord de Thibaud), pousser le site, **test à deux en Apache : décoller seul, faire monter le 2e en vol, tirer, atterrir**.

## 11/11/2026 : grill-me missions de bases, convois, codes, prorata (décidé, RIEN codé)
**Ordre de travail** : 1) codes à 2 chiffres + bonus au prorata ; 2) test en jeu par Thibaud de tout l'existant (interception, Petrol, CAP, codes à plusieurs, Apache) ; 3) bases, convois, voix.
- **Codes** : 2 chiffres de 1 à 9 (11 à 99, pas de zéro). F10 > CODE > 1er chiffre (sous-menu) > 2e chiffre (commande qui rejoint). Plus de bouton Effacer. 81 lignes par groupe, créées seulement pour les groupes occupés.
- **Prorata** (bases, convois, Petrol, HOST Naval, CAP ; interceptions restent fixes) : cagnotte = bonus × nombre de membres, partagée selon la part des kills de cibles faits par chaque membre. Kills de non-membres ou d'avant le lancement : comptent pour la réussite, hors calcul de la part. Qui ne détruit rien ne touche rien (escorte comprise), donc plus de condition de présence pour ces missions. HOST Naval : la part se calcule sur tous les navires de `Admiral`, la réussite reste le Kuznetsov coulé. Petrol : sur les 4 cibles. CAP : sur ses 5 avions.
- **Missions de bases** : seulement **Gudauta → Sochi → Anapa** (Gelendzhik, Novo, Krymsk trop vides). La suivante n'apparaît dans le menu qu'une fois la précédente réussie. Progression remise à zéro à chaque redémarrage de mission. Réussite = **100 %** des unités au sol posées sur la base (renforts exclus) ; seule aide : message « reste N » à chaque kill. Bonus 30 / 40 / 60, au prorata. Base réussie : annonce à tout le serveur + voix COMMANDEMENT (« X est tombée, Y disponible » ; Anapa = victoire finale).
- **Convois** : `sukumi convoie`, `Gudauta convoie`, `sochi convoie` : mission visible **seulement une fois le convoi activé** (renfort au premier kill), lancer ne réveille rien. `sukumi convoie` se déclenche désormais au **premier kill à Gudauta** (avant : à Soukhoumi, quasi jamais). « Convoi nord » : 1 convoi tiré au sort parmi les vivants de `convoie-1` à `6`, `sochi convoie-1`, `GCI-2`, position approximative au briefing, relançable tant qu'il en reste. Pas d'échec si un convoi arrive au bout de sa route. Bonus +20 au prorata.
- **Menu MISSIONS** en sous-menus : BASES, CONVOIS, STRIKE (Petrol, HOST Naval), AIR (Interception, CAP), Rappel de mes missions.
- **Voix** (COMMANDEMENT = voix de Weefe, `voix-ia`) : briefing + succès de chaque mission, annonces de déblocage et de victoire finale (~18 répliques). Textes puis sons validés par Thibaud. « Reste N » en texte seul.
- Par défaut (non discuté) : une mission de chaque type à la fois, fermeture après 10 min sans membre, base relancée = reprend le compte, kneeboard page 04 à mettre à jour.

## 11/11/2026 soir : codes 2 chiffres, prorata, bases, convois, menus (codé dans le script du site, PAS injecté, pas testé en jeu)
Thibaud en LIVE pendant le codage : **rien injecté dans la .miz**, seul `site\mission\script Caucase.lua` a changé. Sauvegarde `mission\bakup\script Caucase_2026-11-11_avant-bases-convois.lua`. Tests hors jeu : `python site/tools/test_missions_code.py` OK (codes, prorata, bases, convois, menus), `test_equipage_en_vol.py` et `test_kill_distance.py` OK.
- **Codes** : `CodeJoin(group, "47")`, menu CODE > `4_` > `47` ; `CodeDigit`, `CodeClear`, `CodeInput` supprimés.
- **Prorata** : `OpCredit` (appelé par le KillHandler avant le classement du kill et avant `CapKill`) crédite chaque membre d'équipage qui détruit une cible (`op.isTarget(unitName, groupName)`). `OpRewardShare` : cagnotte = bonus × membres ayant au moins 1 kill, partagée selon la part ; membre mort = part perdue ; aucun kill crédité (ex. derricks, qui sont des Airbase et n'envoient peut-être pas de Kill) = bonus égal à chaque membre vivant. Toutes les strikes + CAP au prorata, plus de condition de présence (zone de HOST Naval retirée, `OpMarkPresent` ne sert plus qu'aux interceptions). HOST Naval : `creditGroups = { Admiral }`.
- **Bases** (`CAMPAIGN`, `BASE_DEFS`, `CampaignStage`) : cibles = unités au sol rouges actives à moins de 8 km du centre (`BASES`), hors `NOT_BASE` (renforts, convois). Vérifié sur la .miz du 11/11 : Gudauta 20 unités (G1, G2, G7, G8, g, g-11), Sochi 28 (sosh-8, -11, -12, -13, SOSH2), Anapa 69 (anapa, anapa-1, champ-12). Liste réelle écrite dans `dcs.log` à chaque lancement (`BLUESKY : base …`). Base réussie ou trouvée vide au lancement : `CampaignDone` débloque la suivante, message à tous (`ToAll`), menus refaits.
- **Convois** : `CONVOY_DEFS` (Gudauta / Sochi / Soukhoumi convoie, visibles une fois activés), `NORTH_DEF` (« Convoi nord », tiré au sort parmi `convoie-1` à `6` et `sochi convoie-1` ; **GCI-2 exclu : c'est un site radar EWR 55G6**, pas un convoi). Position au briefing : distance et cap depuis l'aérodrome le plus proche (`WhereIs`). `sukumi convoie` déplacé dans les renforts de Gudauta, entrée Soukhoumi supprimée de `BASES`.
- **Menus** : MISSIONS > BASES / CONVOIS / STRIKE / AIR (INTERCEPTION, CAP) / Rappel. BASES et CONVOIS refaits par `RefreshMissionMenus` (fin de mission strike, renfort activé +2 s) via `PlayerDynMenus` et `MENU_GROUP:RemoveSubMenus` (présent dans le MOOSE de la .miz).
- **Voix** : pas branchées. Textes à valider dans `voix-ia\a_valider_bases_convois.md` (c32 à c42). Une base tombée = une seule réplique (l'annonce à tous).
- **Injecté le 11/11 à 22 h 05**, DCS fermé, dans `Saved Games\...\Blue sky multi\…DAY…miz` : script + kneeboard (pages 02 et 04 refaites : menu MISSIONS en sous-menus, CODE à 2 chiffres, bonus au prorata, bases, convois, chemin AIR › INTERCEPTION ; page 04 resserrée pour tenir). Vérifié : archive OK, 75 entrées, script identique à la source, 25 pages identiques aux PNG. Sauvegarde de la .miz d'avant : `Blue sky multi\bakup\…_2026-11-11_22-05-21.miz.bak` (le 22-05-47 contient déjà le nouveau script). PNG recopiés dans `serveur BS\kneeboard\`, script recopié à côté de la .miz. ⚠️ Ne pas couper la sortie de `ajouter_kneeboard.ps1` (`Select-Object -First`) : ça tue le script avant l'écriture de la .miz.
- **Reste** : test en jeu (l'existant : interception, Petrol, CAP, codes à plusieurs, Apache ; le nouveau : menus BASES / CONVOIS, codes 2 chiffres, prorata, le Kill d'un derrick arrive-t-il ?, bases, convois) ; valider puis générer les voix c32-c42 ; redéposer la .miz pour Weefe ; pousser le site.

## 11/11/2026 nuit : stats x2 sur le site, fusion refaite, stats remises (déployé sur R2D2)
- **Symptôme** : Branch 1 187 pts au lieu de 648, Dex 728 pts / 220 vols au lieu de 364 / 110 (exactement x2), Thibaud 375 au lieu de 208.
- **Cause 1, fusion des pseudos** : le total était rangé par pseudo et regroupé seulement à l'affichage (`sc.group`). Le fichier de Weefe avait déjà ses pseudos fusionnés sous le nouveau → nouveau (qui contient l'ancien) + ancien. Idem quand un fichier contient le total renvoyé par le bot.
- **Cause 2, envoi du total en jeu jamais reçu** : DCS lit les commandes du bot avec `UDPRecvSocket:receive()` sans taille (`DCSServerBotMain.lua`), limité à **8 192 octets** par LuaSocket. Le total fait ~17 ko depuis l'ajout des records → message tronqué, perdu, `scoresSynced: false` à chaque relevé depuis le 09/11 au moins, renvoi toutes les 2 min. À chaque envoi, la base du serveur était écrite = total envoyé (anciens pseudos à 0) **avant** confirmation, puis remise après 60 s. Un redémarrage du bot pendant ces 60 s laissait la base à 0 → le fichier (jamais remplacé) recompté en entier : le x2 de Dex.
- **Cause 3** : Weefe a renommé son serveur « Weefe le GOAT » → « Blue Sky France » le 11/11 : les bases étaient rangées par nom → serveur « jamais lu » → import au maximum.
- **Corrigé (plugin `bluesky`)** :
  - `scores.py` : total rangé **par pilote** (pseudo actuel) : `merge(..., alias)` crédite le gain d'un ancien pseudo au pilote ; `consolidate` (commands.py, chaque tour de `stats_loop`) verse une fois un ancien pseudo resté à part dans l'actuel et l'efface ; `for_mission` n'envoie plus d'anciens pseudos à 0 (ils partent dans `remove`) ; `safe_base` = maximum par stat ancienne base / envoi tant que ce n'est pas confirmé ; un record identique à la base n'est plus repris (record effacé sur R2D2 = effacé) ; `resolve` suit les chaînes d'alias ; `chunks` découpe l'envoi (< 8 Ko par message).
  - `commands.py` : bases rangées par **machine/instance** (`MSI/DCS`, `DESKTOP-G4AMVIN/DCS_Weefe`, `base_key`), plus par nom de serveur ; envoi découpé avec un id, **un seul essai par mission** (`_push_tried`), base sûre écrite à l'envoi, base = envoi seulement à la confirmation (`confirm_push`), plus de retour à l'ancienne base. Réglage `aliases` (« ancien pseudo: pseudo actuel », prioritaire sur l'UCID) dans `bluesky.yaml` (R2D2, MSI, modèle).
  - `lua/commands.lua` + `lua/mission.lua` : morceaux recollés, appliqués quand tous sont arrivés ; `scoresSynced` = id de l'envoi. Compatible avec un agent pas à jour (morceaux appliqués un par un, confirmation `true`).
  - Alias posés : Branch 1-1 | Weefe et Branch → Branch | BlueSky 1-2 ; Breakdown 1-1 | Thibaud, Breakdown, [ BS ]Thibaud | Breakdown → Breakdown | BlueSky 1-1 ; DEX WAVE OFF 1-1 et WAVE OFF 1-1 l DEX → WaveOff | BlueSky 1-4 ; Seigneur-Perceval → Joker | BlueSky 2-1. Site (`config.js`) : DEX regroupe aussi `WaveOff | BlueSky 1-4`, nouveau `Joker`.
- **Stats remises** à 22 h 34 d'après le `Scores.lua` de Weefe du 11/11 22 h 16 (`Downloads\Scores (1).lua`, déclaré juste par Thibaud) : pseudos fusionnés une fois (Dex = 364 + 24 = 388), Napster1-1 | Lixx (23) et MR WHITE (1) gardés de R2D2, Player / Joueur retirés, record de vitesse de Joker (1183 m/s = Mach 4) effacé, dates des records reprises. 36 → 26 pilotes. Bases : fichier de Weefe et `Saved Games\DCS\Scores.lua` du MSI. Le bot a ensuite regroupé seul Sage1 → Joshua et « The missile knows… » → SEEKER | EWAN (UCID).
  - Perceval/Joker : R2D2 avait 63 pts (22 kills air-sol, 1 atterrissage de plus), le fichier de Weefe 11 → **11 gardé, validé par Thibaud le 11/11** (63 reste dans la sauvegarde, mais on n'y revient pas).
- **Sauvegardes** : dump complet `~/backups/bluesky-bot/dcsserverbot-avant-reset-scores-2026-11-11.dump`, tables de scores en clair `mission\bakup\scores-R2D2_2026-11-11_avant-reset.json`, plugin d'avant `~/backups/bluesky-plugin-avant-fusion-v2-20261111.tgz`, `~/backups/bluesky.yaml.avant-aliases-20261111`.
- **Garde-fou records** (`script Caucase.lua`, sauvegarde `bakup\script Caucase_2026-11-11_avant-garde-fou-records.lua`) : relevés toutes les 0,5 s, une vitesse / altitude ne compte que tenue 1 s (minimum des relevés de la dernière seconde, `HeldValue`, réglages `RECORD_SAMPLE_S` / `RECORD_HOLD_S`). **Pas injecté** dans la .miz (DCS ouvert sur le MSI), pas testé en jeu.
- **Interception à tous** (même script, même sauvegarde d'avant) : le briefing d'une interception (Tu-95, Su-34) et son code partent à **tous les pilotes** (`OpStart(..., public)` → `MESSAGE:ToAll()`, ligne « Tous les pilotes peuvent la rejoindre : composez ce code dans F10 > CODE »), plus seulement au groupe du lanceur. Les autres missions (strikes, CAP, bases, convois) restent au groupe du lanceur ; les voix radio restent pour les membres. Test ajouté dans `test_missions_code.py`. Pas injecté.
- **Voix d'accueil coupée** au mot « kneeboard » (signalé par Thibaud le 11/11) : le fichier `c00_accueil.ogg` est entier (7,0 s, identique dans la .miz) et aucun autre son ne part au spawn (les 34 `a_out_sound_u` de la mission ne servent qu'à embarquer les .ogg, joués au lancement vers l'unité 1043). Hypothèse **non prouvée** : lancée 2 s après l'apparition, la voix est coupée par la fin du chargement du cockpit chez le joueur. Lancée maintenant **10 s** après (`WELCOME_VOICE_DELAY_S`) et seulement si le pilote est encore dans l'avion, sinon rejouée à l'apparition suivante. Test `site/tools/test_voix_accueil.py`. Si elle est encore coupée en jeu : monter le délai, ou chercher dans le `dcs.log` du joueur ce qui se passe à ce moment.
- Tests hors jeu : `python site/tools/test_fusion_scores.py` (Dex, Branch, renommage, record effacé, RGPD, envoi en 11 morceaux reconstitué par les vrais Lua) et `python site/tools/test_records_garde_fou.py` ; anciens tests OK.
- Déployé : R2D2 (bot redémarré, plugin chargé, aucune erreur ; site vérifié : 648 / 388 / 208), moteur du MSI, `partage/maj` pour Weefe (bouton MAJ à cliquer chez lui, puis STOP/GO). ⚠️ Bot relancé **pendant une mission de Weefe** (heures du log en UTC, mal lues) : son serveur est « Shutdown » côté bot jusqu'au prochain chargement de mission (scores toujours lus, carte live et envoi du total coupés).
- **22 h 55, rechute sur 6 pilotes** (WaveOff 388 → 752, Napster1-1 | Lixx 23 → 46, Joker 11 → 22, Joshua 40 → 44, MR WHITE, SEEKER | EWAN ; 2 fausses promotions sur Discord) : le `Scores_corrige_2026-11-11.lua` donné à Thibaud a été **copié à la main** à la place du `Scores.lua` de Weefe avant son lancement → R2D2 a compté l'écart avec l'ancien fichier. Aucun envoi du bot entre 22 h 34 et 22 h 56 ; les pseudos MR WHITE / Napster1-1 / SEEKER n'existaient que dans le fichier corrigé.
  - Garde-fou ajouté (`sc.merge`) : un pilote dont les compteurs sont **identiques** au total (copie à la main, envoi appliqué sans confirmation) ne rapporte rien. Rejoué sur les vrais fichiers : 0 pilote modifié. Cas ajouté à `test_fusion_scores.py`.
  - Corrigé à 23 h 01 : les 6 pilotes remis à leur total d'avant 22 h 55 (aucun vrai vol entre-temps), sans écart ; site vérifié. Sauvegardes `~/backups/bluesky-bot/dcsserverbot-avant-fix-copie-2026-11-11.dump`, `~/backups/scores.py.avant-garde-copie-20261111`. Bot relancé pendant la mission de Weefe (accord de Thibaud), qui l'a arrêtée à 23 h 03.
  - Vu en réel : **l'envoi découpé marche** (4 morceaux à 22 h 56, confirmé à 22 h 56 m 39 par l'ancien Lua de Weefe : `scoresSynced: true`, pas encore la MAJ).
  - Règle : **ne jamais remplacer un Scores.lua à la main** ; le bot envoie le total à chaque lancement de mission.
- **Onglet NAVAL + Factory Strike** (23 h 50, sauvegardes `bakup\script Caucase_2026-11-11_avant-naval-factory.lua` et `bakup\kneeboard_2026-11-11_avant-naval-factory.html`) : HOST Naval AERA passe de MISSIONS › STRIKE à **MISSIONS › NAVAL** (champ `tab = "NAVAL"` dans `STRIKES`) ; la commande SPAWN › HOST Naval AERA (activation seule) reste. Nouvelle mission **Factory Strike** (STRIKE, +30 au prorata) : zone N 44°30'19" E 41°38'17" = x -33689, z 587167, c'est le cercle du site industriel GCI-2 déjà dans `STRIKE_ZONES`. Cibles = 17 statiques rouges dans 969 m (`FACTORY_TYPES` : 4 réservoirs, 3 dépôts de munitions, PC, dépôt carburant, 4 pompes, atelier, 2 bâtiments PBR, générateur ; tours, sacs de sable, tente, barrage exclus). Les kills du groupe `GCI-2` (défense) comptent dans les parts. Briefing : ~64 NM au 286 de Mineralnye Vody. Pas de voix. Kneeboard page 04 (ligne Factory, NAVAL, page resserrée) et page 02 refaits, PNG recopiés dans `serveur BS\kneeboard\`. Tests hors jeu OK. **Pas injecté** (DCS ouvert), pas testé en jeu.
- Reste : MAJ chez Weefe ; voir en réel un envoi découpé confirmé par le nouveau Lua (`BlueSky : scores fusionnes recus de R2D2` dans `dcs.log`, plus d'avertissement « n'a pas confirmé »). Records Breakdown 761 m/s et Branch 680 m/s : **vrais**, confirmés par Thibaud le 12/11 (Mach 2,2 en Su-33), ne plus les signaler.

## 12/11/2026 : zone CAP bornée, tout injecté, site poussé
- **Zone CAP** (signalé par Thibaud : Weefe en Apache à Gudauta pris en chasse par les M2000 de la CAP, au-delà des montagnes) : `CAP_ENGAGE_M` 60 km → **25 km** ; nouvelle « zone de destruction » dans le script : un groupe CAP **hors de la zone `spawn cap` depuis 2 min** (`CAP_OUT_MAX_S`) est supprimé (`GROUP:Destroy()`, pas de points, la vague suivante part). Test ajouté dans `test_missions_code.py`. Pas testé en jeu.
- **Injecté le 12/11 à 20 h 18**, DCS fermé : script (NAVAL, Factory Strike, CAP, garde-fou records, interception à tous, voix d'accueil 10 s) + 25 pages kneeboard. Vérifié : archive OK, 75 entrées, script et pages identiques aux sources. Sauvegarde d'avant : `Blue sky multi\bakup\…_2026-11-12_20-18-47.miz.bak`. Script recopié à côté de la .miz.
- **Site poussé** (commit d79e971 : tous les fichiers suivis + 4 tests). Les fichiers non suivis (bot, r2d2, `Scores_corrige…`, sauvegarde git…) ne sont volontairement pas ajoutés.
- **Voix c32 à c44 branchées et injectées** (20 h 33, sauvegarde `bakup\…_2026-11-12_20-33-13.miz.bak`) : textes validés par Thibaud (sans nombres ; « Goudaouta », « Sotchi » écrits pour Chatterbox), une prise chacune, radio « grosse mais un poil moins » validée à l'écoute (`fr_commandement_fort` dans `generer.py` : 400-2600 Hz, `acrusher bits=9 mix=0.35`, souffle rose 0,22). Verrouillées dans `voix-ia\validees` (.wav + .ogg vorbis 24 kHz). Script : `VOIX` c32-c44 ; bases = briefing aux membres (`voice` de `CAMPAIGN`) + chute à **tout le serveur** (`fallen`, `VoiceAll` → `trigger.action.outSound`) ; convois c38-c41 + réussite c42 ; Factory c43 / c44. .miz : 13 .ogg + `mapResource` ResKey_Action_96 à 108 + 13 actions du déclencheur de départ (47 sons), vérifié en relisant la mission avec lupa. Pas testé en jeu.
- **Déposé pour Weefe** (12/11) : .miz du MSI (avec voix c32-c44) dans `partage/fichiers/` sur R2D2, remplace celle du 10/11 (md5 identique, téléchargeable en HTTP 200 sur le port 8099). La MAJ du bot (plugin `bluesky` du 11/11 : `commands.py`, `scores.py`, `lua/mission.lua`, `lua/commands.lua`) était déjà dans `partage/maj/` et identique à la source : rien de neuf à y mettre. Weefe doit cliquer **FICHIERS / MAJ** dans BLUE-SKY-CONTROL, puis STOP / GO, et lancer la nouvelle .miz.
- Reste : test en jeu de tout (dont la voix d'accueil à 10 s) ; Weefe clique FICHIERS / MAJ.

## 12/11/2026 soir : classement nettoyé, 20 pilotes + « afficher les autres »
- **6 pilotes effacés pour de bon** (décision de Thibaud, ils ne reviendront pas) : `[BS] Xyrox | Templier 1-1`, `Gugus30`, `LayZz`, `Napster 1-1 | Lixx` + `Napster1-1 | Lixx`, `Hadronn 1-1 | Wataru`, `SEEKER | EWAN`. Fait à 20 h 22 sur R2D2 (DELETE dans `bluesky_scores`, 28 → 21 pilotes) puis `docker compose restart bot` (serveur de Weefe vide et en pause). Sauvegarde d'avant : `~/backups/bluesky-bot/avant-suppression-pilotes-2026-11-12.dump`. Relais vérifié : 21 pilotes, aucun des 6. S'ils revolent, ils repartent de 0 ; leurs lignes des Scores.lua partent au prochain lancement de mission. Même effet que `/supprimer_pilote` sur Discord.
- **Site** : alias `DEX` renommé `WaveOff` (nom affiché) ; Joker était déjà bon. Le site montrait encore les pseudos longs car `config.js?v=6` restait en cache : **toujours monter le `?v=` d'un JS modifié** (config.js → v7, classements.js → v16, sur toutes les pages).
- **Classement** : 20 lignes, la 21e dépasse en fondu (masque CSS `.table.fold`), bouton « Afficher plus ▾ » / « Afficher moins ▴ » sous le tableau, dépliage animé (max-height + masque qui glisse, 0,7 s). Une recherche montre tous les résultats ; changer de tri replie. Testé en local (ordinateur et mobile 375 px). style.css → v11, classements.js → v17.
- **108 pts de Dex en un vol** : impossible avec le barème (record de Dex : 9 kills air-sol en un vol, 67 min max → ~78 pts au plus). Erreur de lecture probable (total lu). Il n'existe pas de journal des points par vol. Renommages : site seulement, pas Discord.

## 13/11/2026 : carte live hors Caucase + règles d'animation
- **Carte live** : plus de limite de déplacement (`setMaxBounds` retiré), dézoom jusqu'au niveau 5. Aux premières vraies positions, si les unités sont en Syrie, la carte montre toute la carte DCS Syrie (Chypre, Liban, Israël, nord de la Jordanie, sud de la Turquie : `THEATRES` dans `carte.js`) ; Caucase = vue d'avant ; autre carte = cadrage sur les unités. Le relais ne dit pas quelle carte tourne : c'est déduit de la position. Restent écrits « Caucase » en dur : « Serveur Foothold · Caucase », « Météo · Caucase », et seuls les aérodromes du Caucase sont dessinés. Testé en local avec de fausses positions, pas pendant une vraie mission.
- **Animations** (liste de règles de Thibaud, les ✅ seulement) : appui à 0,97 sur tous les boutons et cartes cliquables ; menu ☰ en 200 ms depuis le coin du bouton à l'échelle 0,95, refermé vers lui en 160 ms ; ☰/✕ et « Afficher plus / moins » en fondu enchaîné avec échelle et flou (classe `.xf` dans style.css, `.x` = second état) ; lignes du classement décalées de 30 ms à l'arrivée (`BSMotion.stagger`, rien n'est masqué d'avance) ; onglets Tous / En vol / IA de la carte en fondu enchaîné (`BSMotion.swap`, View Transitions locale) ; sorties ~20 % plus courtes (tiroir pilote 300 → 240 ms, visionneuse photo, fiche avion de la carte qui sort de son coin à 0,95). Écartés volontairement : étirement de 12 %, trajectoires en courbe ; pas faits : pulsation de réussite, élastique, layout ID. Versions : style.css v12, motion.css v2, motion.js v7, layout.js v9, classements.js v18, carte.js v20, aerobatics.js v7.

## 12/11/2026 soir : mission Syrie « Chemical Silent » (codé, injecté, PAS testé en jeu)

Mission à part (pas la carte multi) : 3 Hornets SEAD + 2 F-117 IA, nuit, Truman. Tout est dans `serveur BS\missions\chemical-silent\` :
`chemical_silent.lua` (apparition des F-117 à la zone « Spawn 117 », départ des F-117 et du KC-135 quand les 3 radars de tir sont morts,
F10 S-3B d'urgence, bombes suivies avec explosions et feu, réussite à 4 hangars avec annonce Discord par `dcsbot.sendEmbed`),
`test_hors_jeu.lua` (banc d'essai avec le Lua de DCS), `kneeboard.html` + `generer_kneeboard.ps1` (5 pages CS01-CS05),
`injecter.ps1` (script + déclencheur + briefing + kneeboards, relançable, sauvegarde dans `bakup\`), `radio_a_valider.md`.
Voix : 14 répliques (`generer_voix.py`), Overlord et Shell en gros effet radio (`fr_commandement_radio`, `fr_militaire_radio`
dans `voix-ia\generer.py`), injectées et actives, gardées par un déclencheur MISSION START. F-117 : pas de ravitaillement
(perche rigide), retour direct à Akrotiri. **Volée le 12/11 : succès** (3 SAM, 4 hangars ; DexWayOff dérouté sur Beyrouth,
Branch et Breakdown appontés). .miz déposée pour Weefe. Carte live et stats de base : rien à faire si la mission tourne sur le serveur du bot ;
scores Blue Sky (heures, records, sans points) : plus tard.

**12/11 nuit, Blue Sky Ops :** dernière opération = Chemical Silent (`web/data/ops.js`, photo `assets/ops/f117-nvg-ville.webp`, `demo: false` : le bandeau « opération d'exemple » disparaît). Une case vide (ex. durée) est masquée (`js/pages/ops.js`). Vérifié en local, poussé.

**13/11, stats de Chemical Silent :** le script de la mission n'écrivait pas de `Scores.lua` → le vol du 12/11 (serveur de Weefe, mission 56 en base) n'avait rien rapporté. Vols repris du `debrief.log` de Thibaud (recoupé avec `statistics` de DCSServerBot) et ajoutés à la main dans `bluesky_scores` sur R2D2, **sans points** : Breakdown +1 vol, 5 557 s, +1 appontage, +1 kill air-sol (Flap Lid) ; Branch +1 vol, 6 054 s, +1 appontage, record vol le plus long 6 054 s (12/11) ; WaveOff (Dex) +1 vol, 3 896 s, +1 atterrissage (Beyrouth), +1 kill air-sol (Fan Song). Altitude / vitesse / ravitaillement : pas de trace (pas de Tacview, aucun ravitaillement dans le journal). Sauvegardes : `~/backups/bluesky-bot/dcsserverbot-avant-chemical-silent-2026-11-13.dump`, `mission/bakup/scores-R2D2_2026-11-13_avant-chemical-silent.txt`. Bot R2D2 relancé (aucune mission en cours) ; le site se mettra à jour à la prochaine lecture d'un `Scores.lua` (prochain serveur en ligne).
- Mission jouée **une seule fois**, pas de branchement continu au site (décision de Thibaud le 13/11) : la partie stats ajoutée au script a été retirée, .miz réinjectée et redéposée sans elle.
- Bug de script vu en vol : en caméra F11, les 3 sites (SA-2, SA-3, SA-10) étaient détruits, mais le départ des F-117 n'a jamais eu lieu ; l'équipage a considéré la mission réussie. Côté serveur, le journal n'a enregistré ni coup ni destruction sur le radar du SA-3 (`SA3 shr`), d'où le blocage du déclencheur (il attend les 3 radars). Pas corrigé : la mission ne sera pas relancée.
## 13/11 — Zones « Destroy cap »
- Thibaud a posé 2 zones quad `Destroy cap` et `Destroy cap-2` (bandes de ~3 km). Script : liste `DestroyWatch` (groupes
  HOST A/A AERA + zone CAP), vérifiée toutes les 2 s ; un avion qui entre dans une zone est supprimé (`unit:destroy()`, aucun point).
  Spawn ENI non concerné.
- Correction : `"f14 cap"` → `"F14 cap"` dans `CAP_GROUPS` (nom réel du groupe, la F14 ne spawnait jamais).
- Menu SPAWN → HOST A/A AERA (Mig21/Mig29/Su27, 4 groupes chacun + Clear hostile) toujours présent dans le script ;
  Thibaud ne le voit plus en jeu : à revérifier avec le dcs.log d'une partie (aucune partie dans le log du 13/11).
- Injecté le 13/11 à 16 h 18, DCS fermé (sauvegarde `bakup\…_2026-11-13_16-18-22.miz.bak`), kneeboard intact. Pas testé en jeu.
- 13/11 (suite) : **poser hors aéroport = points du vol ÷ 2** (`OFFFIELD_DIVISOR`). Compte comme aéroport : Place donnée par DCS
  (aéroport, FARP, navire), sol de type piste, ou moins de 3 km (`LAND_FIELD_M`) du centre d'une base. Kills comptés, missions
  à code non touchées. Message « Pose hors aeroport (pres de X) » + ligne « points divises par 2 (-N) ».
- 13/11 : **F10 > DEBUG > Revalider l'atterrissage** : si un vol est encore actif, joueur au sol et < 10 km/h (`LAND_CHECK_MAX_MPS`),
  l'atterrissage est validé comme un vrai (même règle hors aéroport, PA compris). Test hors jeu `tools/test_atterrissage.py`
  (+ Destroy cap) ; `test_missions_code.py` adapté. Injecté à 16 h 31, DCS fermé (`bakup\…_2026-11-13_16-31-23.miz.bak`). Pas testé en jeu.
- Train : idée retenue par Thibaud. Décidé : mission à code (MISSIONS > AIR-SOL), bonus au prorata comme les convois ; en attente du groupe train posé par Thibaud. Points déjà injectés : wagon = véhicule (2 pts), loco 3 pts (`POINTS.LOCOMOTIVE`).

## 15/11/2026 : outillage Claude Code appliqué depuis le rapport /insights (rien de changé dans la mission ni le site)
- **`serveur BS\CLAUDE.md`** (racine, nouveau) : langue, workflow .miz (DCS fermé vérifié, sauvegarde, tests, checklist en jeu, éditeur qui efface), déploiement (git WSL + gh, scp vers R2D2, Code.gs à recoller), règles de jugement (stats extrêmes vraies, tracer avant de corriger, questions avant une feature floue).
- **`site\mission\injecter_script.ps1`** (nouveau) : remplace `l10n/DEFAULT/script Caucase.lua` dans la .miz DAY de Saved Games (le nom interne n'est plus `multi jours thib.lua`), refuse si DCS tourne, sauvegarde horodatée dans `bakup\`, relit l'archive et compare à la source, recopie le .lua à côté. Testé sur une copie de la vraie .miz : 88 entrées, identique. La .miz de `site\mission\` est une vieille copie (37 entrées).
- **Skill `/ship-mission`** (`serveur BS\.claude\skills\ship-mission\SKILL.md`) : DCS fermé → tests `site/tools/test_*.py` → injection → git → scp R2D2 → passation → checklist en jeu.
- **Hooks** (`serveur BS\.claude\settings.json` et `site\.claude\settings.local.json`, ignoré par git ; scripts dans `serveur BS\.claude\hooks\`) : toute commande PowerShell/Bash contenant `.miz` est refusée si `Get-Process DCS*` répond ; après une modif de `script Caucase.lua`, les 7 tests lupa sont relancés (1 s) et l'échec remonte à Claude. Testés avec du JSON simulé.
- **`APRES-MAJ-DCS.cmd`** (racine) : se relance en admin et lance `claude -p` pour revérifier `MissionScripting.lua` (io, lfs, require, package commentés ; os reste bloqué). Pas lancé en réel.
- Encodage : les `.ps1` avec accents sont en UTF-8 **avec BOM** (sinon PowerShell 5.1 affiche du charabia).
- Non fait (chantiers du rapport « à l'horizon ») : harness complet qui rejoue des scénarios, pipeline de release en une commande avec changelog Discord, agents parallèles par couche.

## 15/11/2026 : harnais hors jeu qui rejoue des parties (script et .miz pas touchés, rien injecté, rien commité)
- **Une commande : `python site/tools/run_tests.py`** (8 tests en parallèle, 0,6 s). Le hook `serveur BS\.claude\hooks\tests-lua.ps1` la lance après chaque modif de `script Caucase.lua` (et rien d'autre) ; `site\mission\injecter_script.ps1` la lance avant d'injecter et **refuse l'injection** si un test échoue. Hook testé avec du JSON simulé (autre fichier : rien ; script : OK ; un test en échec : bloqué). Injecteur : syntaxe vérifiée, pas lancé (DCS ouvert).
- **`site\tools\mocks\`** : un seul faux DCS + MOOSE (`fakedcs.lua`, inventaire de toutes les API du script en tête de fichier) qui charge le **script entier**, pas des morceaux : monde (unités, groupes, statiques, aérodromes, zones), horloge et timers, événements (MOOSE puis gestionnaires DCS), menus F10 par coalition et par groupe, messages et sons avec leurs destinataires, Scores.lua écrit dans un dossier temporaire, bot qui recopie les places des multi-places dans `BSCrew` toutes les 5 s. Comme le vrai jeu : `SPAWN:New` / `SPAWNSTATIC:NewFromStatic` plantent si le modèle manque, une erreur dans un timer / événement / clic F10 est attrapée et notée, `os` bloqué. `mission_defaut.lua` = les objets que le script attend, noms exacts du script ; `scenario.lua` = moteur (actions et vérifications listées en tête) ; `fakedcs.py` = chargement Python.
- Les 6 anciens tests du script (`test_atterrissage`, `test_equipage_en_vol`, `test_kill_distance`, `test_missions_code`, `test_records_garde_fou`, `test_voix_accueil`) utilisent maintenant ce faux partagé (Lua 5.1 comme DCS). `test_missions_code` garde son monde monté à la main (joueurs, cibles) branché sur 5 fonctions DCS. `test_fusion_scores` (plugin du bot, pas le script) inchangé.
- **Scénarios** (`site\tools\scenarios\*.lua`, lancés par `test_scenarios.py`) ; un scénario qui échoue affiche ce qui manque et les derniers messages :
  - `chronologie_complete` : Dex apparaît en AH-64 à Sukhumi (accueil, voix c00 à +10 s, arbre F10 complet), mode Blue Sky, lance Base Gudauta, décolle ; Weefe se connecte en place 2 en vol et rejoint la mission avec le code ; kill d'un T-72 à 4 km (2 pts en attente chacun, « Distance de tir : 2.2 NM », renforts activés, CONVOIS > Convoi Gudauta / Soukhoumi apparaissent) ; base capturée (Tor + T-72 : prorata 30 pts chacun, « Gudauta est tombee », voix c33, BASES passe à Sochi) ; pose dans l'herbe à 25 km (Dex 42 → 21, Weefe 41 → 20, « points divises par 2 ») ; fin de mission : Scores.lua vérifié champ par champ (points, kills, atterrissages, heures Blue Sky, distances de kill, rang).
  - `bug_menu_host_aa` : SPAWN > HOST A/A AERA complet (Mig21/Mig29/Su27 1 à 4 + Clear hostile), Mig29-2 fait apparaître `29-2#001` en vol, Clear hostile l'efface, menus toujours en un seul exemplaire après changement de slot.
  - `bug_menu_host_aa_croix` + sonde : retire un à un chacun des 115 objets de la mission de test ; **seules les 12 statiques `s-croix-1` à `s-croix-12` arrêtent le script** (voir plus bas).
  - `bug_petrol_deja_detruit` : derricks = Airbase à vie 0 (pas des statiques) ; la mission les trouve (3 cibles), avance par événement Dead (« reste 2 »), bonus égal 20 pts (en attente pour Dex en vol, validés pour Weefe au sol), puis seulement « objectif deja detruit ». Vérifié : avec l'ancien code (`coalition.getStaticObjects`), le scénario retombe sur « deja detruit ».
  - `bug_equipier_en_retard` : Weefe quitte son Hornet en vol (marqué « mort »), monte dans l'AH-64 de Dex, DCS le donne comme pilote (fantôme) : vol démarré ≤ 10 s, kill à 5 km crédité aux deux, atterrissage validé aux deux (3 pts chacun, Weefe 2 vols, 0 mort). Vérifié : sans la remise à zéro de `PlayerLife` à l'arrivée sur un siège, le scénario échoue.
- **Trouvé, pas corrigé (à décider par Thibaud)** : s'il manque une seule des statiques `s-croix-1` à `s-croix-12` dans la .miz (renommée ou supprimée dans l'éditeur), `SPAWNSTATIC:NewFromStatic` plante à la ligne 1376 au chargement : tout ce qui suit n'existe pas (menus SPAWN dont HOST A/A AERA, TANKERS, MISSIONS, CODE, missions, Spawn ENI, CAP, renforts). STATISTIQUES / MODE BLUE SKY / DEBUG restent, puis une erreur `AddMissionMenusForGroup` à chaque apparition. C'est la seule façon trouvée de perdre HOST A/A AERA ; elle colle au bug du 13/11 seulement si les autres menus manquaient aussi. À vérifier dans le `dcs.log` de la partie : `SPAWNSTATIC:New: There is no static declared in the mission editor with SpawnTemplatePrefix = 's-croix-…'`. Correctif possible (pas fait) : ignorer une statique absente avec un `env.warning` au lieu de planter.
- Limites : `mission_defaut.lua` reprend les noms du script, pas ceux de la vraie .miz (DCS ouvert, .miz pas lue) → à recouper une fois DCS fermé. Comportements MOOSE copiés de mémoire : plantage de SPAWN / SPAWNSTATIC sur modèle absent, `EventData.Place` rangé dans un AIRBASE MOOSE (sans `isExist`) : si c'est bien le cas, `LandPlace` n'utilise jamais la Place de DCS et décide toujours à la distance (< 3 km d'une base ou sur piste), ce qui donne le même résultat. Zone « au hasard » = centre de la zone. Un test hors jeu n'est pas un test en jeu.
- Reste (hors périmètre de cette session) : le skill `/ship-mission` (étape 2) et `serveur BS\CLAUDE.md` citent encore `test_*.py` un par un, à remplacer par `run_tests.py`.

## 15/11/2026 : statiques de la Croix blindées (script, PAS injecté)
- Trouvé par le harnais : s'il manquait une des 12 statiques `s-croix-1` à `s-croix-12` dans la .miz, `SPAWNSTATIC:NewFromStatic` plantait au chargement et tout ce qui suit disparaissait (SPAWN dont HOST A/A AERA, TANKERS, MISSIONS, CODE, CAP). Cause possible du menu HOST A/A absent du 13/11 (à confirmer dans le `dcs.log` de cette partie : `SPAWNSTATIC:New: There is no static declared`).
- `script Caucase.lua` : chargement de chaque statique dans un `pcall` ; si elle manque, avertissement `[CROIX] statique s-croix-N absente de la mission, ignoree` dans dcs.log et le Reset Croix la saute (message « 11/12 statics recrees »). Sauvegarde : `bakup\script Caucase_2026-11-15_avant-blindage-croix.lua`.
- Tests : scénario `bug_menu_host_aa_croix` inversé (une statique manquante → tous les menus présents, Reset Croix 11/12) ; la sonde de `test_scenarios.py` exige maintenant qu'**aucun** objet manquant ne coupe HOST A/A AERA. `run_tests.py` : 8/8.
- **Pas injecté** dans la .miz, pas poussé, pas testé en jeu. Checklist en jeu : F10 > SPAWN > HOST A/A AERA présent ; Reset Croix → « 6/6 groupes, 12/12 statics recrees » ; aucune ligne `[CROIX] statique ... absente` dans dcs.log (sinon une statique a été renommée dans l'éditeur).

## 15/11/2026 soir : harnais recoupé avec la vraie .miz (DCS fermé, .miz lue seulement)
- .miz DAY du 14/11 20 h 36 lue (174 groupes, 233 statiques, 7 zones) et comparée aux noms du script. **Les 12 statiques `s-croix-1` à `s-croix-12` y sont** : la piste Croix n'explique pas le HOST A/A absent avec cette .miz. Script rechargé dans le faux DCS avec les 407 objets de la vraie .miz : chargement complet, HOST A/A AERA présent. Cause du 13/11 toujours inconnue → il faut le `dcs.log` de cette partie.
- **2 vrais bugs trouvés** (corrigés ensuite, voir plus bas) :
  - **Spawn Convoi** : le script tire au sort `conv-1` à `conv-8` (ligne 1463, `CONVOIS`), la .miz n'a que `conv-1` à `conv-5`. 3 fois sur 8, rien n'apparaît, sans message ; dcs.log : `SPAWN:New: There is no group declared in the mission editor with SpawnTemplatePrefix = 'conv-7'`. Rejoué : 6 clics ratés sur 16. Correctif : réduire la liste à 5, ou ajouter conv-6 à 8 dans l'éditeur.
  - **F-14 de la zone CAP** : dans la .miz le **groupe** s'appelle `f14 cap` (minuscules) ; `F14 cap` est le nom de son **unité**. La « correction » du 13/11 (`"f14 cap"` → `"F14 cap"` dans `CAP_GROUPS`, ligne 2662) a pris le nom de l'unité : le F-14 ne peut toujours pas apparaître, dcs.log au lancement : `BLUESKY : groupe absent de la mission : F14 cap`, et une vague sur 10 est ratée (15 s de retard). Correctif : remettre `"f14 cap"`.
- **Les 2 bugs corrigés** à la demande de Thibaud (`script Caucase.lua`, sauvegarde `bakup\script Caucase_2026-11-15_avant-convoi-f14.lua`) : `CONVOIS` = `conv-1` à `conv-5` ; `CAP_GROUPS` contient `"f14 cap"`. Nouveau scénario `bug_convoi_f14_cap` : 16 clics Spawn Convoi = 16 convois, le F-14 de la zone CAP apparaît ; sur l'ancien script il échoue (10 convois sur 16, F-14 jamais apparu, erreur `Zone CAP : attempt to index field '?'` à chaque tirage du F-14). `run_tests.py` : 8/8. **Pas injecté**, pas poussé, pas testé en jeu. Checklist en jeu : F10 > SPAWN > Spawn Convoi plusieurs fois → un convoi à chaque clic ; SPAWN > Zone CAP > Activer et abattre quelques vagues → un F-14 finit par sortir ; au lancement, plus de ligne `groupe absent de la mission : F14 cap` dans dcs.log.
- **Injecté le 15/11 à 18 h 54**, DCS fermé, avec `injecter_script.ps1` (tests 8/8 avant) : script avec Convoi, F-14 CAP **et** le blindage Croix de l'autre session. Sauvegarde d'avant : `Blue sky multi\bakup\Blue Sky Multi-joueur DAY_Caucasus_2026-11-15_18-54-23.miz.bak`. Relu : 88 entrées (mêmes noms qu'avant), seule l'entrée du script a changé, 25 pages kneeboard intactes, script identique à la source, md5 de la .miz `857cae06da2708be29793beb9b308170`. Script recopié à côté de la .miz. **Pas poussé sur GitHub, pas déposé pour Weefe, pas testé en jeu.**
- `mission_defaut.lua` : `conv-1` à `conv-5` et groupe `f14 cap` (unité `F14 cap`), comme la .miz.
- **Testé en jeu le 15/11 au soir** (MSI, partie lancée à 19 h 04, la .miz injectée à 18 h 54) : Spawn Convoi, Zone CAP, HOST A/A AERA et Reset Croix marchent (dit par Thibaud). `dcs.log` lu jusqu'à 19 h 45 : 0 erreur SCRIPTING, pas de « groupe absent : F14 cap », pas de « [CROIX] statique … absente », aucun `SPAWN:New` raté ; MOOSE enregistre bien le groupe `f14 cap`. Vagues CAP vues dans le log : MiG-31, Su-33, Mirage 2000 (pas de F-14 sur ces 3 tirages, 1 chance sur 10 à chaque fois). F-14 considéré bon par Thibaud (groupe bien trouvé par MOOSE, scénario hors jeu OK) : ne plus le revérifier.
- Commit `d717237` (harnais + corrections + injecteur), poussé avec `77242e5`.
- **Déposé pour Weefe le 15/11 à 19 h 56** : .miz DAY dans `~/bluesky-bot/partage/fichiers/` sur R2D2, md5 `857cae06da2708be29793beb9b308170` identique des deux côtés ; l'ancienne (14/11) sauvegardée dans `~/backups/mission-weefe-avant-2026-11-15-convoi-f14-croix.miz`. Bot : plugin `bluesky`, panneau BLUE-SKY-CONTROL et scripts moteur identiques à `partage/maj` (rien de neuf depuis le 11/11). Weefe : clic **FICHIERS** seulement, puis lancer la nouvelle .miz. Explication pour Thibaud, avec schémas : `serveur BS\Harnais hors jeu.pdf` (7 pages, hors dépôt). Les sessions « Insights » et « harnais » rangées dans le groupe Blue Sky web ; le harnais vaut pour toute session ouverte dans `serveur BS` (ou `site\`), quel que soit son groupe. Slots joueurs, défenses des bases et cibles Factory restent des noms de test (la vraie .miz : `AH64 WP`, `18 WP`, `F18 CASE I`… ; derricks `Statique_g Derrick-2/3/4` + `Statique_g Plateforme pétrolière-1`, 4 cibles).
- **Injecteur testé sur des copies** (dossier temporaire, vraie .miz inchangée, md5 vérifié) : injection normale OK (88 entrées, script identique) ; avec un test en échec, refus, copie inchangée, aucune sauvegarde créée. Bug trouvé au passage et corrigé dans `run_tests.py` : lancé par l'injecteur (`mission\..\tools`), `test_missions_code` cherchait `voix-ia` au mauvais endroit et l'injection était toujours refusée (chemin maintenant résolu).

## 17/11/2026 : école radio Tu-95 / Su-34 pour le bot IA de Weefe
- `voix-ia\ecole-radio\TU95\ecole-radio-TU95.md` (calls c01-c11) et `SU34\ecole-radio-SU34.md` (c12-c25) : toutes les coms des deux interceptions (COMMANDEMENT, chasseur, RF-59, VVS 34), texte du script + texte dit par la voix (retranscrit avec faster-whisper de `voix-ia\.outils`, corrigé à la main) + nom du .ogg ; voix copiées de `validees\` dans `voix\`. Hors dépôt.
- Zips `ecole-radio-TU95.zip` et `ecole-radio-SU34.zip` déposés dans `partage/fichiers/` sur R2D2 (SHA-256 identiques, pas d'ancienne version). Weefe : bouton FICHIERS.

## 17/11/2026 : SCRAMBLE à tout le serveur, son des records, voix d'accueil
- **SCRAMBLE** des interceptions (c01 Tu-95, c12 Su-34) joué à **tout le serveur** (`VoiceAll` dans `IcptLaunch`, comme le message) ; la suite (chasseur, Russes, ordres) reste aux membres (choix de Thibaud).
- **Record du serveur battu** : en plus du message à tous, `PA.ogg` (son de l'atterrissage) à **tout le serveur**, en vol ou au sol ; un seul son par tranche de 14 s (plusieurs records tombent ensemble en fin de vol). Test `tools/test_records_son.py`.
- **Voix d'accueil encore coupée** (Weefe, chez lui et ses joueurs, vers « kneeboard ») : cause **inconnue**. Vérifié : `c00_accueil.ogg` de la .miz = celui de `validees` (md5 13d0f2aa…), entier (7,03 s, finit sur « Bon vol »), même format que les voix qui passent (vorbis 24 kHz mono) ; aucun autre son au spawn dans les déclencheurs de la .miz. Ajout d'une ligne `BLUESKY : voix d'accueil lancee pour …` dans le `dcs.log` pour dater la coupure. À vérifier aussi : Weefe tourne-t-il bien sur la .miz du 15/11 ou plus (délai 10 s) ?
- **Livré le 17/11 à 21 h 16** : injecté DCS fermé (88 entrées, sauvegarde `Blue sky multi\bakup\…_2026-11-17_21-16-24.miz.bak`, script d'avant `mission\bakup\script Caucase_2026-11-17_avant-voix-serveur-records.lua`), commit 0bec5bd poussé, .miz déposée pour Weefe (md5 `0caf86b4f549321f45c12c5af78a61e1` des deux côtés, ancienne : `~/backups/mission-weefe-avant-2026-11-17-scramble-records.miz`). Weefe : FICHIERS puis nouvelle .miz. Pas testé en jeu.

## 20/11/2026 : point d'étape
- `/marker` et `/webadmin` masqués : déjà en place sur R2D2 (voir l'encadré du 09/11 en haut), rien à redéployer.
- **Dit par Thibaud** : Spawn ENI, renforts, voix (dont les 36 de Dawn Sentinel) et les autres systèmes de longue date marchent en jeu. Ne plus les présenter comme « pas testés » ni proposer de les retester ; une checklist en jeu reste utile seulement pour ce qui vient d'être modifié.
- Mémoire de Claude Code nettoyée (fiches périmées corrigées : Blue Sky Ops et livrées sont en ligne depuis le 06/11).

## 20/11/2026 : multiplicateur de série (codé, injecté, poussé, envoyé à Weefe, PAS testé en jeu)
- **Règle (choix de Thibaud du 20/11)** : vol valable = au moins 5 min ou 1 kill, posé sur une base (aéroport, FARP, PA), **puis moteur coupé**
  (événement EngineShutdown au sol) → série +1. Multiplicateur des points du vol (de combat seulement depuis la passe casseur, voir plus bas) = 1 + 0,5 × série, plafond ×3 : vol 1 ×1, vol 2 ×1,5,
  vol 3 ×2, vol 4 ×2,5, vol 5 ×3 (le multiplicateur s'applique au vol qui se pose, la série monte après, au moteur coupé).
  Pose hors aéroport ou train cassé sur PA = vol neutre (pas de bonus, série inchangée). Vol trop court = neutre. Redécoller sans couper = pas compté.
  **Remise à zéro** : mort, crash, éjection, slot quitté en vol (pilote ou place d'équipage). Fin de mission : rien ne change.
- Affichage : seulement le message d'atterrissage (« Serie : x1,5 (+2 pts) » + « Coupe le moteur pour valider… ») et un message au moteur coupé ;
  « Serie perdue. » dans le message de mort. Pas sur le site ni dans F10 (choix de Thibaud).
- Stockage : `serie` dans Scores.lua, **en chaîne** (`serie = "2"`) : `scores.py` (merge) garde alors la dernière valeur au lieu d'additionner
  les gains (un compteur qui baisse n'enlève jamais rien sur R2D2). Vérifié avec `merge` et `parse_scores` : rien à changer au bot ni à `Code.gs`
  (colonnes fixes, `serie` ignorée).
- Script : `STREAK_*`, `StreakMult`, `ResetStreak`, `LandStreak`, `StreakBonusLine`, `StreakHandler` (globales : le bloc principal était à 200 locales,
  limite de Lua 5.1, une locale de plus faisait planter le chargement). `CommitFlightKills` prend un 5e argument `mult`.
- Tests : scénario `tools/scenarios/serie_multiplicateur.lua` ; faux DCS : `EngineShutdown = 19` (fakedcs.lua), action `shutdown` (scenario.lua) ;
  stubs ajoutés dans `test_atterrissage.py` / `test_equipage_en_vol.py`. 9/9 OK.
- Sauvegardes : `mission/bakup/script Caucase_2026-11-20_avant-serie.lua` ; .miz `Blue sky multi\bakup\…_2026-11-20_03-21-21.miz.bak`.
  Injecté le 20/11 à 3 h 21, DCS fermé (88 entrées, script identique à la source).
- **À tester en jeu** : vérifier que DCS envoie bien EngineShutdown pour un joueur (F-18, puis hélico) ; deux moteurs = un seul +1 ; pas de « Serie perdue »
  en quittant le slot au sol après un vol (DCS envoie Dead en quittant le slot : protégé par `life.dead`, comme le compteur de morts).
- **Livré le 20/11 vers 3 h 30** : commit 55b3883 poussé sur `main` (auteur `thibaero278` passé en `-c user.name/user.email` : le git de WSL n'a pas d'identité).
  .miz du MSI déposée pour Weefe dans `partage/fichiers/` (md5 aaa52a26…, HTTP 200 sur le port 8099, 16 725 368 octets). L'ancienne (md5 0caf86b4…,
  identique à la .miz du MSI d'avant ce soir : seul le script change) est dans `~/backups/mission-weefe-avant-2026-11-20-serie.miz`, remise depuis le
  `.miz.bak` local (le `cp` sur R2D2 avait échoué : guillemets mangés par PowerShell → ssh ; utiliser des guillemets doubles autour de toute la commande).
  Bot : rien de neuf. Weefe : **FICHIERS / MAJ** dans BLUE-SKY-CONTROL, puis lancer la nouvelle .miz.

## 20/11/2026 : arrondis emboîtés du site (pas poussé)
- Règle de Thibaud : rayon extérieur = rayon intérieur + padding quand un élément arrondi est posé dans le coin d'un autre. Détecteur JS passé sur toutes les pages (1280 et 390 px de large).
- `web/css/style.css` (v13, appelée par les 12 pages) : barre de nav padding 8 partout (logo concentrique), `.seg` 23 px (`.mono-seg` 20 px) au lieu de 999 (faux quand il passe sur deux lignes sur mobile), `.live-chip` 29 px + badge EN DIRECT sans retour à la ligne, `.grade-card` 29 px padding 16, vignettes de la galerie 22 px, légende et fiche avion de la carte 9 px (24 de la carte − 15 de retrait).
- Laissés exprès : bouton « S'inscrire » de l'encart Prochain vol (padding 22-36 px, il faudrait un rayon de 41-55 px), boutons pilule de la fiche avion (la fiche suit le coin de la carte). Rien de commité ni poussé.

## 20/11/2026 : passe « casseur » sur la série, puis bonus sur les points de combat seulement (injecté, poussé, envoyé à Weefe, PAS testé en jeu)
- Question de Thibaud, à poser avant chaque mise en ligne : « si j'étais un joueur qui voulait casser cette fonction, je ferais quoi ? ». Ajoutée au skill `/ship-mission` (nouvelle étape 3, les suivantes décalées) et à la mémoire de Claude Code.
- Attaques rejouées sur le vrai script dans le faux DCS : détail hors du dépôt public, dans `serveur BS\banc-casseur\failles-ouvertes.md`. Bloqué : coupures moteur à répétition, slot quitté en vol, pseudo piégé. Ouvert : deux serveurs ouverts en même temps (pas traité).
- **Choix de Thibaud (20/11, 4 h) : B seulement.** Le multiplicateur ne touche plus que les points de combat (kills, missions), plus ceux du temps de vol (`CommitFlightKills` : `combat = f.points - f.timePts`). 1 h de pilote auto à ×3 = 12 pts au lieu de 36 (attaque rejouée : 26 pts au lieu de 50). **A refusé** (vol valable = 5 min **et** des points de combat) : micro-vols d'1 kill et tours de piste de 5 min montent toujours à ×3, c'est voulu. Deux serveurs : pas traité.
- Test `serie_multiplicateur` adapté (vol 2 : kill de 2 pts à ×1,5 → +1 ; vol 4 à ×2 sans bonus sur le temps ; total 11) et vérifié en échec sur l'ancien script. `run_tests.py` 9/9. Sauvegarde : `mission\bakup\script Caucase_2026-11-20_avant-serie-combat.lua`.
- **Livré** : injecté le 20/11 à 4 h 08, DCS fermé (88 entrées, sauvegarde `Blue sky multi\bakup\…_2026-11-20_04-08-03.miz.bak`, script recopié à côté) ; commit 872cb03 poussé ; .miz déposée pour Weefe à 4 h 09 (md5 `187a2b5e937465a95a8dcdd77a097d25` des deux côtés, 16 725 435 octets ; ancienne dans `~/backups/mission-weefe-avant-2026-11-20-serie-combat.miz`). Bot : rien de neuf. Weefe : **FICHIERS** puis lancer la nouvelle .miz.
- **Checklist en jeu** (ce qui change) : vol avec un kill à ×1,5 ou plus → « Serie : x1,5 (+N pts) », N calculé sur le kill seulement ; vol sans kill à ×2 ou plus → « Serie : x2 » sans « (+… pts) ». Encore à voir depuis la livraison de la nuit : EngineShutdown bien reçu (F-18 puis hélico), deux moteurs = un seul cran. Casseur : Alt+F4 en vol puis retour → série à 0 attendue ; un rebond à l'atterrissage donne-t-il deux « DECOLLAGE DETECTE » dans le `dcs.log` ?

## 20/11/2026 : passe « casseur » sur les menus F10 de la mission DAY (script et .miz pas touchés, rien injecté ni commité)
- Rejoué dans le faux DCS sur le script injecté à 4 h 08 (série sur les points de combat), avec la composition réelle de la .miz lue en lecture seule (DCS fermé) : Mig21-4 / Mig29-4 / Su27-4 = 4 avions, convoi = 6 blindés, Croix = 27 véhicules + 12 statiques (Su-34, Su-25T, Tu-22M3, Su-24MR, PC), tankers tous bleus (S-3B et A-6 décollent du pont du PA), 3 groupes joueurs à 4 places (`F18 CASE I `, `Aerobatics Team `, `Aerobatics Team 2`).
- 15 scénarios d'attaque + 2 témoins à attente fausse (ils échouent bien) dans le dossier de notes des sessions, `side-session-notes\local_f2ea3a66…\casseur-menus-f10\` (hors dépôt, `python lancer.py`, 2 s). Pas dans `tools\scenarios\` : ils prouvent des trous ; à retourner en tests une fois corrigés. `run_tests.py` 9/9.
- **10 trous trouvés** (3 hauts, 5 moyens, 2 faibles) : détail hors du dépôt public, dans `serveur BS\banc-casseur\failles-ouvertes.md`.
- **Bloqué** : double clic Reset Croix, HOST Naval AERA ×3 (une activation), relance d'une mission ou d'une interception en cours, code rejoint deux fois, appel radio d'interception par un non-membre ; DEBUG refusé en vol et à 72 km/h, 2e clic sans effet, posé en campagne divisé par 2 ; 10 changements de slot rapides : menus présents une fois (limite : le faux fusionne les menus de même nom comme MOOSE).
- **9 corrections proposées, pas faites (choix de Thibaud)**, et checklist en jeu : dans `serveur BS\banc-casseur\failles-ouvertes.md`.

## 20/11/2026 : passe « casseur » sur le site, le relais et le bot (graves + moyennes corrigées, déployé le 20/11 à 14 h 54)
- Règle (demande de Thibaud) : avant toute mise en ligne du site, de `Code.gs` ou du bot, sur ce qui change : « si j'étais un utilisateur qui voulait casser cette fonction, je ferais quoi ? ». Inscrite dans `serveur BS\CLAUDE.md` (Déploiement) et dans la mémoire de Claude Code ; la mission garde l'étape 3 de `/ship-mission`.
- Première passe sur tout le code existant : 4 zones (site, relais Apps Script, bot côté Discord, scores/DCS/infra), 54 attaques rejouées dans des bancs locaux (rien envoyé au vrai relais, à R2D2 ni à Discord), chacune contre-vérifiée par un second agent : aucune réfutée, 5 rétrogradées. Bilan : **2 graves, 8 moyennes, 29 basses, 15 qui tiennent**.
- Bancs et constats complets : `serveur BS\banc-casseur\` (un dossier par zone, `constats_reprise.json`, `bot-discord\constats_premiere_passe.json` ; sans les images du site ni l'historique git, à recopier si besoin).
- Coût : ~3,2 M de tokens et deux coupures de la limite d'usage (4 agents Opus en parallèle vident la fenêtre de 5 h en ~30 min). Prochaines passes : seulement ce qui change, un ou deux agents.
- **Graves** :
  - RELAIS-1 : un pseudo DCS qui commence par « = » devient une formule dans la feuille « Pilotes » (`Code.gs:55-67`, `setValues` sans la protection `cell()` de `suppression_`). « =Demandes!C2 » afficherait sur le site le pseudo Discord d'une demande RGPD ; les tags « =JTF= » s'affichent #ERROR!. Correction : `cell()` sur les noms et les valeurs Serveur. À vérifier dans une copie du classeur.
  - SCORES-1 : vol des stats d'un pilote que le bot ne connaît pas encore (aucune ligne dans `players`) : prendre son pseudo une fois puis reprendre le sien → `consolidate()` verse tout chez le voleur et efface la fiche. Correction : ne fusionner tout seul que les alias manuels, signaler ceux trouvés par UCID. À compter sur R2D2 : fiches de `bluesky_scores` absentes de `players` et `players_hist`.
- **Moyennes** : SCORES-3 (alias d'un seul mot « Branch » / « Breakdown » dans `bluesky.yaml` de R2D2 : n'importe qui sous ce pseudo charge ses morts et TK chez Weefe ou Thibaud) ; SCORES-4 (pseudo exact d'un autre : aucune alerte alors que le bot a l'UCID) ; SITE-1 (le site fusionne sans tenir compte des majuscules : « BREAKDOWN » va sur la fiche de Thibaud) ; RELAIS-2 (effacement demandé pour un autre : aucune preuve d'identité, ajouter un MP de confirmation dans CONFORMITE.md) ; RELAIS-3 (0,6 GET/s sur `?format=mission` épuise le quota Properties : carte, briefings puis envois du bot tombent pour la journée ; mettre en cache) ; BOT-1 (`/enligne` et le sondage sans `AllowedMentions.none()` : un pseudo « <@id> » fait sonner quelqu'un, « @everyone » si le bot en a la permission) ; BOT-2 (pseudo Discord insultant publié sur le site par le sondage, gardé même après un bannissement) ; BOT-5 (tous les événements Discord partent sur le site et en popup en jeu : 26 événements bidon font sortir la vraie mission ; dépend de qui peut créer des événements).
- **Basses** (29, non traitées) : détail hors du dépôt public, dans `serveur BS\banc-casseur\failles-ouvertes.md` et `banc-casseur\constats_reprise.json`.
- **Tient** : XSS par tous les champs (tout est échappé, contournement du markdown tenté), adresse trafiquée, double clic, clic droit sans rôle, code dans un nom d'événement ou un pseudo (double `%q`), aucun token (relais ni Discord) dans le dépôt public, spam du chat en jeu.
- **À vérifier en vrai** : côté Discord, fait au déploiement (plus bas) ; le reste (DCS, R2D2) dans `serveur BS\banc-casseur\failles-ouvertes.md`.
- **Choix de Thibaud : graves + moyennes. Corrigé et déployé le 20/11** :
  - Bot (`commands.py`, `scores.py`) : seuls les alias manuels de `bluesky.yaml` fusionnent ; un alias trouvé par l'UCID et un pseudo porté par plusieurs comptes DCS sont **signalés** (journal + salon d'audit de DCSServerBot, une fois) ; `/supprimer_pilote` garde les pseudos du même UCID (liste montrée avant le oui) ; `/enligne` et le message du sondage en `AllowedMentions.none()` ; sondage : un membre parti ou banni n'est plus publié. `scores.py` : `_owners`, `shared_names`.
  - `bluesky.yaml` : alias `'Branch'` et `'Breakdown'` retirés (copie locale faite, sauvegarde `….avant-casseur-2026-11-20.bak` ; R2D2 fait aussi, `'Xerion I Smokey'` gardé).
  - `Code.gs` : `cell_()` (apostrophe devant = + - @) sur les lignes Pilotes, Serveur, Changelog et Demandes ; `mission_()` lit le cache, et Properties seulement pour un id de la liste MISSIONS ; live remis en cache quand il manque ; envoi « missions » mis aussi en cache. Recollé et redéployé par Thibaud le 20/11 (le relais répond).
  - Site : `mergePilots` / `loadServer` (`data.js`) et `carte.js` comparent les pseudos exacts (majuscules comprises), `Object.create(null)`, clé à part pour un groupe d'alias (un joueur nommé « Breakdown » tout court reste à part). Alias de `config.js` comparés aux 23 pilotes du relais public : tous exacts, aucune fusion perdue.
  - `CONFORMITE.md` § 5 : MP Discord de confirmation avant d'effacer. `bot BS\README.md` à jour.
  - Vérifié : `run_tests.py` 9/9 (test ajouté dans `test_fusion_scores.py`) ; bancs rejoués sur le code corrigé (`banc-casseur\`) : vol UCID bloqué + alerte (`scores-dcs-infra\sortie_a1c_apres_correctif.txt`), RELAIS-1 plus aucune formule, RELAIS-3 50 400 GET → 685 accès Properties (avant : quota vidé), BOT-1 mentions coupées, BOT-2 banni plus publié, SITE-1 « BREAKDOWN » à part ; site local (classements, accueil, carte) avec les vraies données : 23 pilotes, top 3 inchangé, 0 erreur console.
- **Déployé le 20/11** :
  - GitHub : commit 9a1528c (8 fichiers ; `.gitignore` modifié par une autre session laissé de côté). Site en ligne vérifié (nouveau `data.js` / `carte.js` servis).
  - R2D2 : sauvegardes `~/backups/{commands.py,scores.py,bluesky.yaml,bot.yaml}.avant-casseur-20261120` ; plugin envoyé par `scp` dans `DCSServerBot/plugins/bluesky/` et les deux copies de `partage/maj` (md5 `5831e995…` / `c18d09bc…` partout, = local) ; `bluesky.yaml` : `'Branch'` et `'Breakdown'` retirés ; `bot.yaml` : `channels: audit: 1302699282700435667` (salon staff donné par Thibaud). Bot relancé à 14 h 54 (aucune mission depuis le 16/11) : « BlueSky loaded », aucune erreur, salon d'audit accepté au contrôle des salons.
  - Thibaud : `Code.gs` recollé et redéployé ; Discord → « Créer des événements » retiré à @everyone (BOT-5).
  - Première alerte réelle dès le démarrage : « Joshua » porté par 2 comptes DCS liés au même compte Discord : même pilote, pas une usurpation. L'alerte revient à chaque redémarrage du bot (mémoire des alertes non gardée).
  - Deux réglages à revoir vus dans le journal au démarrage (pas touchés) : dans `serveur BS\banc-casseur\failles-ouvertes.md`.
  - À voir sur Discord : le message « Joshua » dans le salon staff. Basses (29) non traitées.

## 23/11/2026 : capture des bases, crédits, achats, voix plus fortes, corrections (injecté, PAS testé en jeu)
Demandes de Thibaud du 23/11, décisions prises avec lui (questions à choix) :
- **Capture des bases** : base vidée (mission BASES réussie, structures comprises) = **blanche** (`setCoalition(0)`, capture native de DCS coupée) ; la suivante s'ouvre toujours à la destruction (choix de Thibaud). Passe **bleue** quand un transport joueur (Mi-8, UH-1, CH-47, Mi-24, UH-60L, C-130J) **embarque des troupes** posé sur une base bleue (aérodrome, FARP, PA) puis les **débarque** posé à moins de 3 km de la base blanche : F10 > MISSIONS > CAPTURE. 4 fantassins apparaissent, +20 pts à l'équipage. Troupes perdues à la mort / au respawn.
- **Structures** : les statiques rouges à moins de 8 km du centre d'une base (avions garés, bâtiments posés dans l'éditeur) comptent maintenant dans la mission BASES (épaves exclues). Dans la .miz du 20/11 : Gudauta +7, Sochi +14, Anapa +6.
- **Crédits par pilote** = points validés − `creditsSpent` (1 point = 1 crédit ; acheter ne baisse jamais les points ; les points déjà gagnés comptent). `creditsSpent` est un compteur additionné par R2D2 comme les kills (vérifié avec `merge`, rien à changer au bot ni à `Code.gs`). Affichés dans « Mes scores » et CAPTURE > Mes crédits.
- **Achats** (CAPTURE > Acheter… > base) : C-130 IA 60 cr (apparaît en vol à ~40 km au sud-est, se pose, capture, retiré 2 min après), hélico IA UH-60A 40 cr (même chose), CAP alliée 40 cr (2 F-15C armés, emport repris de la mission officielle FC3-F15C-01, 30 min au-dessus de la base). Un transport à la fois par base, une CAP à la fois par base ; transport pas posé après 40 min = retiré, crédits perdus. Créés par `coalition.addGroup` (pays USA), aucun modèle à poser dans l'éditeur.
- **Passe casseur** (7 attaques rejouées) : 1 trou corrigé (dans une patrouille à plusieurs avions, le plus riche payait les achats d'un autre) → **chacun paie sa part**, refus si l'un n'a pas assez (choix de Thibaud) ; test `tools/scenarios/casseur_achat_patrouille.lua`. 1 point bas laissé ouvert. Détail : `serveur BS\banc-casseur\failles-ouvertes.md`.
- **Spawn ENI > Désactiver** efface tous les avions ENI encore là (vague en cours et anciennes), message « N groupe(s) ENI retiré(s) ».
- **Voix du briefing pour qui rejoint** une mission avec le code (avant : seul le lanceur l'entendait) ; `PlayVoices` remplace l'ancien corps d'`OpVoice`.
- **Convois annoncés** à tout le serveur dès qu'ils partent (texte « Convoi repéré ! » + voix c38/c39/c40, l'une après l'autre).
- **Slots Blue Sky** (groupes `Aerobatics Team` et `Aerobatics Team 2`, Mozdok, 8 places) : mode Blue Sky actif d'office à l'apparition et repris après chaque atterrissage tant que le pilote reste dans l'avion.
- **Records** : nom de l'avion dans « RECORD BATTU » (`displayName` de DCS, en jeu seulement, pas sur le site) ; garde-fou vitesse : tout relevé > 850 m/s ignoré (`RECORD_SPEED_MAX`). Vol resté ouvert à une réapparition (aucune sortie reçue, ex. plantage du client) : compté comme slot quitté en vol au lieu d'être perdu.
- **R2D2** (sauvegarde `~/backups/scores_avant-records-joker-breakdown_2026-11-23.tsv`) : record de vitesse de Joker (1 154 m/s du 15/11, coupure réseau) remis à 0 ; vol le plus long de Breakdown mis à 12 000 s (3 h 20 sur le MSI, date inconnue ; cause de la perte non trouvée : les `dcs.log` du MSI gardés depuis le 15/11 n'ont pas de partie aussi longue). Bot relancé à 23 h 03 (aucun serveur en ligne), « BlueSky loaded », valeurs vérifiées après relance. Le site se mettra à jour à la prochaine lecture d'un `Scores.lua`.
- **Smokey** : le site affiche déjà « Smokey » (classements testés en local avec les vraies données ; l'accueil montre « SMOKEY / Xerion · AWACS », comme « BREAKDOWN / Thibaud »). Rien changé : demander à Thibaud une capture de l'endroit où il voit « Xerion Smokey ».
- **Voix** : accueil `c00` refaite de zéro (`voix-ia\generer_accueil.py`, prise graine 1, 7,7 s ; ancienne gardée en `validees\c00_accueil_ancienne_2026-11-10.*`) ; les 45 voix de la mission montées de +2,3 à +4,6 dB (−16 → −11 à −13 LUFS, crêtes ≤ −0,5 dBFS, mêmes durées) par `voix-ia\monter_volume.py` → `voix-ia\validees_fort\`, injectées par le nouveau `mission\injecter_voix.py` (mêmes noms d'entrées, archive relue). Cause de la coupure de l'accueil toujours inconnue (toujours au même mot) : si elle se coupe encore avec le nouveau fichier, ce n'est pas le fichier.
- Tests : `run_tests.py` 9/9 (10 scénarios, dont `capture_credits` : vérifié en échec sur l'ancien script). Faux DCS : `setCoalition` / `autoCapture` des aérodromes, `coalition.addGroup` ; mission de test : Mi-8 et slot `Aerobatics Team`. Sauvegarde du script : `mission\bakup\script Caucase_2026-11-23_avant-capture-credits.lua`.
- **Injecté le 23/11 à 22 h 59** (script, sauvegarde `Blue sky multi\bakup\…_2026-11-23_22-59-53` .bak) puis **23 h 00** (voix, sauvegarde `…_2026-11-23_23-00-24` .bak) : 88 entrées, md5 `c438905a19c9b247bd2e33e17bb275cb`. Kneeboard intact (pas de page sur CAPTURE : à faire si voulu).
- **Pas encore déposé pour Weefe** : DCS a été rouvert juste après l'injection (éditeur pour les zones de strike). L'éditeur réécrit le script et efface le kneeboard en sauvegardant → après ses modifs : réinjecter le script (`injecter_script.ps1`), relancer `injecter_voix.py voix-ia\validees_fort` si les voix ont bougé, `REMETTRE KNEEBOARD.cmd`, puis dépôt pour Weefe. Slots de transport (C-130J, Mi-8…) à poser dans l'éditeur : aujourd'hui un seul Mi-8 (`mi8 WP`, Kobuleti).

## 24/11/2026 : menu LOGISTIQUE, avion du record sur le site (injecté, poussé, bot déployé, Code.gs recollé ; PAS testé en jeu)
Retours de Thibaud du 24/11 : le vol de 3 h 20 date des toutes premières versions du bot (perdu par un ancien reset, rien à chercher) ; les slots de transport sont des slots dynamiques posés par les joueurs (rien à faire dans l'éditeur).
- **F10 > LOGISTIQUE** (racine, seulement dans un groupe où vole un transport, slots dynamiques compris) remplace Embarquer / Débarquer de CAPTURE (qui garde crédits et achats). Hélicos (Mi-8, UH-1, CH-47, Mi-24, UH-60L) : « Charger des troupes », « Décharger » (choix : CH-47 = troupes seulement). C-130J / Hercules : en plus « Charger 2 Humvee Avenger (AA) » et « Charger une caisse ». Chargement posé sur une base bleue (aérodrome, FARP, PA), une seule cargaison à la fois.
- Déchargement : sur une base blanche, troupes, Humvee ou caisse la **capturent** (+20 pts à l'équipage) ; ailleurs, seuls les Humvee se déchargent (2 `M1097 Avenger`, défense antiaérienne ; choix « 2 Humvee » + « défense AA » : l'Avenger est un Humvee à Stinger). Caisse = statique `container_cargo` / forme `bw_container_cargo` (pas vérifié en jeu ; si elle n'apparaît pas, la capture se fait quand même et dcs.log dit pourquoi).
- **Passe casseur** : charger / décharger en boucle sans décoller empilait 2 Avenger par clic (40 en 40 s, rejoué). Choix de Thibaud : **vol obligatoire** (il faut un atterrissage entre chargement et déchargement), pas de plafond. Test dans `tools/scenarios/logistique_c130.lua`.
- **Avion du record sur le site** : `SetRecord` garde `<record>Ac` (nom DCS lisible de l'avion, ex. « F/A-18C Lot 20 ») ; `SaveScores` l'écrit dans Scores.lua ; `scores.py` (`merge`, `group`) le fait suivre son record comme la date (test dans `test_fusion_scores.py`) ; `Code.gs` : 10 colonnes « Avion … » en fin de feuille Pilotes (feuille élargie si besoin) ; site (`data.js` `REC_AC` / `ac`, `classements.js`) : « · F/A-18C Lot 20 » en petit après la date, sur la carte du record et dans la fiche pilote (vérifié dans le navigateur avec de fausses données, nom piégé en HTML affiché comme texte). Records d'avant le 24/11 : pas d'avion, il apparaîtra au prochain record battu. Toutes les pages passent à `data.js?v=16`.
- Tests : 9/9 (11 scénarios ; nouveau `logistique_c130`, `capture_credits` adapté à LOGISTIQUE). Faux DCS : `coalition.addStaticObject`, slot `C-130 Kobuleti`.
- **Injecté le 24/11 à 3 h 21** puis **3 h 24** (même script, fins de ligne Unix remises ; sauvegardes `Blue sky multi\bakup\…_2026-11-24_03-21-05` et `…_03-24-12` .bak, script seul ; voix fortes du 23/11 vérifiées toujours là) : 88 entrées, md5 `2d0b18347e7f15bbdbc086c972d5bbb7`, 17 194 278 octets.
- Fins de ligne : les écritures Python du 23/11 avaient passé 10 fichiers en CRLF (diff complet dans le commit 7c0b514) ; remis en LF le 24/11 (`classements.js` était déjà en CRLF, laissé tel quel).
- **R2D2** : `scores.py` (md5 `3aea6144…`, renvoyé à 3 h 25 après remise des fins de ligne, même code) dans `DCSServerBot/plugins/bluesky/` et les deux copies de `partage/maj` ; ancien dans `~/backups/scores.py.avant-avion-record-20261124`. Bot relancé à 3 h 22 (aucune partie depuis le 22/11), « BlueSky loaded ».
- `Code.gs` : **recollé par Thibaud le 24/11 à 3 h 34** (« C'est bon, j'ai recollé le code.js », après la modif de 1 h 46 ; retrouvé le 27/11 dans la session, la ligne « à faire » était restée).
- **Déposé pour Weefe le 24/11** (demande de Thibaud) : .miz DAY dans `~/bluesky-bot/partage/fichiers/`, md5 `2d0b18347e7f15bbdbc086c972d5bbb7` des deux côtés, 17 194 278 octets, HTTP 200 sur le port 8099 ; ancienne (20/11, md5 `187a2b5e…`) dans `~/backups/mission-weefe-avant-2026-11-24-capture-logistique.miz`. Contient tout le 23/11 (capture, crédits, achats, voix plus fortes, accueil refait) et le 24/11 (LOGISTIQUE, avion du record). Bot : `scores.py` déjà dans les deux copies de `partage/maj`. Weefe : **FICHIERS / MAJ** dans BLUE-SKY-CONTROL, STOP / GO, puis lancer la nouvelle .miz.

## 24/11/2026 : versions météo refaites depuis la DAY
- Demande de Thibaud : les 6 versions de `Blue sky multi\Météo dif\` (MID-DAY, BAD-DAY, Winter-DAY, Night, Mid-Night, BAD-Night, du 16-17/11) dataient d'avant la capture, la logistique et les voix fortes. Comparées à la DAY : seules vraies différences = météo (`weather`), date et heure de départ ; le reste était du bruit de l'éditeur (2e navire de l'Essex décalé de 30 m, textes rangés autrement, réglages audio du PC dans `options`).
- Nouvel outil `mission/fabriquer_meteo.py` : chaque version = DAY actuelle + `weather`, `date`, `start_time` de l'ancienne ; vérifié dans luae (seules ces 3 clés diffèrent de la DAY, égales à l'ancienne version) et toutes les autres entrées identiques à la DAY (script, 45 voix, 25 pages kneeboard). Testé sur une copie puis lancé le 24/11 ; anciennes versions dans `Météo dif\bakup\` (horodatées). **À relancer après chaque injection dans la DAY** (consigne ajoutée dans `serveur BS\CLAUDE.md`).
- Températures corrigées le 24/11 (choix de Thibaud ; les anciens fichiers avaient 20 / −1 / 10,4 / 30 °C) : DAY 15 °C (inchangée), MID-DAY 9 °C, BAD-DAY −3 °C, Winter-DAY −1 °C, Night 8 °C, Mid-Night 7 °C, BAD-Night 3 °C. Changées directement dans les 4 .miz (seule `weather.season.temperature` diffère, vérifié dans luae), sauvegardes `*_avant-temperature.miz.bak` dans `Météo dif\bakup\`. `fabriquer_meteo.py` reprend la météo des fichiers actuels : ces températures restent aux prochaines fabrications.
- **Déposé pour Weefe le 24/11** (demande de Thibaud) : les 6 versions météo dans `~/bluesky-bot/partage/fichiers/` (aucune ancienne version là-bas), md5 identiques des deux côtés (BAD-DAY `5cb0309f…`, BAD-Night `27f9663f…`, MID-DAY `01123f87…`, Mid-Night `931015ff…`, Night `539afd58…`, Winter-DAY `27c9015a…`), HTTP 200 sur le port 8099 (`/fichiers/`). Weefe : **FICHIERS** dans BLUE-SKY-CONTROL. À redéposer à chaque nouvelle fabrication.

## 25/11/2026 : salon d'autorôles #roles dans le bot (boutons, puis réactions ; déployé sur R2D2, réactions pas encore testées par Thibaud)
- Demande de Thibaud : pas de salon d'autorôles sur le Discord BS. Salon `1575049759247442024` (catégorie staff tant qu'il n'est pas ouvert).
- `bot BS/plugins/bluesky/autoroles.py` (nouveau) + branchement dans `commands.py` (`autoroles` dans `DEFAULTS`, boutons persistants `bsrole:<id>` enregistrés au chargement, messages synchronisés une fois le bot prêt). Un message par groupe : Hélicoptères (Chinook, Apache gunner, Apache pilote, Mi-8), Avions (Mirage 2000, Mirage F1, MiG-29, F-18, F-16, F-15C, F-14 RIO, F-14 pilote, F-5, F-4, C-130, Warbirds), Simulateurs (DCS, MSFS, War Thunder), Passions (aéro, auto), Âge et Genre (exclusifs). Libellés = noms des rôles sur Discord.
- Passe casseur (rejouée dans `tools/test_autoroles.py`, faux Discord) : custom_id trafiqué vers un autre rôle refusé (seuls les rôles de la config), rôle de modération ou au-dessus du bot jamais donné même mis par erreur dans la config, spam / double clic (1,5 s par membre), refus de Discord expliqué, pas de mention dans les messages. Limite non corrigeable : âge et genre sont déclaratifs (un mineur peut cliquer « majeur »).
- Tests : 9/10 ; `test_fusion_scores.py` échoue **sans lien** (lit `Downloads\Scores (1).lua`, fichier disparu).
- Rôle **A-10** (`1575054016759472240`) ajouté en tête des Avions le 25/11 : 26 rôles en tout. Au démarrage, le journal donne le bilan (`BlueSky: autorôles #roles : … message(s), … bouton(s)`) ; salon introuvable ou rôle refusé = alerte au salon d'audit.
- **Déployé le 25/11** : `autoroles.py` + `commands.py` par `scp` dans `DCSServerBot/plugins/bluesky/` et les deux copies de `partage/maj` (md5 `a878a6ee…` / `447267ea…` partout, = local) ; ancien `commands.py` dans `~/backups/commands.py.avant-autoroles-20261125`. Bot relancé à 8 h 45 puis 8 h 49 (aucune mission en cours) : « BlueSky loaded », aucune erreur, bot en droits administrateur Discord, **« #roles : 6 message(s), 26 bouton(s) »**, aucun rôle refusé.
- Weefe : `autoroles.py` doit arriver avec `commands.py` (FICHIERS / MAJ prend les deux, déjà dans `partage/maj`).
- **Passé en rôles réaction le 25/11** (retour de Thibaud : boutons trop condensés, « plusieurs possibles » pénible, il veut un message d'accueil) : message d'accueil (embed bleu Blue Sky, écusson du site) puis une carte par groupe, chaque rôle en ligne « emoji   @rôle », pied « Un seul au choix » pour Âge et Genre. Ordre : Simulateurs (🎯 DCS, 🌍 MSFS, 💥 War Thunder), Hélicoptères (🐘 Chinook, 🚀 gunner, 🪶 pilote, 🐻 Mi-8), Avions (🐗 A-10, 🔺 Mirage 2000, 🥖 F1, ⭐ MiG-29, 🐝 F-18, 🐍 F-16, 🦅 F-15C, 📡 F-14 RIO, 🐱 F-14 pilote, 🐯 F-5, 👻 F-4, 📦 C-130, 🛩️ Warbirds), Passions (🛫 aéro, 🏎️ auto), Âge (🧒 / 🔞), Genre (👨 / 👩). Emoji pas proposé : enlevé par le bot. Âge / Genre : prendre l'un enlève l'autre rôle et sa réaction.
- Test `tools/test_autoroles.py` réécrit (réactions, exclusif, emoji sans sélecteur de variante, rôle dangereux, refus Discord, salon : édités / postés / en trop, réactions posées et enlevées).
- Limites connues : réaction mise pendant que le bot est éteint = pas de rôle (la retirer et la remettre) ; 🧒 et 🔞 cliqués presque en même temps peuvent laisser les deux rôles.
- **Déployé le 25/11 à 10 h 12** : md5 `8b5b10e4…` (autoroles.py) / `7e7ed093…` (commands.py) sur R2D2 et les deux copies de `partage/maj` ; version à boutons dans `~/backups/{autoroles,commands}.py.boutons-20261125`. Journal : **« #roles : accueil + 6 carte(s), 26 rôle(s) (6 édité(s), 1 posté(s)) »**, aucune erreur. Les 6 anciens messages, édités, portent la mention « (modifié) » de Discord.
- **Chiffres le 25/11** (Thibaud : les animaux pour les appareils, « ridicule ») : hélicos et avions numérotés 1️⃣…🔟 sur chaque carte. Discord n'a pas de chiffre au-delà de 🔟 : avions coupés en **✈️ Chasseurs** (1 F-14 pilote, 2 F-14 RIO, 3 F-15C, 4 F-16, 5 F-18, 6 Mirage 2000, 7 Mirage F1, 8 MiG-29, 9 F-5, 🔟 F-4) et **✈️ Attaque, transport et warbirds** (1 A-10, 2 C-130, 3 Warbirds) ; Hélicoptères 1 Chinook, 2 gunner, 3 pilote, 4 Mi-8. Majeur : 🔞 → 🧓. Simulateurs, passions, genre inchangés. Les chiffres se répètent d'une carte à l'autre : le bot retrouve le rôle par message (`cards` : id du message → groupe), emojis différents seulement sur une même carte.
- Déployé à 10 h 27 : md5 `8ca164f5…` (autoroles.py) / `3666f1d5…` (commands.py) sur R2D2 et les deux copies de `partage/maj` ; version aux animaux dans `~/backups/{autoroles,commands}.py.emojis-20261125`. Journal : **« #roles : accueil + 7 carte(s), 26 rôle(s) (7 édité(s), 1 posté(s)) »**. Les anciennes réactions (animaux, 🔞) ont été enlevées par le bot : qui avait réagi garde le rôle mais doit remettre le chiffre pour pouvoir le rendre.
- **Une seule carte Avions le 25/11** (Thibaud : pas la peine de séparer A-10, C-130, Warbirds) : 13 avions en lettres (choix de Thibaud, Discord n'a pas de chiffre après 🔟) : 🇦 F-14 pilote, 🇧 F-14 RIO, 🇨 F-15C, 🇩 F-16, 🇪 F-18, 🇫 Mirage 2000, 🇬 Mirage F1, 🇭 MiG-29, 🇮 F-5, 🇯 F-4, 🇰 A-10, 🇱 C-130, 🇲 Warbirds. Hélicos toujours 1️⃣ à 4️⃣. `L` (lettres) à côté de `N` (chiffres) dans `commands.py`.
- Déployé à 10 h 34 : `commands.py` md5 `fc294e6f…` sur R2D2 et les deux copies de `partage/maj` (`autoroles.py` inchangé, `8ca164f5…`) ; précédent dans `~/backups/commands.py.chiffres-20261125`. Journal : **« #roles : accueil + 6 carte(s), 26 rôle(s) (7 édité(s), 0 posté(s), 1 supprimé(s)) »**, aucune erreur. Réactions chiffres des anciennes cartes Chasseurs / Attaque enlevées : qui avait réagi doit remettre la lettre.
- **À faire** : sortir le salon de la catégorie staff quand Thibaud le décide (même ID, rien à changer) ; Weefe : FICHIERS / MAJ (les deux fichiers sont dans `partage/maj`).

## 26/11/2026 : B-52 joueur qui explose dès le spawn (mod local de Thibaud, rien dans la mission)
- Le B-52 joueur vient du mod `Saved Games\DCS\Mods\aircraft\B-52H` (spawn dynamique ; les 4 B-52 de la mission sont des IA). Changé le 10/11 pour avoir le cockpit F-15C : `entry.lua` empruntait aussi le **modèle de vol F15.dll** et son train de chasseur (~20 t) pour un B-52 de 225 t (83,5 t à vide + 141 t de carburant).
- Preuve (`missionstats` sur R2D2) : 10/11 avec le mod d'origine, 6 spawns et 2 décollages sans casse ; après le changement, 15/11 Kobuleti et 22/11 Mozdok : `BIRTH` → `RUNWAY_TOUCH` 0,1-0,2 s après → `CRASH` 0,1-0,3 s plus tard (le 22/11, l'épave a tué un AH-64D voisin). Le `dcs.log` client ne montre rien.
- Corrigé le 26/11 (DCS fermé) : `make_flyable(..., {'F-15C', nil, old = 6}, ...)` = modèle de vol simple du B-52 de DCS + avionique F-15C. Chargé sans erreur dans luae (faux DCS), **pas testé en jeu**. Variante F15.dll : `entry.lua.f15fm` ; original sans cockpit : `entry.lua.bak`.
- **À tester** (solo d'abord) : B-52 au parking avec le plein → pas d'explosion, cockpit affiché, roulage et décollage. Si caméra F11 ou pas de cockpit : plan B = garder F15.dll et renforcer le train dans `FM\F15\config.lua`.
- **02/12 : la version du 26/11 donne l'avion à l'IA** (test en multi sur Ybard, 16 h 12). `dcs.log` : `Invalid Unit Module: "B-52H" CWS initialization failed`. Sous DCS 2.9.32, l'avionique F-15C est dans `Mods\aircraft\F-15C\bin\F15CCWS.dll`, chargée le 15/11 avec F15.dll mais pas sans dll. Corrigé (DCS fermé) : `{nil, old = 54}` = avionique Su-25T intégrée à DCS, comme les 35 autres mods make-flyable de `Saved Games\DCS\Mods\aircraft` (B-1B, Tu-160…). Syntaxe vérifiée avec luae, **pas testé en jeu**. Version du 26/11 : `entry.lua.f15c-sansdll`. Fichier local du client : rien à envoyer à Weefe a priori.
## 26/11/2026 : temps vocal gonflé sur la page Discord (63,5 h le 23/11) + autorôles par réaction cassés — corrigés et déployés
- Base R2D2 (`bluesky_voice`) : 23/11 = 228 683 s (**63,5 h**), 22/11 = 33,6 h, 24/11 = 14,5 h. Pas de nom en base : impossible de savoir qui.
- Cause prouvée (journal R2D2 `dcssb-R2D2.log.8`) : coupure Internet/Discord le 23/11 de 01 h 45 à 01 h 54, reconnexion par **nouvelle session** (« Discord connection re-established » vient de `on_ready`, pas d'une reprise). Discord ne renvoie alors pas les départs de vocal manqués : qui a quitté le vocal pendant la coupure est resté dans `_voice` et a été compté à chaque relevé de 15 min jusqu'au redémarrage du bot (23/11 22 h 03), ~20 h chacun. Autre nouvelle session le 24/11 à 14 h 50 (bot relancé le 25/11 7 h 45 ; 25/11 = 7,1 h, peu ou pas de fantôme).
- Correctif (`plugins/bluesky/commands.py`, `flush_voice`) : au relevé périodique, chaque membre compté est revérifié dans le cache Discord ; s'il n'est plus en vocal (ou casque coupé), il est compté jusqu'à ce relevé puis oublié, et `scan_voice()` reprend ceux arrivés pendant une coupure. Limite : pendant la coupure le cache est figé, un départ y reste compté jusqu'à la reconnexion (+15 min au plus).
- Banc `banc-casseur\bot-discord\banc_8_fantomes.py` (vrai plugin, faux Discord) : avant = 2 départs pendant une coupure → **40 h** en 20 h ; après = **30 min** ; cas normal 2 h → 120 min inchangé ; arrivée pendant la coupure comptée. Ajouté à `lancer_tous_les_bancs.sh`.
- **Autorôles cassés depuis le déploiement du 25/11 (10 h 34)** : `commands.py` appelait `autoroles.react()` avec 6 arguments (ancienne API : `groups` + ensemble d'ids) au lieu de 5 (`cards` : id du message → groupe) → `TypeError` à chaque réaction, aucun rôle donné (49 erreurs dans le journal R2D2 du 25 au 26/11). Corrigé (2 appels). `tools/test_autoroles.py` vérifie maintenant aussi le nombre d'arguments des appels de `commands.py` (ce test ne lisait qu'`autoroles.py`, d'où le trou). Réactions mises pendant la panne : pas rejouées, à retirer et remettre.
- **Déployé le 26/11 à 19 h 37** (DCS fermé sur le MSI, aucune activité du serveur de Weefe) : `commands.py` md5 `2dc4c483…` par `scp` sur R2D2 et les deux copies de `partage/maj` ; ancien (`fc294e6f…`) dans `~/backups/commands.py.avant-vocal-20261126`. Bot relancé (`docker compose restart bot`) : « BlueSky loaded », « #roles : accueil + 6 carte(s), 26 rôle(s) », 0 erreur, premier relevé vocal passé.
- **23/11 corrigé en base le 26/11** (choix de Thibaud) : 228 683 s → **95 773 s (26,6 h)** = moyenne des autres lundis (2, 9, 16/11), estimation (nombre de fantômes inconnu). Table d'avant : `~/backups/bluesky_voice_avant-correction-23-11_2026-11-26.tsv`. Le site suit au prochain envoi du bot (15 min).
- **À faire** : tester une réaction dans #roles ; commit + push (rien de commité) ; Weefe : FICHIERS / MAJ (copie de l'agent, sans effet sur le vocal ni les rôles qui tournent sur R2D2).

## 26/11/2026 : mission donnée à un pote, F10 > Autres vide (corrigé, injecté le 26/11 à 22 h 53, PAS testé en jeu)
- Cause prouvée (scénario `tools/scenarios/bug_dcs_pote_sanitise.lua`, avant : `script Caucase.lua:17: attempt to index global 'lfs' (a nil value)`) : chez un pote, `MissionScripting.lua` est d'origine (io, lfs, os bloqués). Le script plantait dès la ligne 17 (`lfs.writedir()`), avant de créer le moindre menu. Chez Thibaud et Weefe, DCS est débloqué, d'où « ça marche chez moi ».
- Correctif : sans io ou lfs, `SAVE_FILE` = nil, `LoadScores` démarre un tableau vide (avertissement dcs.log + message « Scores non sauvegardes sur ce PC »), `SaveScores` ne fait rien. Scores en mémoire seulement chez le pote. MOOSE (seul autre script de la .miz) gère déjà l'absence d'io/lfs. Sauvegarde : `mission\bakup\script Caucase_2026-11-26_22-48-44_avant-sans-io-lfs.lua`.
- Banc : `scenario.lua` (vérifications `points`/`stats`) ne plante plus si `Scores` est nil. `test_fusion_scores.py` lisait `Téléchargements\Scores (1).lua` (supprimé) : pointe maintenant sur `mission\Scores_corrige_2026-11-11.lua` (hors dépôt). `run_tests.py` : 10/10.
- **Injecté le 26/11 à 22 h 53**, DCS fermé : DAY (88 entrées, kneeboard 25, script relu identique, md5 `bd46148a…` ; sauvegarde `Blue sky multi\bakup\…_2026-11-26_22-53-12.miz.bak`) puis les 6 météos refaites (`Météo dif\bakup\`), toutes relues : nouveau script, kneeboard 25, archives saines.
- **À faire** : redonner la .miz au pote, test en jeu chez lui (F10 > Autres complet, message « Scores non sauvegardes ») ; Weefe : **FICHIERS** dans BLUE-SKY-CONTROL. Script, scénario, banc et cette section commités et poussés le 26/11 (`998e0b6`).
- **Déposé pour Weefe le 26/11 vers 23 h** : DAY + 6 météos dans `~/bluesky-bot/partage/fichiers/`, md5 identiques des deux côtés (DAY `bd46148a…`, BAD-DAY `a8a219b8…`, BAD-Night `9c483203…`, MID-DAY `f8eb5f4d…`, Mid-Night `ff0fb565…`, Night `d3cc27d9…`, Winter-DAY `6b9a7242…`), HTTP 200 sur le port 8099 ; les 7 anciennes dans `~/backups/mission-weefe-avant-2026-11-26-sans-io-lfs/`.

## 27/11/2026 : véhicules des missions au lancement, Blue Sky au sol, mission Train (codé, testé hors jeu, PAS testé en jeu)
- **Choix de Thibaud** (revue des fils ouverts du 27/11, remplace « IA endormie par zones » et « réseau radar » du 09/11) : réseau radar **abandonné**. **Tri de la DCA (2e passage, 27/11)** : restent en permanence les groupes qui ont un missile sol-air (S-300, Buk, Kub, S-125, IRIS-T, NASAMS, Pantsir, Tor, Osa, Tunguska, Rapier, Strela, Igla, Stinger) ou un C-RAM, gardés entiers (blindés du groupe compris, choix de Thibaud) ; les ZU-23 seulement s'ils sont la majorité du groupe (un ZU-23 d'escorte suit son convoi) ; les autres canons (KS-19, ZSU-57, Shilka, Vulcan, PGZ09…) suivent les blindés ; **à Krasnodar-Center tout apparaît avec la mission** (sa DCA est la cible). Les **véhicules d'une mission n'apparaissent qu'à son lancement** (F10 MISSIONS), message à tous « <pilote> a lance <mission> : les forces russes se deploient. » ; ceux d'une base apparaissent aussi au **premier kill dans la base** (sinon base « vidée » sans eux) ; statiques laissées ; une fois là, ils restent jusqu'à la fin ; les ~175 unités hors mission (Maykop, Krasnodar/Pashkovsky, Montagnes, G1-G8, champ-1) : **pas touchées** (Thibaud veut d'abord les renommer).
- **Script, section « VEHICULES DES MISSIONS »** (après `NOT_BASE`, dans un `do … end` : le corps principal est au plafond de Lua 5.1, 200 locales) : au chargement, chaque groupe au sol rouge actif, dans une zone de mission (8 km des bases Gudauta / Sochi / Anapa, cercle de Factory Strike) ou dans `NORTH_CONVOYS`, sauf renforts (`NOT_BASE`), qui ne passe pas `KeepsGroup` (attributs DCS « SAM related » / « MANPADS », en secours la liste `SAM_WORDS` de morceaux de nom pour les unités de mod CHAP_ ; ZU-23 en majorité ; `DEPLOY_ALL` = Krasnodar), est retiré (`Group.destroy`) ; ses données d'éditeur (`env.mission`) sont gardées dans `HiddenGroups`. `DeployHidden(zone, texte, groupe)` les recrée (`coalition.addGroup`, même nom, même position, même route, ids retirés). Ligne dans dcs.log au chargement : « vehicules des missions, N unites retirees : … ; gardes (DCA) : … ».
- Branché sur : `BASE_DEFS` (cibles = base après recréation, véhicules recréés ajoutés à la main si DCS ne les liste pas encore), `FactoryTargets`, `NORTH_DEF` (tire au sort parmi les convois vivants **ou retirés**, n'en recrée qu'un) et `NorthAlive`, `OnGroundTargetKilled` (premier kill d'une base). `StrikeLaunch` passe le groupe à `def.targets(group)`. Garde-fous : `HiddenUnits` (la disparition d'un véhicule retiré n'est jamais un kill, au cas où DCS enverrait Dead / UnitLost), `StrikeDead` remis à zéro pour les unités recréées.
- **Campagne prolongée** (choix de Thibaud) : Gudauta (30) → Sochi (40) → Anapa (60) → **Pashkovsky (50)** → **Krasnodar (70)**, capture comme les autres. Centres pris des balises du terrain (`Mods\terrains\Caucasus\Beacons.lua`) : Pashkovsky (7 700 ; 387 900), Krasnodar-Center (11 650 ; 368 650), 19,6 km d'écart. Pas de renforts, pas de voix. **Anapa n'a plus de voix** : c36 (« dernière base russe du front ») et c37 (« victoire ») ne sont plus vrais (fichiers laissés dans la .miz) ; victoire maintenant à Krasnodar (texte seul).
- **Lecture de la .miz du 27/11 à 1 h 51** (éditeur de Thibaud) : `GCI-2` renommé **`Strike 1`** (`creditGroups` de Factory Strike corrigé), statiques du site renommées « Strike 1-x » (trouvées par type et position, rien à changer), **`KA 50 aanapa`** (2 Ka-50 en activation retardée) branché en renfort d'Anapa, unités ajoutées à Pashkovsky (PASH-*) et Anapa. Aperçu du tri sur cette .miz (noms seuls, le jeu tranche avec les attributs) : **189 unités retirées au chargement, 126 gardées** (Gudauta 30 / 4, Sochi 30 / 18, Anapa 31 / 72, Pashkovsky 24 / 10, Krasnodar 36 / 0, Factory 0 / 22, convois du nord 38 / 0).
- **Train** : groupe `TRAIN` (loco type « Train » + 16 wagons, route vers Tbilissi), **posé bleu et sans activation retardée** dans la .miz du 27/11 1 h 51. Garde-fou : un train qui n'est pas rouge n'est jamais une cible (avertissement dcs.log), scénario `casseur_train_bleu`. **Passé en rouge le 27/11 à 12 h 56** à la demande de Thibaud par `mission\train_rouge.py` (DCS fermé) : bloc du groupe déplacé de USA (groupe 15) à CJTF Red (groupe 46) avec `["lateActivation"] = true` ; vérifié : table d'avant transformée = table d'après clé par clé, et lignes différentes = seulement `[15]` → `[46]` et la ligne ajoutée ; 88 entrées, kneeboard 25 ; sauvegarde `Blue sky multi\bakup\…_2026-11-27_12-56-42_avant-train-rouge.miz.bak`. Route inchangée (vers Tbilissi, passe près des Leclerc bleus de Soukhoumi).
- **Blue Sky au sol** (trou de la passe casseur du 20/11, seul trou F10 que Thibaud a choisi de corriger) : `BSSince` = heure d'activation ; le temps Blue Sky compte depuis l'activation (avant : Activer / Désactiver en boucle au sol avec un vol resté ouvert ajoutait tout le vol à chaque fois). `BSMode` reste `true` (lu par la carte live du bot). Vol encore ouvert **arrêté au sol depuis 60 s** (`STOPPED_CLOSE_S`, < 10 km/h) = atterrissage raté par DCS : `AutoLand` le ferme comme DEBUG, **sans compter la minute d'attente**. Limite : jamais sur un porte-avions en route (vitesse absolue), DEBUG y reste.
- **Mission Train** (décidée le 13/11) : `MISSIONS > AIR-SOL > Train` (nouvel onglet), bonus 20 au prorata comme les convois. Le groupe `TRAIN_GROUP`, posé par Thibaud en activation retardée, est activé au lancement (message à tous « … : un train russe se met en route. »), briefing avec la position, réussie quand locomotive (3 pts) et wagons (2 pts) sont détruits, puis « objectif deja detruit ».
- **Tests hors jeu** : nouveaux scénarios `vehicules_au_lancement` (échoue sur l'ancien script : 7 échecs), `casseur_blue_sky_au_sol` (ancien : 1 189 s de Blue Sky pour 4 s réelles, vol jamais fermé), `mission_train`, `casseur_vehicules` (relances après abandon, convoi nord relancé, cible recréée vivante, pas de doublon). Faux DCS : `env.mission` construit depuis la mission de test, `hasAttribute` pour la DCA. `test_missions_code.py` : `GroupPlayerName` + onglet AIR-SOL dans l'ordre des menus ; `test_kill_distance.py` : `BSSince`. `run_tests.py` : 10/10. Sauvegarde : `mission\bakup\script Caucase_2026-11-27_avant-vehicules-au-lancement.lua`.
- Scénarios ajoutés ensuite : `tri_dca` (chaque règle du tri + Base Krasnodar + victoire à Krasnodar) et `casseur_train_bleu`. Faux DCS : attributs « SAM related », « MANPADS », « AAA » par type, aérodromes Krasnodar-Center et Pashkovsky, `KA 50 aanapa`, `Strike 1` (radar + Stinger). `test_missions_code.py` : 5 bases, voix des bases. `run_tests.py` : 10/10.
- **Pas vérifiable hors jeu** : que `coalition.addGroup` recrée bien un groupe de l'éditeur (route comprise) ; que `coalition.getGroups` le voie tout de suite (garde-fou en place) ; que `Group.destroy` n'envoie pas d'événement (garde-fous en place) ; les vrais attributs DCS des types de la mission, mods CHAP_ compris (liste des groupes retirés et gardés dans dcs.log) ; comment DCS découpe le train (locomotive + wagons en unités ?) et le type de la locomotive (3 pts seulement si son type contient « locomotive »).
- **Injecté le 27/11 à 12 h 57**, DCS fermé (`injecter_script.ps1`, tests 10/10 avant) : sauvegarde `Blue sky multi\bakup\…_2026-11-27_12-57-59.miz.bak`, 88 entrées, script relu identique (md5 `9bd49a7d…`), table mission = celle du train rouge (`e1320f67…`), kneeboard 25 pages. Les 6 météos refaites (`fabriquer_meteo.py`, sauvegardes dans `Météo dif\bakup\`).
- **Déposé pour Weefe le 27/11 vers 13 h** : DAY + 6 météos dans `~/bluesky-bot/partage/fichiers/`, md5 identiques des deux côtés (DAY `ec646728…`, BAD-DAY `5d1051cd…`, BAD-Night `1787574d…`, MID-DAY `bcea597a…`, Mid-Night `c76f950c…`, Night `9d6c124b…`, Winter-DAY `acb46c2d…`), HTTP 200 sur le port 8099 ; les 7 anciennes dans `~/backups/mission-weefe-avant-2026-11-27-vehicules/`. Bot inchangé. Weefe : **FICHIERS** dans BLUE-SKY-CONTROL, STOP / GO, nouvelle .miz.
- **À tester en jeu** (puis envoyer le dcs.log) : ligne « vehicules des missions, N unites retirees » au chargement ; Base Gudauta lancée → message à tous + camions et blindés qui apparaissent ; premier kill à Sochi sans mission → « Sochi attaquee » ; Convoi nord → un seul convoi ; MISSIONS > AIR-SOL > Train → train qui part, loco + wagons ; Blue Sky : vol resté ouvert au sol fermé tout seul après 1 min ; spawn du B-52 joueur au parking (correctif du 26/11). **À faire** : nouvelles voix pour Anapa, Pashkovsky et Krasnodar (proposées à Thibaud) ; kneeboard pas mis à jour pour les 2 nouvelles bases.
- **Passe casseur finale du 27/11 vers 13 h** (relecture de tout le code de la nuit + attaques rejouées) : aucune erreur de code ; **1 trou de gravité moyenne laissé ouvert par choix de Thibaud** (à observer en jeu) et 1 petit défaut sans triche possible ; détail dans `banc-casseur\failles-ouvertes.md` (hors dépôt). En jeu : regarder si l'IA bleue détruit le train sur sa route.

## 27/11/2026 soir : pote en solo, seulement SPAWN et TANKERS dans F10 (corrigé, injecté à 21 h 22, PAS testé en jeu)
- Retour du pote (mission DAY d'après le correctif `lfs` du 26/11) : F10 > Autres = SPAWN + TANKERS seulement, pas d'accueil, rien au décollage ni à l'atterrissage, kills et points comptés.
- Cause (reproduite hors jeu, scénario `tools/scenarios/bug_pote_solo.lua`, échoue sur l'ancien script : pas de STATISTIQUES / MISSIONS / CODE ni d'accueil) : il lance la mission **en solo**. Son avion existe avant le script, son apparition (Birth) passe avant que le script écoute ; or menus de groupe, accueil et suivi du joueur partent de là. SPAWN / TANKERS sont des menus de coalition créés au chargement, d'où « seulement ça ». En multi personne n'est dans un slot au chargement : jamais vu chez Thibaud ni Weefe.
- Correctif (fin du script) : 1 s après le chargement, l'apparition est rejouée (`ScoreMenuHandler:OnEventBirth`) pour chaque joueur déjà assis qu'elle n'a pas vu (`UnitPlayer`). Banc : `scenario.lua` accepte `at_start` (joueur dans l'avion avant le script). `run_tests.py` : 10/10. Sauvegarde : `mission\bakup\script Caucase_2026-11-27_21-21-17_avant-solo.lua`.
- Pas de « version giveaway » à part : la même .miz marche maintenant en solo, en multi et sur un DCS non débloqué (scores en mémoire seulement chez le pote).
- Non élucidé : dans le banc, décollage et atterrissage marchaient déjà sans le correctif. Si le pote n'a toujours rien au décollage, il faut son `Saved Games\DCS\Logs\dcs.log`.
- **Injecté le 27/11 à 21 h 22**, DCS fermé : DAY (sauvegarde `Blue sky multi\bakup\…_2026-11-27_21-21-55.miz.bak`, 88 entrées, script relu identique, kneeboard 25, md5 `d9f492bb…`) puis les 6 météos refaites, toutes relues (nouveau script, 88 entrées, kneeboard 25).
- **À faire** : redonner la DAY au pote, test en solo chez lui ; commit + push ; Weefe : pas nécessaire (rien ne change en multi), à redéposer avec le prochain lot.

## 27/11/2026 soir : temps vocal du site = temps où au moins une voc est occupée (déployé à 22 h 15)
- Demande de Thibaud : les 18 h 39 du 27/11 étaient justes mais additionnaient le temps de chaque membre (10 personnes pendant 2 h = 20 h). Nouveau comptage : une voc de 5 h = 5 h, quel que soit le nombre de personnes ; 3 vocs en même temps pendant 2 h = **2 h** (choix de Thibaud). Toujours hors AFK, casque coupé et bots ; 24 h au plus par jour.
- Code (`plugins/bluesky/commands.py`) : `voice_active()` + un seul chrono « au moins une voc occupée » (`_voice`) au lieu d'un par membre, dans `scan_voice`, `on_voice_state_update`, `flush_voice` ; le garde-fou des fantômes du 26/11 est gardé (chaque relevé revérifie le cache Discord). Textes : `web/js/pages/discord.js` (« temps où au moins un salon est occupé »), `web/confidentialite.html` (§ 4, date du 27/11), README du bot, template, `tables.sql`.
- Banc `banc-casseur\bot-discord\banc_8_fantomes.py` réécrit, 11 cas (10 personnes dans 1 voc, 3 vocs en parallèle, chevauchement, changement de salon, coupure Discord, casque coupé / AFK / bot, minuit, 24 h max) : **11/11 OK**. `test_autoroles.py`, `test_fusion_scores.py`, `a08` : OK.
- **Historique effacé** (choix de Thibaud) : `bluesky_voice` exportée dans `~/backups/bluesky_voice_avant-effacement_2026-11-27.tsv` (32 jours) puis vidée ; le graphique repart du 27/11 (journée du 27 comptée seulement depuis 22 h 15).
- **Déployé le 27/11 à 22 h 15** (aucune mission en cours, DCS fermé sur le MSI) : `commands.py` md5 `c853dc07…` par `scp` sur R2D2 et les deux copies de `partage/maj` ; ancien (`2dc4c483…`) dans `~/backups/commands.py.avant-vocal-salons-20261127`. Bot arrêté, table vidée, relancé : « BlueSky loaded », 0 erreur.
- Git : `discord.js`, `confidentialite.html`, `tables.sql`, template et cette section commités. **`commands.py` et `bot BS/README.md` pas commités** : ils contiennent aussi les autorôles du 25-26/11 (`autoroles.py` et `tools/test_autoroles.py` jamais ajoutés au dépôt) ; à commiter ensemble.
- Weefe : rien à faire (le vocal tourne sur R2D2).

## 28/11/2026 nuit : série v2, atterrissage validé à 10 s sous 50 nœuds (injecté, poussé, envoyé à Weefe, PAS testé en jeu)
- Origine : un pote de Thibaud a vu « Coupe le moteur pour valider » à l'atterrissage. Ce n'était ni un message oublié ni un bug : la v2 décidée au grill du 27/11 n'avait jamais été codée (vérifié : script de la .miz du 27/11 21 h 22 identique à la source, règle du 20/11).
- **Règles** (grill du 27/11 ; les 4 choix par défaut validés par Thibaud le 28/11) :
  - atterrissage validé = au sol, **sous 50 nœuds** (par rapport au navire sur un pont, à moins de 300 m de son centre) **pendant 10 s d'affilée**, sans crash ni mort. Seule règle pour les points, les records, les atterrissages / appontages et la série. L'event Land ne valide plus rien (il garde seulement la base donnée par DCS) : rebond et touch-and-go = le vol continue. La fermeture après 1 min à l'arrêt du 27/11 est remplacée.
  - série +1 **dès l'atterrissage validé** (vol de 5 min ou 1 kill) ; plus de coupure moteur (`StreakHandler` / EngineShutdown retirés). Message : « Serie validee : N vol(s) d'affilee, prochain vol xM (reste 2 min au sol) ».
  - redécoller **moins de 2 min** après l'atterrissage validé (compté par pseudo, même en changeant d'avion) : « Redecolle apres X s : ce vol ne compte pas pour la serie (2 min au sol entre deux vols). » au décollage, puis vol neutre (« Serie : redecolle trop tot, vol neutre »).
  - bonus de série aussi sur les points de temps de vol de la **1re heure** de chaque vol (x3 : 1 h = 36 pts, 3 h = 60).
  - slot quitté au sol sous 50 nœuds, même pendant les 10 s = atterrissage validé ; en l'air = série perdue ; pose hors aéroport = neutre ; menu DEBUG gardé.
  - LOGISTIQUE : décharger avant la validation → « atterrissage pas encore valide (10 s au sol sous 50 noeuds), reessaie. »
  - passe casseur (choix de Thibaud) : le temps passé au sol, à toute vitesse, ne compte plus comme du vol.
- Code : `StreakLandedAt`, `STREAK_TIME_S`, `STREAK_GROUND_S` ; section « ATTERRISSAGE VALIDE » après `LandFlight` (`LAND_MAX_KT`, `LAND_HOLD_S`, `SHIP_DECK_M`, `DeckSpeed`, `AutoLand` déplacé du DEBUG, `CheckLandings` toutes les secondes) ; `LandFlight` sans l'attente d'1 s sur PA ; `StartFlight` renvoie la ligne d'alerte. dcs.log : « atterrissage valide pour X a <base> (N s au sol sous 50 kt) ».
- Tests : `serie_multiplicateur` réécrit (8 vols : 10 s, x1,5 sur kill + temps, vol court, redécollage trop tôt, touch-and-go, rebond, 1re heure, slot quitté au sol, mort), nouveaux `casseur_serie_v2` (PA en route : vitesse relative, train cassé, slot quitté en vol) et `casseur_taxi_rapide` : tous échouent sur l'ancien script. 8 scénarios recalés (vérifications après les 10 s ; décollages ajoutés dans `logistique_c130`), `casseur_blue_sky_au_sol` refait. `test_atterrissage.py`, `test_equipage_en_vol.py` adaptés. `run_tests.py` : 10/10. Sauvegarde : `mission\bakup\script Caucase_2026-11-28_avant-serie-v2.lua`.
- Passe casseur : 4 attaques rejouées ; 1 trou créé par la v2 corrigé, 2 trous faibles laissés ouverts par choix de Thibaud ; détail dans `banc-casseur\failles-ouvertes.md` (hors dépôt).
- **Injecté le 28/11 à 2 h 31**, DCS fermé : sauvegarde `Blue sky multi\bakup\…_2026-11-28_02-31-54.miz.bak`, 88 entrées, script relu identique (md5 `01d59bd1…`), kneeboard 25 pages (pas touché : aucune page ne parle de la série). DAY md5 `c6cee4dd…`. Les 6 météos refaites et relues (nouveau script, 88 entrées, kneeboard 25).
- Commit + push le 28/11, avec le correctif solo du 27/11 soir qui n'avait jamais été commité (`tools/mocks/scenario.lua`, `tools/scenarios/bug_pote_solo.lua`).
- **Déposé pour Weefe le 28/11 vers 2 h 45** : DAY + 6 météos dans `~/bluesky-bot/partage/fichiers/`, md5 identiques des deux côtés (DAY `c6cee4dd…`, BAD-DAY `eea8d8b2…`, BAD-Night `541ee19a…`, MID-DAY `224af89f…`, Mid-Night `edf70407…`, Night `14bb3a4c…`, Winter-DAY `bf5d99bc…`), DAY téléchargeable sur le port 8099 (HTTP 200, 17 278 595 octets) ; les 7 anciennes (27/11 13 h) dans `~/backups/mission-weefe-avant-2026-11-28-serie-v2/`. Bot inchangé. Weefe : **FICHIERS** dans BLUE-SKY-CONTROL, STOP / GO, puis lancer la nouvelle DAY (pas une copie « (9) »). Contient aussi le correctif solo du 27/11 soir.
- **Pas vérifiable hors jeu** : que `inAir()` et `getVelocity()` se comportent comme prévu pendant le roulage, sur un pont de PA en route (vitesse du navire lue sur son Airbase) et en hélico ; ce que DCS envoie quand un client plante pendant les 10 s.
- **À tester en jeu** (puis envoyer le dcs.log) : atterrissage normal → message ~10 s après l'arrêt avec « Serie validee… (reste 2 min au sol) », aucun « Coupe le moteur » ; touch-and-go → pas de message, le vol continue ; redécoller avant 2 min → alerte au décollage ; appontage sur PA en route → « AIRBOSS » ~10 s après le brin ; hélico : décharger des troupes juste après le poser (refus puis OK après 10 s).

## 28/11/2026 : référencement et annuaires Discord (rien de modifié sur le site)
- Tri des outils SEO : utiles = Search Console (onglet Performances, rapports Pages/Sitemaps pas regardés depuis le 22/10), PageSpeed Insights, éventuellement le test des résultats enrichis (dates des missions dans Google, faisabilité pas vérifiée : événements chargés par le relais). Google Business Profile, Yoast, Keyword Planner : non.
- Petites corrections possibles (pas faites, il faut les noms des comptes) : lien Instagram du pied de page (`js/layout.js`) = accueil d'Instagram ; `sameAs` du JSON-LD de l'accueil = seulement le Discord.
- Discord « Découverte » : 1 000 membres minimum. **Disboard** : fiche prête dans `serveur BS\Fiche Disboard.md` (textes, tags, étapes), à remplir par Thibaud ; inscription pas faite.

## 30/11/2026 : images Docker du bot mises à jour sur R2D2 (base + partage, déployé à 20 h 10)
- Repéré dans l'onglet Serveurs de GT Workspace. Décision de Thibaud : les mises à jour de `bluesky-bot` se font dans ce projet (AdGuard et Uptime Kuma dans le projet R2D2).
- **PostgreSQL** `postgres:18` : 18.6 (image du 21/10, `79061104669b`) → **18.7** (image du 24/11, `71351f08f4be`). Mise à jour mineure, mêmes données : 46 tables, mêmes nombres de lignes avant / après.
- **Partage** : `nginx:1.27-alpine` (1.27.5, plus republiée depuis avril 2025, `6769dc3a703c`) → **`nginx:stable-alpine`** (1.30.8, `0f08911480c0`) : suit la branche stable, ne redevient pas périmée (passera seule en 1.32 vers avril 2027 au prochain `pull`). `partage.conf` inchangé : Tailscale 200, réseau local 403, JSON OK, écoute IPv4 seulement (le fichier monté en lecture seule empêche l'image d'ajouter l'IPv6).
- `r2d2\compose.yaml` local était en retard sur R2D2 (ports IPv4 du 28/11, console web du 10/11) : recopié depuis R2D2, puis étiquette changée des deux côtés (md5 identiques `c942e615…`).
- Coupure : bot arrêté à 20 h 09 min 51 s, Discord reconnecté à 20 h 11 min 03 s (~1 min 15) ; base ~20 s ; partage ~2 s. BlueSky chargé, autorôles OK, 0 erreur. Sondes Uptime Kuma « Bot Blue Sky » et « PostgreSQL » vertes, aucune panne relevée. Aucun agent DCS branché à ce moment.
- Sauvegarde d'avant : `~/backups/dcsserverbot-avant-maj-images-2026-11-30_2009.dump` (884 Ko, relue : 46 tables) + `globals-…sql`, copiée dans `/mnt/sauvegarde/bluesky-bot/` (md5 identiques) ; ancien compose : `~/backups/compose.yaml.avant-maj-images-2026-11-30_2009`.
- Anciennes images gardées sous `postgres:18-avant-2026-11-30` et `nginx:1.27-alpine-avant-2026-11-30` (pas de `prune`). **Retour arrière** (dans `~/bluesky-bot`) : mettre ces deux étiquettes dans `compose.yaml` (pas l'ancien compose : `postgres:18` désigne maintenant la 18.7), puis `docker compose stop bot && docker compose up -d`.
- La prochaine fois : `docker compose pull db partage` puis la même commande ; seule l'image du bot (`build: .`) ne bouge pas (`--noupdate`, voir `PLAN-MAJ-3.0.5.md`).

## 01/12/2026 : mission à part « Oil on the Fire » (script, voix, briefing, kneeboards injectés, PAS testé en jeu)
- .miz faite par Thibaud : `Saved Games\DCS\Missions\caucase\bombardement caucasus\Mission rapide\opération oil on the fire\opération oil on the fire.miz` (Caucase, 14/04/1992, départ 18 h 05, 4 Hornet clients sur le Truman, E-2 Darkstar, S-3B Navy One, champ pétrolier à 125 nm à l'est, 2 DTC). Il a posé toutes les unités ; le reste est dans `serveur BS\missions\oil-on-the-fire\`.
- Décisions du 01/12 : histoire « pétrole de guerre » (champ offshore fictif de **Chatski**, au large de Sotchi) ; réussite = **7 cibles** : plateformes `derick alpha`, `derick bravo`, `derrick charlie`, `derrick delta` + `suisse` (Seawise Giant = « supertanker »), `petro` (HandyWind = « cargo »), `ravnav` (« ravitailleur ») ; **drone de reco** (WingLoong-I créé par le script 2 min après le 1er Hornet en l'air ; s'il arrive à 60 nm du Truman, il transmet et les 4 SA-8 passent en alerte rouge) ; le script aide : plateforme touchée = explosions + feu 30 min + comptée, navire compté à 75 % de vie ou moins (`SEUIL_NAVIRE`, à régler après le 1er vol) ; menu F10 « Secours » (drone : partir / abattu, une commande par cible) ; bonus annoncés : SA-8, Mi-28 ; test solo d'abord ; pas de PDF (briefing dans la .miz, kneeboards, annonce Discord).
- Fichiers : `oil_on_the_fire.lua`, `test_hors_jeu.lua` (luae, 3 scénarios, 61 contrôles OK), `generer_voix.py` (15 voix `oof01`-`oof15` : Darkstar = `fr_commandement_radio`, interception ennemie = `fr_russe` ; graine 1 pour `oof03` et `oof12`, la 42 déraillait), `voix_a_ecouter.md`, `kneeboard.html` + `generer_kneeboard.ps1` (pages OOF01-OOF03 : comms, carte et route, déroulé ; page « Cibles » retirée le 01/12 à 21 h 22 à la demande de Thibaud, réinjecté), `injecter.ps1` (UTF-8 avec BOM ; refuse si DCS tourne ou si le banc échoue, sauvegarde dans `bakup\`, remplace les 4 anciens déclencheurs « det » de Thibaud (textes inversés, déclenchés au 1er dégât), briefing avec l'histoire, relit l'archive), `annonce_discord.md` (date à remplir).
- **Injecté le 01/12 à 21 h 09**, DCS fermé : sauvegarde `…\opération oil on the fire\bakup\opération oil on the fire_2026-12-01_21-09-12.miz.bak`, 28 entrées relues (script, 15 voix, 4 pages, 2 DTC intactes ; 27 entrées après le retrait de la page Cibles).
- Points signalés à Thibaud, pas touchés : les 4 Hornet, l'E-2 et le S-3B sont sur la place de parking 1 du Truman ; vitesse du S-3B ravitailleur réglée à 205 m/s (~400 kt) dans la tâche ; drone chinois en 1992 (anachronisme assumé).
- Mission jouée une seule fois : pas de branchement au site.
- **À tester en jeu (solo), puis envoyer le dcs.log** (lignes `OOF` et `Oil on the Fire : script chargé (7 cibles sur 7, 4 SA-8, Mi-28 true)`) : appel de Darkstar au décollage ; drone annoncé 2 min après, visible sur la liaison de données ; drone abattu → annonce ; sinon alerte à 60 nm ; une GBU-12 sur une plateforme → feu + « X cibles sur 7 » + interception russe ; une GBU-12 sur un navire → compté ou pas (sinon baisser `SEUIL_NAVIRE`) ; voix audibles et pas superposées ; menu F10 Secours ; 3 pages de kneeboard ; briefing avec l'histoire.

## 02/12/2026 : serveurs invités (déployé, pas encore d'essai réel)
- Demande de Thibaud : quelqu'un lance la mission multi chez lui, ses scores doivent compter sur le site, version sécurisée qui limite les interactions. Choix du 02/12 : **scores + joueurs en ligne** (pas de carte live), **par le relais** (pas Tailscale), **plusieurs invités**, **aucun anti-triche**.
- Chemin : hook `circuit_site/BS_invite.lua` chez l'invité → `Code.gs` type `invite` (jeton invité de la propriété `INVITES` = `{"jeton": "nom"}`, 20 dépôts / 10 min, cache 6 h) → R2D2 relève (type `invites`, vrai token) dans `stats_loop` → `check_guests` (commands.py) fusionne avec la base `invite/<nom>` (`sc.guests`, `sc.clean_guest` dans scores.py). « En ligne » du site = l'invité seulement quand aucun serveur Blue Sky n'a de joueurs (`guest_live` ; `live_loop` ne l'écrase plus par un envoi vide).
- Refactor : `merge_scores(key, label, new)` sorti de `_check_scores` ; `save_scores` et `post_feed` prennent une clé / un texte au lieu du serveur.
- Outils : `circuit_site/preparer_invite.ps1 "Nom"` (jeton + hook rempli + notice dans `jeux\dcs\Invites Blue Sky (confidentiel)\`, affiche la valeur d'`INVITES`), `-Retirer` pour couper. Notice : `notice/Notice-serveur-invite-Blue-Sky.pdf`. Doc : `circuit_site/INSTALLATION.md` § 1 bis, `CONFORMITE.md` § 5 (effacement chez un invité).
- Tests : `tools/test_invites.py` (vrai hook → boîte → fusion), 11/11 avec `run_tests.py`. Passe casseur faite : bancs `banc-casseur\relais\a14_invites.js` (47 attaques) et `banc-casseur\scores-dcs-infra\a9_invites.py`, tout bloqué ; 1 trou trouvé et corrigé (INVITES en liste) ; 1 limite acceptée (choix « aucun anti-triche »), détail hors dépôt dans `banc-casseur\failles-ouvertes.md`. Le banc `scores-dcs-infra\outils_banc.py` lisait mal `DEFAULTS` depuis les autorôles du 25/11 : réparé, anciennes attaques rejouées sans écart.
- **Déployé le 02/12** : `Code.gs` recollé par Thibaud, vérifié en ligne (type `invites` avec le vrai token → `{}`, faux jeton invité → `forbidden`). Plugin par `scp` dans `DCSServerBot/plugins/bluesky/` de R2D2 (md5 `fee0652f…` / `44de2e7f…` = local ; anciens dans `~/backups/*.avant-invites-20261202`), bot relancé à 15 h 21 UTC (aucune mission en cours) : « BlueSky loaded », 0 erreur, pas d'alerte de boîte illisible. Copies de `partage/maj/` pas touchées (déjà en retard sur le plugin actif depuis le 25/11 ; seul le maître exécute `commands.py`).
- **Reste à faire** : (3) préparer le premier invité et coller `INVITES` ; (4) essai réel avec l'invité (dcs.log `BS_INVITE … envoye`, journal R2D2 sans « boîte des serveurs invités illisible », pilote au classement). Pour l'invité : io et lfs débloqués dans son `MissionScripting.lua`, sinon pas de `Scores.lua`.

## 03/12/2026 : moteur DCSServerBot 3.0.5.2 → 3.0.5.6 (R2D2 et MSI faits, Weefe à faire)
- Pourquoi : la 3.0.5.5 corrige le bug DCS 2.9.32 « weapon_name manquant » (on est en 2.9.32.30490 ; aucune erreur vue avant), 3.0.5.3 à 3.0.5.5 ont des correctifs de sécurité (API REST, pas exposée chez nous). Même méthode que le 09/11, détail et retour arrière dans `bot BS\PLAN-MAJ-3.0.5.md` (section 7).
- Banc `serveur BS\banc-3.0.5.6` : 3 patchs reportés sans changement (max_hung, IP sans DNS, accueil `off`), plugin chargé, configs strictes OK pour les 3 nœuds, aucune nouvelle commande Discord ou chat à masquer ; répétition de `Maj-Moteur.ps1` (maj, relance, retour, paquet abîmé, moteur cassé) TOUT OK. Contrôles refaits dans l'image Docker de R2D2 avec ses vraies configs (webservice compris) : OK.
- **R2D2 passé le 03/12 à 12 h 32 UTC** (aucun serveur actif) : base migrée (Mission 3.22, UserStatistics 3.17, MissionStatistics 3.8, GameMaster 3.8 ; vues et index seulement, tables du plugin pas touchées), « BlueSky loaded », Discord connecté, 0 erreur. Sauvegardes : `~/backups/dcsserverbot-avant-3.0.5.6-2026-12-03.dump`, `~/backups/moteur-3.0.5.2-2026-12-03.tgz`, image `bluesky-bot-bot:3.0.5.2-avant-3.0.5.6`, dossier `DCSServerBot.ancien-3.0.5.2`.
- ⚠️ Nouveau comportement : une installation par zip sans fichier `version.sha` se croit **toujours** en retard (« New update for DCSServerBot available! » à chaque démarrage, sans effet avec `autoupdate: false`). Au premier démarrage après un changement de version, le maître a voulu lancer `update.py`, s'est arrêté et Docker l'a relancé (sous Docker, `update.py` ne tourne pas : fichiers vérifiés intacts). Conséquence pour les agents : en 3.0.5.6, un agent qui reçoit l'ordre `upgrade` du maître lance `update.py` **même à version égale** → la règle « agents en STOP pendant un changement de moteur du maître » reste vitale.
- **MSI passé à 12 h 35 UTC** (`MAJ-MOTEUR.cmd`, DCS fermé) : agent démarré, connecté, vu par R2D2, le plugin du maître lit son `Scores.lua` ; agent arrêté ensuite (il l'était avant). Ancien moteur : `bot\DCSServerBot.ancien-3.0.5.2`.
- `partage/maj/` à jour (ancien dans `~/backups/partage-maj-avant-3.0.5.6-2026-12-03.tgz`) : `tools/Maj-Moteur.ps1` (3.0.5.2 → 3.0.5.6), `tools/downloads/moteur-3.0.5.6-bluesky.zip` (SHA256 `2FA9DEC5…`, vérifié par HTTP), et `commands.py` / `scores.py` / `db/tables.sql` du plugin actuel (md5 `fee0652f…` / `44de2e7f…`) dans `plugins/bluesky/` et `bot/DCSServerBot/plugins/bluesky/`.
- **Weefe, à faire avant de relancer son agent** (vu pour la dernière fois le 22/11) : FICHIERS / MAJ, double-clic `MAJ-MOTEUR.cmd`, attendre « Moteur 3.0.5.6 installé », puis GO. **Ne jamais cliquer GO avant** : son agent en 3.0.5.2 prendrait la version officielle sans nos patchs. Si `MAJ-MOTEUR` échoue : ne pas cliquer GO, envoyer la fenêtre à Thibaud.
- Pas encore vérifié : connexion de l'agent de Weefe en 3.0.5.6 ; une mission complète avec le nouveau moteur (carte live, scores, pas de « serveur planté », pas d'accueil automatique).

## 03/12/2026 : Oil on the Fire v2 (grill, scores Blue Sky, Stennis gratuit, déco de pont ; PAS testé en jeu)
- Grill du 03/12 : 2 HARM + 2 GBU-10 ; groupe gauche 1-1/1-2 → plateformes, droite 1-3/1-4 → navires, le chef tire 2 HARM (SA-8 devant / derrière), l'ailier relève ; un seul « feu vert GBU-10 » global quand les 4 SA-8 sont morts ; SA-8 en alerte rouge dès le départ ; drone gardé (s'il transmet = message seul) ; 14/04/2026, départ 16 h 30. Annonce : `missions\oil-on-the-fire\annonce_discord.md`.
- Scores Blue Sky : `bs_scores.lua` fabriqué par `fabriquer_scores.py` (partie scores de `script Caucase.lua` avant « SPAWNS » : heures, appontages, atterrissages, records de vol ; ni kills, ni records de kill, ni points, ni série), testé par `test_scores.py`. Carte live : automatique.
- Ajouts : S-3B « S3b » en activation retardée (F10 > Autre > S-3B d'urgence) ; menu « Debug (staff) » visible de tous ; 2 MiG-29 (groupe « 29 ») qui décollent au 1er SA-8 détruit, voix `oof17_mig` ; Hornet renommés thibaud / weefe / blackbird / Ybard ; CAP « 18 cap » (josh, gustave).
- Porte-avions : modèle **Stennis gratuit** à la place du CVN-75 Supercarrier (un membre ne l'a pas), même unité (nom « CVN-75 », id 98) : les avions posés restent dessus. Le Stennis gratuit n'a que 4 places de départ (les catapultes). Link 4 / ACLS pas vérifiés sur ce modèle.
- Déco de pont (`injecter.ps1`, groupes « Deco pont » refaits à chaque passage) : 2 Hornet « BlueSky Ops hight vis » à l'avant tribord, grue AS32-36A, pompiers AS32-P25, 2 tracteurs AS32-31A / 32A, tous à tribord. Testé sur le texte de mission (2 passages identiques, ids uniques) ; **injecté le 03/12 à 21 h 37** (sauvegarde `bakup\opération oil on the fire_2026-12-03_21-37-17`, 31 entrées relues, 13 objets liés au porte-avions), envoyé à Weefe (md5 `53b62aef…` identique sur R2D2, ancienne dans `~/backups/oil-on-the-fire_2026-12-03_21-37-37`).
- Injecté le 03/12 à 21 h 21 (tout sauf la déco), banc 85/85, envoyé à Weefe (`partage/fichiers`).
- **22 h 29 : retour arrière demandé par Thibaud** (« tout ne marchait plus » sur le serveur de Weefe, partie de 22 h 00) : il a remis une sauvegarde de **13 h 46** (Supercarrier CVN-75, noms hornet-1…, ni CAP 18, ni MiG-29, ni S-3B retardé, ni déco). Elle est en place comme mission dans le dossier de Thibaud ; envoyée sur R2D2 puis **retirée du partage à 22 h 30 à sa demande** (rangée dans `~/backups/oil-on-the-fire-1346-retire_2026-12-03_22-30-41`) : plus d'Oil on the Fire dans `partage/fichiers` ; la version cassée est dans `~/backups/oil-on-the-fire-casse_2026-12-03_22-29-19`. Cause **pas trouvée** : le dcs.log de Thibaud (client) ne montre rien, il faut celui du serveur et ce qui ne marchait pas exactement.
- **À tester en jeu** : rien n'explose au spawn sur le pont ; positions des objets (à bouger dans `injecter.ps1` si l'un gêne) ; MiG au 1er SA-8 ; S-3B d'urgence ; menu Debug ; heures de vol et appontage comptés sur le site.

## 03/12/2026 soir : bouton FICHIERS / MAJ, plus de retéléchargement (envoyé dans maj/, Weefe pas encore cliqué)
- Plainte de Thibaud : à chaque FICHIERS / MAJ, Weefe retélécharge tout. Cause probable (pas vue sur son PC) : il déplace ou efface ce qu'il reçoit, et le panneau ne regardait que la présence du fichier dans `Recus de Thibaud\`. Les livrées ne sont plus sur R2D2 depuis le 09/11 (`fichiers/` = 7 missions BS, Chimical Silent, 2 zips école radio).
- `bot BS/tools/bluesky_control_center.py` : liste `Recus de Thibaud\.deja-recus.json` ({chemin: [taille, date]}) ; un fichier de `fichiers/` reçu une fois n'est plus retéléchargé, une nouvelle version (plus récente ou autre taille) arrive. `maj/` inchangé (remis si le fichier local diffère).
- Test : `tools/test_partage.py` (faux partage nginx local : déplacé / effacé, nouvelle version, maj/ remise, liste abîmée ou piégée), 12/12 avec `run_tests.py`, autotest du panneau OK. Passe casseur = les cas « liste abîmée » du test ; les noms venant de R2D2 passent toujours par `safe_target`.
- Envoyé dans `partage/maj/tools/` (md5 `b70e711c…` identique en local, sur disque et par HTTP ; ancien dans `~/backups/bluesky_control_center.py.avant-deja-recus-20261203`). **Weefe** : un clic FICHIERS / MAJ pour recevoir le panneau, le relancer ; ce clic-là peut encore tout retélécharger une dernière fois. Au clic suivant : « Rien de nouveau sur R2D2. » attendu.
- **28/11 nuit** : série v2 (atterrissage validé à 10 s sous 50 nœuds, plus de coupure moteur, 2 min au sol) ; injectée, poussée, envoyée à Weefe.
- **28/11** : bouton « remonter en haut » sur tout le site (commit 8018e60) ; idées « site qui rend bien » triées.
- **28/11** : référencement Discord étudié ; fiche Disboard prête.
- **29/11** : alerte « pseudo Joshua sur 2 comptes » réglée par l'option `known_accounts` ; déployé sur R2D2, commit b76f43f.
- **30/11** : images Docker du bot sur R2D2 (PostgreSQL 18.7, partage en `nginx:stable-alpine`).
- **01/12** : Oil on the Fire (script, 15 voix, briefing, 3 kneeboards) injectée.
- **02/12** : serveurs invités (boîte aux lettres du relais, sans accès à R2D2) déployés.
- **03/12** : moteur 3.0.5.6 sur R2D2 et MSI ; paquet pour Weefe dans `partage/maj/`.

- **03/12** : Oil on the Fire v2 (scores Blue Sky, Stennis gratuit, MiG-29, S-3B d'urgence, déco de pont) ; à 22 h 29, retour à la sauvegarde de 13 h 46 à la demande de Thibaud.
- **03/12 soir** : panneau FICHIERS / MAJ qui ne retélécharge plus (`.deja-recus.json`), test 12/12 ; envoyé dans `maj/tools/`.
