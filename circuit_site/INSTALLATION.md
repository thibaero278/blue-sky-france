# Circuit stats → site Blue Sky

> État au 03/11/2026 : c'est le **bot** (§ 0) qui alimente le site, depuis R2D2, pour les deux serveurs (MSI et Weefe).
> Le hook `BS_site.lua` (§ 2) n'est plus utilisé, ni Google Sites (§ 4). Schéma d'origine :

```
Serveur DCS  : script Caucase.lua → Scores.lua
                Scripts\Hooks\BS_site.lua → JSON → curl ──► Apps Script ──► Google Sheet "BS Stats"
Ton PC        : publier_maj.bat (changelog)  ─────────────►      │
                                                    ?format=json ──► site (GitHub Pages)
```

## 0. Commerce triangulaire DCS ↔ bot Discord ↔ site (recommandé)

Le bot Discord (DCSServerBot + plugin `bluesky`, dans `bot BS\`) a son maître sur R2D2 et un agent sur chaque PC
serveur DCS (MSI, PC de Weefe). C'est lui le pivot : il remplace le hook `BS_site.lua` (n'installe pas les deux sur le même serveur).
Les scores des serveurs sont fusionnés sur R2D2 avant l'envoi au site. Le hook ne servirait plus que pour un serveur hors cluster : voir § 2.

```
                 Scores.lua, positions (30 s)                stats, joueurs en ligne, carte live
   SERVEUR DCS ─────────────────────────────►  BOT  ─────────────────────────────►  Apps Script ──► SITE
        ▲      ◄─────────────────────────────  DISCORD   activité, événements planifiés    (relais)   │
        │       /annonce, nouvel événement      │  ▲                                                    │
        │       -discord -site -stats (chat)    ▼  │ /pilote /classement /enligne, fil promotions        │
        └──────────────────────────────────── joueurs ◄──── « S'inscrire » = lien de l'événement Discord ┘
```

| De → vers | Quoi |
|---|---|
| DCS → site | stats pilotes (Scores.lua), joueurs en ligne, positions pour la carte live, heure in-game |
| DCS → Discord | salon « fil » : promotions, bilans de vol, vols perdus ; `/pilote`, `/classement`, `/enligne` |
| Discord → site | activité (messages/jour, en ligne par heure, nouveaux membres), planning = événements Discord |
| Discord → DCS | `/annonce` (rôle DCS Admin) ; nouvel événement Discord annoncé en jeu |
| DCS → Discord (joueur) | commandes de chat en jeu `-discord` (lien + prochain événement), `-site`, `-stats` |
| Site → Discord | bouton « S'inscrire » du planning = page de l'événement Discord |

Mise en route :
1. Faire l'étape 1 ci-dessous (Apps Script). Puis copier `bot BS\config\templates\plugins\bluesky.yaml.template`
   en `bot BS\config\dcssb\plugins\bluesky.yaml` (déjà fait sur le PC de Thibaud) et remplir `relay.url` et `relay.token`.
   `feed_channel` = ID du salon Discord pour le fil (clic droit sur le salon → Copier l'identifiant).
2. `bot BS\tools\Install-BlueSkyPlugin.ps1` puis redémarrer le bot (STOP / GO).
3. Mettre l'URL de l'Apps Script dans `web/js/config.js` (`statsUrl`) et pousser sur GitHub.
4. Planning : créer les vols comme **événements Discord**. Dans la description, lignes optionnelles :
   `Type : Formation`, `Carte : Caucase`, `Places : 16` (sans « Places », le site affiche le nombre d'intéressés).

## 1. Google Sheet + Apps Script (toi, une fois)
1. Crée une feuille Google vide nommée **BS Stats**. Les onglets Pilotes, Serveur et Changelog se créent tout seuls.
2. **Extensions → Apps Script**. Remplace le contenu de `Code.gs` par celui du fichier `Code.gs` de ce dossier.
3. **⚙️ Paramètres du projet → Propriétés du script → Ajouter** : propriété `TOKEN`, valeur = le token
   de `secrets.local.ps1` (fichier local, jamais publié sur GitHub).
4. Enregistre, puis **Déployer → Nouveau déploiement → type « Application Web »** :
   - Exécuter en tant que : **Moi**
   - Qui a accès : **Tout le monde**
   - Autorise l'accès quand Google le demande.
5. Copie l'**URL de l'application Web** (`https://script.google.com/macros/s/.../exec`) et colle-la :
   - dans `bot BS\config\dcssb\plugins\bluesky.yaml` (`relay.url`, `relay.token`) — ou dans `BS_site.lua` si pas de bot
   - dans `secrets.local.ps1` (`$url = ...`)
   - dans `web/js/config.js` (`statsUrl: ...`) : le site affiche alors les vraies stats au lieu de la démo.

⚠️ Après chaque modification de `Code.gs`, fais **Déployer → Gérer les déploiements → ✏️ → Version : nouvelle version**,
sinon l'ancienne version reste en ligne. L'URL ne change pas.

## 1 bis. Serveur invité (quelqu'un lance la mission chez lui, hors cluster) — depuis le 02/12/2026

Boîte aux lettres : le hook `BS_invite.lua` de l'invité dépose son `Scores.lua` et ses joueurs en ligne au relais
avec un **jeton invité** ; R2D2 les relève (plugin, `check_guests`) et les fusionne comme un serveur de plus
(base `invite/<nom>`). L'invité n'a aucun accès à R2D2, à la base, à Discord ni au token du relais. Pas d'anti-triche
(choix du 02/12) : il peut gonfler des points ; le couper = retirer son jeton.

1. Une fois : coller le nouveau `Code.gs` et **redéployer** (nouvelle version) ; plugin à jour sur R2D2.
2. Pour chaque invité : `powershell -ExecutionPolicy Bypass -File circuit_site\preparer_invite.ps1 "Nom du serveur"`.
   Il crée `jeux\dcs\Invites Blue Sky (confidentiel)\<Nom>\` (hook rempli + notice PDF, à envoyer à l'invité seul)
   et affiche la valeur à mettre dans la propriété de script **`INVITES`** (Apps Script → Paramètres du projet →
   Propriétés du script ; remplacer toute la valeur). Pas besoin de redéployer pour `INVITES`.
3. Couper un invité : même commande avec `-Retirer`, puis recoller `INVITES` (effet sous 10 min).
- Site : ses pilotes au classement ; pastille « en ligne » = « <Nom> (invité) » seulement quand aucun serveur Blue Sky
  n'a de joueurs ; pas de carte live. Notice de l'invité : `notice\Notice-serveur-invite-Blue-Sky.pdf`.
- Tests : `tools\test_invites.py` (hook → boîte → fusion).

## 2. Sans le bot : hook sur un serveur hors cluster (plus utilisé ; pour un invité, voir 1 bis)
1. Copier `BS_site.lua`, avec l'URL et le token remplis, dans
   `C:\Users\<weefe>\Saved Games\DCS.<nom_serveur>\Scripts\Hooks\` (créer `Hooks` s'il n'existe pas).
2. Redémarrer le serveur DCS. Dans `Logs\dcs.log`, on doit voir `BS_SITE ... BS_site.lua charge`,
   puis `stats envoyees (N pilotes)` environ 1 minute après le lancement d'une mission.
- Le hook lit le `Scores.lua` du même dossier Saved Games, celui qu'écrit `script Caucase.lua`.
- Il envoie les stats quand Scores.lua change, toutes les 5 min (pour les joueurs en ligne), à la connexion
  ou déconnexion d'un joueur, et en fin de mission.
- Il utilise `curl.exe`, fourni avec Windows 10 et 11 ; rien à installer.

## 3. Changelog (ton PC)
Après une modification de `mission\script Caucase.lua`, double-clique sur `publier_maj.bat`.
Le script te demande la version et les notes, puis les envoie dans l'onglet Changelog.

## 4. Google Sites (abandonné : le site est sur GitHub Pages)
1. sites.google.com → **Vide** → nomme le site « Blue Sky France ».
2. Page « Classement » : **Insérer → Intégrer → Par URL** → colle l'URL de l'application Web
   → « Page entière ». Agrandis le cadre.
3. Autres pages : présentation, Discord, TikTok, YouTube, logos (`blue_sky.png`, `logo_bl.png`).
4. **Publier**.

Données brutes en JSON : `<URL>?format=json` (stats + Discord), `<URL>?format=live` (carte live).

## Test rapide sans DCS
Une fois le déploiement fait, envoie des stats de test (PowerShell) :
```powershell
$b = '{"token":"<TOKEN>","type":"scores","server":"test","mission":"test","online":[],"pilots":[{"name":"Test","points":10,"totalFlightTime":3600,"grade":"ROOKIE"}]}'
Invoke-RestMethod -Uri '<URL>' -Method Post -Body $b -ContentType 'application/json'
```
La réponse doit être `ok`, et la ligne « Test » doit apparaître dans l'onglet Pilotes.
