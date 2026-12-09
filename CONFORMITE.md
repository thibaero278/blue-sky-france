# CONFORMITÉ JURIDIQUE — Site Blue Sky France

_Dernière mise à jour : 03/11/2026 (base sur R2D2, scores fusionnés ; page Confidentialité mise à jour : stats additionnées,
atterrissages, vol en cours et trajectoire sur la carte, stockage chez le fondateur en France)_

> Suivi de travail. Ce que voient les visiteurs, ce sont les **pages du site**, reliées depuis le pied de page bleu
> de toutes les pages (colonne « Infos légales » + dernière ligne) :
> `web/mentions-legales.html`, `web/confidentialite.html`, `web/cookies.html`, `web/mes-donnees.html` (formulaire « Supprimer mes stats »).

## 1. Réponses de Thibaud (21/10/2026)
- Particulier, site non monétisé → **régime anonyme** (LCEN art. 1-1 II) : seules les coordonnées de l'hébergeur sont publiées.
- Hébergeur : GitHub Pages. Pas d'autre sous-traitant connu.
- Conservation voulue : « à l'infini », avec un endroit pour demander la suppression totale de ses stats.
- « Beynost » retiré du pied de page (pas obligatoire). Pas d'âge minimum.

## 2. Audit du code (commit 249fa05, Graphify + lecture des fichiers)
| Point | Constat |
|---|---|
| Connexion / OAuth | Aucune (ni Google ni Discord sur le site). |
| Formulaires | Recherche de pilote (locale) ; **nouveau** : formulaire de suppression → Apps Script. |
| Cookies / localStorage / traceurs | Aucun. Pas d'analytics, pub, partage social, reCAPTCHA, embed. → **pas de bandeau**. |
| Contenu publié par les visiteurs | Aucun → pas de mécanisme de signalement DSA nécessaire sur le site. |
| Tiers contactés (reçoivent l'IP) | GitHub Pages (toutes), Apps Script (toutes : pastille serveur), Discord API (Accueil, Discord), OpenStreetMap (Carte). Google Fonts et unpkg **supprimés** (polices dans `web/assets/fonts/`, Leaflet 1.9.4 dans `web/assets/leaflet/`, empreinte SHA-384 identique à l'ancien SRI). |
| Données publiques | Pseudos DCS + stats ; joueurs en ligne + position en jeu ; pseudo Discord + rôle du staff ; organisateur des événements ; prénom « Thibaud » dans l'équipe (`config.js` → `staff`). |
| Stockage | Feuille Google « BS Stats » (Pilotes, Serveur, Changelog, **Demandes**) + propriétés LIVE/DISCORD ; base PostgreSQL de DCSServerBot (UCID, pseudo, **IP**, historique `players_hist`, liaison Discord, stats de mission, et depuis le 03/11 les scores fusionnés `bluesky_scores`, depuis le 09/12 les regroupements de pseudos `/fusion` `bluesky_aliases`, effacés aussi par `/supprimer_pilote`) sur **R2D2**, serveur de Thibaud en France (depuis le 28/10). Anciennes copies : base locale du MSI (gardée en secours) et ancienne installation de Weefe. |

## 3. Ce qui a été fait (21/10/2026)
- Pages mentions légales, confidentialité, cookies, mes données, datées, en HTML, publiques ; liens dans le pied de page de toutes les pages.
- Polices et Leaflet hébergés sur le site (plus d'IP envoyée à Google Fonts / unpkg).
- Formulaire « Supprimer mes stats » : `web/js/pages/mes-donnees.js` → `Code.gs` `suppression_()` (sans token, champ piège anti-robot,
  30 demandes/heure max, protection contre les formules dans Sheets) → onglet **Demandes** + e-mail au propriétaire du script.
  Testé : page (envoi simulé) et `Code.gs` (services Google simulés). **Pas encore actif en ligne** (voir § 4).
- Outil `tools/supprimer_pilote.py` (testé sur une copie : 22 → 21 pilotes, Lua valide).
- 06/11 : page **Blue Sky Ops** (`web/ops.html`). Aucun nouveau tiers ni traceur : photos hébergées sur le site, vidéos TikTok/YouTube
  en **simples liens sortants** (aucun lecteur intégré, rien n'est chargé chez TikTok avant le clic), aucun stockage navigateur.

## 4. Reste à faire par Thibaud
1. ✅ **Fait le 21/10** (formulaire + mails testés par Thibaud). **Redéployer l'Apps Script** : coller le nouveau `circuit_site/Code.gs`, puis Déployer > Gérer les déploiements > modifier > **Nouvelle version**
   (même URL). Google demandera l'autorisation d'envoyer des e-mails (pour te prévenir des demandes) : accepter.
   Tant que ce n'est pas fait, le formulaire répond « la demande n'est pas passée » et renvoie vers Discord.
2. ✅ Site poussé et en ligne (21/10).
3. **Anonymat : GitHub doit vraiment avoir ton identité.** L'art. 1-1 II exige que tu aies communiqué à l'hébergeur tes nom, prénoms,
   domicile et téléphone. Un compte GitHub avec juste un e-mail ne le prouve pas. Piste : remplir tes informations de facturation
   (GitHub > Settings > Billing and licensing > Payment information). Sinon, publier ton identité dans les mentions légales.
   Toute monétisation (pub, affiliation, dons, vente) fait perdre ce régime.
4. **Durées de conservation à valider** : « à l'infini » n'est pas permis (RGPD art. 5.1.e : limitation de la conservation).
   Proposé et affiché sur le site : stats = tant que le pilote vole, effacées après **3 ans sans connexion** ;
   base du bot (UCID, IP, historique) = **12 mois** après la dernière connexion ; demandes = 1 an après traitement.
   À appliquer une fois par an : `/prune` (Discord, « users », 365 jours) et `supprimer_pilote.py` pour les pilotes absents depuis 3 ans.
5. Optionnel : `upload_errors: false` dans `cloud.yaml` du bot (les rapports de plantage partent chez le développeur de DCSServerBot).
6. Informer Weefe : son PC n'a plus de base (agent du cluster, la base est sur R2D2), mais son ancienne installation
   de DCSServerBot en garde une copie : la supprimer, ou y appliquer aussi les suppressions et durées.
   Même chose pour la base locale du MSI (copie du 28/10).

## 5. Procédure pour une demande de suppression (délai : 1 mois, RGPD art. 12.3)
1. E-mail reçu / ligne « A traiter » dans l'onglet Demandes.
2. Vérifier que c'est bien la personne : **MP Discord au compte indiqué, et attendre sa confirmation avant d'effacer**.
   Les deux pseudos sont publics : n'importe qui peut remplir le formulaire au nom d'un autre (passe casseur du 20/11).
3. Sur Discord (rôle DCS Admin) : **`/supprimer_pilote pseudo`** (depuis le 03/11/2026). Le bot efface d'un coup **tous
   les pseudos du même UCID** du total (R2D2) et republie le site. Les `Scores.lua` des serveurs (MSI, Weefe) qui les
   contiennent encore sont ignorés pour ces pseudos, puis nettoyés automatiquement au prochain lancement de mission.
   Si la personne rejoue plus tard, elle repart de zéro. Limite : un serveur **jamais lu** par R2D2 (nouveau serveur)
   réimporterait le pilote ; le nettoyer avant avec `python tools/supprimer_pilote.py "…\Scores.lua" "pseudo"`.
   Ancien pseudo sans UCID connu (avant le bot) : le donner aussi à `/supprimer_pilote`.
   Serveurs invités (depuis le 02/12/2026, `circuit_site/BS_invite.lua`) : R2D2 ne leur renvoie rien, leur `Scores.lua`
   n'est donc pas nettoyé. Le pilote supprimé y est ignoré tant qu'il n'y rejoue pas ; demander à l'hébergeur de passer
   `tools/supprimer_pilote.py` sur son fichier. Leurs dépôts transitent par le cache d'Apps Script (6 h au plus).
4. Retirer le pseudo des alias dans `web/js/config.js` (`pilotAliases`) s'il y est, et de `web/data/stats.json`
   (`tools/supprimer_pilote.py` le fait), pousser le site.
5. Discord : `/prune user:<membre ou UCID>` (efface le joueur de la base du bot).
   ⚠️ À vérifier : que `players_hist` (historique des IP) est bien vidé aussi (sinon `DELETE FROM players_hist WHERE ucid = …`).
6. Mettre « Traité le JJ/MM » dans la feuille, prévenir la personne sur Discord.

## 6. Points à vérifier avec la CNIL ou un juriste
- RGPD art. 13.1.a : l'identité du responsable de traitement doit être donnée. Le régime anonyme de la LCEN ne couvre que les
  mentions légales ; ici le responsable est désigné comme « le fondateur, particulier » avec un contact Discord + formulaire. Zone grise.
  Une adresse e-mail dédiée (sans ton nom) renforcerait le contact.
- Exception domestique (RGPD art. 2.2.c) : ne s'applique pas, car les données sont publiées sur Internet.
- Transferts hors UE : GitHub, Google, Discord déclarent le Data Privacy Framework UE–États-Unis (vérifié dans leurs politiques).
- Références vérifiées sur Légifrance le 21/10/2026 : LCEN art. 1-1 II et 1-2 (loi SREN 2024-449). Ne pas citer l'ancien art. 6 III.
  L'art. 1-1 II n'exige que le **nom et l'adresse** de l'hébergeur : pas besoin de son téléphone en régime anonyme.

## 7. Repris de la version du 20/10 (autre session, remplacée par celle-ci le 21/10)
Une première version des pages avait été mise en ligne le 20-21/10, avant les réponses de Thibaud
(placeholders publics, Google Fonts, sans formulaire). Elle est remplacée ; ses remarques encore utiles :
- **`web/data/stats.json` est dans un dépôt public** : un pseudo effacé reste lisible dans l'historique Git.
  Effacement complet = réécrire l'historique, ou ne plus versionner ce fichier (le site lit déjà le relais Apps Script).
- **Weefe** fait tourner le serveur et sa copie du bot : si vous décidez ensemble de l'usage des données, c'est une
  responsabilité conjointe (RGPD art. 26), à formaliser par un petit accord écrit entre vous.
- Demander l'accord de chaque membre de l'équipe affiché (indicatif, prénom). « Thibaud, Fondateur » sur l'accueil réduit l'anonymat : à toi de voir.
- Discord Developer Portal : mettre l'URL de `confidentialite.html` dans la fiche du bot. Chiffrement au repos de la base PostgreSQL : non traité.
- GitHub a aussi une entité européenne (GitHub B.V., Amsterdam) : je n'ai pas vérifié laquelle des deux fournit GitHub Pages en France.
  Pour l'instant, c'est GitHub, Inc. qui figure sur le site.
- Chaînes TikTok/YouTube liées : si elles deviennent monétisées, faire confirmer par un juriste que le site reste non professionnel.
- Les pages sans données (mentions, confidentialité, cookies) appellent quand même Apps Script pour la pastille du serveur : on pourrait l'éviter.
