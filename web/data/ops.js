// Contenu de la page Blue Sky Ops. À éditer à la main.
// Photos : les mettre dans assets/ops/ puis les déclarer dans PHOTOS. Uniquement des captures de nuit,
// pas de photos de jour (un filtre vert sur une photo de jour rend mal).
// tiktok / youtube : le lien complet de la vidéo, vide = « vidéo à venir ». date : 'AAAA-MM-JJ'.
(function () {
  const PHOTOS = {
    lune:      { src: 'assets/ops/hornet-lune.jpg', alt: 'Hornet en silhouette devant la pleine lune' },
    pont:      { src: 'assets/ops/hornet-pont-lune.jpg', alt: 'Hornet armé sur le pont, la lune entre les dérives' },
    verriere:  { src: 'assets/ops/pilote-verriere.jpg', alt: 'Pilote sous la verrière, au crépuscule' },
    c130:      { src: 'assets/ops/cockpit-c130-nvg.jpg', alt: 'Cockpit de C-130 en éclairage de nuit' },
    nvg:       { src: 'assets/ops/nvg-ailier.webp', alt: "L'ailier vu dans les lunettes de vision nocturne" },
    hud:       { src: 'assets/ops/cockpit-hornet-nuit.jpg', alt: 'Cockpit de Hornet de nuit, sous les étoiles' },
    plateformes: { src: 'assets/ops/flir-plateformes.jpg', alt: 'Plateformes en mer vues à la caméra infrarouge du pod de ciblage' },
    camp:      { src: 'assets/ops/flir-camp.webp', alt: 'Camp ennemi pointé au pod de ciblage' },
    ville:     { src: 'assets/ops/ville-nuit.jpg', alt: 'Survol de nuit au-dessus des lumières de la ville' },
    f117:      { src: 'assets/ops/f117-nvg-ville.webp', alt: 'F-117 en silhouette au-dessus des lumières de la ville, vu aux lunettes de vision nocturne' }
  };

  window.BS_OPS = {
    demo: false,
    photos: Object.values(PHOTOS),
    // Ce qu'on vole. photo = celle qui s'affiche à côté quand on passe sur la ligne.
    missions: [
      { code: 'CAP', name: 'Patrouille de combat', desc: 'Tenir un secteur, identifier et intercepter tout ce qui y entre.', photo: PHOTOS.lune },
      { code: 'CAS', name: 'Appui rapproché', desc: "Soutenir les troupes au sol sous le guidage d'un contrôleur.", photo: PHOTOS.camp },
      { code: 'SEAD', name: 'Suppression des défenses', desc: 'Faire taire radars et missiles pour ouvrir le passage.', photo: PHOTOS.nvg },
      { code: 'Strike', name: 'Frappe planifiée', desc: 'Un objectif, une heure, et le package qui va avec.', photo: PHOTOS.plateformes },
      { code: 'Interception', name: 'Interception', desc: 'Décoller vite, rejoindre la piste radar et identifier avant de tirer.', photo: PHOTOS.hud }
    ],
    // Dernière opération affichée sur la page. cover hors de PHOTOS : elle ne passe pas dans l'anneau (photo de jour possible).
    // duration vide = case masquée. summary : une ligne vide (deux sauts de ligne) = nouveau paragraphe.
    last: {
      code: 'Oil on the Fire', phase: '', date: '2026-12-08', map: 'Caucase', pilots: 3, duration: '', result: 'Succès',
      cover: { src: 'assets/ops/hornet-mer-oil-on-the-fire.jpg', alt: 'Hornet Blue Sky armé de HARM et de GBU-10, en vol au ras de la mer' },
      tiktok: '',
      summary: "Unité engagée : une patrouille de trois F/A-18C Hornet, embarquée sur le CVN-75 Truman. Breakdown leader, avec Weefe et Blackbird en ailiers.\n\n"
        + "Mission : neutraliser le champ pétrolier de Chatski, soit quatre plateformes sous la protection de quatre systèmes SA-8.\n\n"
        + "Exécution : la patrouille a été catapultée à 21 h 00. Elle a fait le transit vers l'objectif à très basse altitude au-dessus de la mer, "
        + "puis un pop-up sur la zone. Les SA-8 ont été traités en priorité au HARM. Une fois la défense sol-air neutralisée, la patrouille a reçu "
        + "le feu vert pour les frappes GBU-10 sur les plateformes. Un MiG-29 ennemi est entré dans la zone pendant l'opération : il a été intercepté et abattu.\n\n"
        + "Résultat : l'ensemble des munitions tirées a atteint sa cible. Toutes les menaces sur zone ont été neutralisées et les plateformes pétrolières "
        + "sont hors service. Les trois appareils sont rentrés sur le Truman et ont apponté en procédure Case I, sans perte.\n\n"
        + "Mission accomplie."
    },
    // Les deux versions de la livrée. photo vide = « photo à venir » ; ex. photo: 'assets/ops/livree-visibility.jpg'
    livery: {
      tiktok: 'https://www.tiktok.com/@_thibaero_/video/7672770407853739296',
      versions: [
        { name: 'Blue Sky Ops High Visibility', photo: 'assets/ops/livree-high-visibility.jpg' },
        { name: 'Blue Sky Ops Low Visibility', photo: 'assets/ops/livree-low-visibility.jpg' }
      ]
    }
  };
})();
