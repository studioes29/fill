/* temps forts types et ce qu’ils demandent, repris de assets/t.js */
window.FILL_TF={
      c: { 1: [[6, 'Vœux du maire', 'vx'], [20, 'Bulletin d’hiver', 'bul'], [27, 'Recensement', 'pa']], 2: [[3, 'Débat d’orientation budgétaire', 'pa'], [10, 'Vacances d’hiver', 'prog'], [24, 'Travaux de printemps', 'pa']],
        3: [[8, 'Journée des droits des femmes', 'pub'], [14, 'Budget voté', 'pa'], [21, 'Nettoyage de printemps', 'aff']], 4: [[1, 'Inscriptions scolaires', 'pa'], [12, 'Vacances de printemps', 'prog'], [25, 'Chasse aux œufs', 'aff']],
        5: [[8, 'Commémoration du 8 mai', 'pa'], [16, 'Fête de la nature', 'aff'], [28, 'Bulletin d’été', 'bul']], 6: [[5, 'Saison estivale', 'pa'], [21, 'Fête de la musique', 'aff'], [28, 'Kermesses', 'pub']],
        7: [[3, 'Programme d’été', 'prog'], [14, 'Fête nationale', 'aff'], [20, 'Marchés estivaux', 'pub']], 8: [[5, 'Animations d’août', 'pub'], [20, 'Forum des associations', 'aff'], [28, 'Rentrée', 'pa']],
        9: [[1, 'Rentrée scolaire', 'pa'], [6, 'Forum des associations', 'aff'], [20, 'Journées du patrimoine', 'prog']], 10: [[1, 'Octobre rose', 'pub'], [6, 'Semaine bleue', 'prog'], [18, 'Vacances de la Toussaint', 'prog']],
        11: [[11, 'Commémoration du 11 novembre', 'pa'], [22, 'Lettre de fin d’année', 'news'], [28, 'Téléthon', 'aff']], 12: [[6, 'Marché de Noël', 'aff'], [15, 'Horaires des fêtes', 'pa'], [22, 'Vœux du maire', 'vx']] },
      e: { 1: [[8, 'Vœux aux clients', 'news'], [15, 'Bilan de l’année', 'pa'], [29, 'Recrutements de printemps', 'rec']], 2: [[5, 'Salon professionnel', 'salon'], [19, 'Portraits d’équipe', 'photo'], [26, 'Lettre clients', 'news']],
        3: [[10, 'Chantier de référence', 'pa'], [17, 'Offres d’emploi', 'rec'], [31, 'Clôture du trimestre', 'pub']], 4: [[7, 'Nouveau produit', 'pa'], [14, 'Portes ouvertes', 'aff'], [28, 'Lettre clients', 'news']],
        5: [[12, 'Salon régional', 'salon'], [19, 'Témoignage client', 'pa'], [26, 'Recrutement d’été', 'rec']], 6: [[9, 'Anniversaire de l’entreprise', 'cp'], [16, 'Chantiers de l’été', 'pub'], [30, 'Fermeture estivale', 'pub']],
        7: [[7, 'Coulisses de l’atelier', 'pub'], [15, 'Fermeture estivale', 'pub'], [29, 'Préparer la rentrée', 'pub']], 8: [[26, 'Rentrée', 'pa'], [28, 'Offres de rentrée', 'pa'], [31, 'Lettre de rentrée', 'news']],
        9: [[8, 'Rentrée commerciale', 'pa'], [16, 'Salon de rentrée', 'salon'], [29, 'Lettre clients', 'news']], 10: [[7, 'Nouvelle réalisation', 'photo'], [14, 'Semaine de l’industrie', 'pub'], [28, 'Recrutement', 'rec']],
        11: [[4, 'Retour d’expérience client', 'pa'], [18, 'Vœux de fin d’année', 'vx'], [25, 'Lettre clients', 'news']], 12: [[5, 'Bilan de l’année', 'pa'], [12, 'Vœux aux clients', 'news'], [19, 'Fermeture des fêtes', 'pub']] }
    };
window.FILL_PK={
    pub: { l: 'Publication', p: { post: 1 } }, pa: { l: 'Publication et actualité', p: { post: 1, actu: 1 } },
    aff: { l: 'Affiche et deux publications', p: { affiche: 1, post: 2 } }, news: { l: 'Lettre d’information', p: { news: 1 } },
    cp: { l: 'Communiqué et publication', p: { presse: 1, post: 1 } }, prog: { l: 'Programme recto verso et publication', p: { flyer: 1, post: 1 } },
    bul: { l: 'Bulletin de 8 pages', p: { bulletin: 8 } }, photo: { l: 'Reportage photo', p: { photo: 1 } },
    vx: { l: 'Carte de vœux et publication', p: { voeux: 1, post: 1 } }, salon: { l: 'Kakémono et publication', p: { grandformat: 1, post: 1 } },
    rec: { l: 'Offre d’emploi : actualité, publication et déclinaison', p: { actu: 1, post: 1, gabarit: 1 } }
  };
