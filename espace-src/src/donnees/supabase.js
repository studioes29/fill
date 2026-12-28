// Module donnees/supabase.
// Fichier de l'Espace Fill reconstitué depuis le bundle en ligne ; concaténé dans l'ordre de src/ordre.txt.

var moduleSupabase = t({
    DEMO_VISITEUR: () => DEMO_VISITEUR,
    MODE_REEL: () => MODE_REEL,
    R: () => api,
    changerMotDePasse: () => changerMotDePasse,
    charger: () => charger,
    deconnecter: () => deconnecter,
    essayerDemo: () => essayerDemo,
    inscrire: () => inscrire,
    motDePasseOublie: () => motDePasseOublie,
    ouvertureEnAttente: () => ouvertureEnAttente,
    quitterDemo: () => quitterDemo,
    sb: () => clientSupabase,
    seConnecter: () => seConnecter,
    sessionUtilisateur: () => sessionUtilisateur,
    surConnexion: () => surConnexion,
    verifierLienEmail: () => verifierLienEmail,
  });
var URL_SUPABASE = `https://nfnbseonwgmtouxsaajd.supabase.co`;
var CLE_PUBLIABLE = `sb_publishable_MxiZLadQLogoTmBYHi0ZJw_mNmcW38Q`;
var demoDemandee = (() => {
    try {
      return (
        new URLSearchParams(location.search).has(`demo`) && sessionStorage.setItem(`fill-demo`, `1`),
        sessionStorage.getItem(`fill-demo`) === `1`
      );
    } catch {
      return !1;
    }
  })();
var MODE_REEL = !!CLE_PUBLIABLE && !demoDemandee;
var DEMO_VISITEUR = demoDemandee;
var quitterDemo = (e = ``) => {
    try {
      (sessionStorage.removeItem(`fill-demo`), localStorage.removeItem(`fill-espace-demo-v3-moi`));
    } catch {}
    location.href = location.pathname + e;
  };
var essayerDemo = () => {
    try {
      sessionStorage.setItem(`fill-demo`, `1`);
    } catch {}
    location.href = location.pathname + `?demo`;
  };
var clientSupabase = MODE_REEL
    ? qf(URL_SUPABASE, CLE_PUBLIABLE, {
        auth: {
          persistSession: !0,
          detectSessionInUrl: !0,
          flowType: `pkce`,
        },
      })
    : null;
var donnees = (e) => {
    if (e.error) throw Error(e.error.message);
    return e.data;
  };
// toujours l'adresse de l'Espace : porte.js transmet aux pages d'accès (espace/entrer/)
var adresseRetour = () => location.origin + location.pathname.replace(/entrer\/(index\.html)?$/, ``);
var messageErreurAuth = (e) =>
    /invalid login|invalid credentials/i.test(e)
      ? `Adresse ou mot de passe incorrect.`
      : /different from the old|same.password/i.test(e)
        ? `C’est déjà votre mot de passe actuel. Choisissez-en un autre.`
      : /already registered|already exists/i.test(e)
        ? `Un compte existe déjà avec cette adresse. Connectez-vous, ou utilisez « Mot de passe oublié ».`
        : /password.*(short|least|characters)/i.test(e)
          ? `Le mot de passe doit compter 8 caractères au moins.`
          : /email.*not.*confirmed/i.test(e)
            ? `Cette adresse n’est pas encore confirmée.`
            : /rate limit|too many/i.test(e)
              ? `Trop d’essais rapprochés. Patientez une minute.`
              : /invalid.*email|email.*invalid/i.test(e)
                ? `Cette adresse e-mail n’est pas valide.`
                : `Une erreur est survenue. Réessayez dans un instant.`;
// Le lien personnel des mails (espace/#c.<jeton>) : la fonction « projet » rend de quoi ouvrir la session, sans mot de passe.
var parLien = async (jeton) => {
    let r = await fetch(`${URL_SUPABASE}/functions/v1/projet`, { method: `POST`, headers: { "content-type": `text/plain;charset=UTF-8` }, body: JSON.stringify({ action: `entrer`, jeton }) }).catch(() => null), d = await r?.json?.().catch(() => null);
    if (!d || d.erreur) throw Error(d?.erreur?.replace(/'/g, `’`) ?? `Le service ne répond pas. Réessayez dans un instant.`);
    return d;
  };
var ouvrirLien = async (d) => {
    let r = await clientSupabase.auth.verifyOtp({ token_hash: d.token_hash, type: d.type });
    if (r.error) throw Error(`Ce lien n’a pas pu ouvrir votre espace. Réessayez dans un instant.`);
  };
var seConnecter = async (e, t) => {
    let n = await clientSupabase.auth.signInWithPassword({
      email: e,
      password: t,
    });
    if (n.error) throw Error(messageErreurAuth(n.error.message));
  };
// Mails d'accès au gabarit de Fill (fonction « acces ») ; si elle ne répond pas, Supabase envoie le sien.
var demanderAcces = async (e) => {
    let t = await clientSupabase.functions.invoke(`acces`, { body: e }).catch(() => ({ error: {} }));
    if (!t.error) return !0;
    let n = t.error.context;
    if (!n || !n.status || n.status >= 500 || n.status === 404) return !1;
    throw Error(messageErreurAuth((await n.json().catch(() => ({}))).erreur ?? ``));
  };
var inscrire = async (e, t, n) => {
    if (await demanderAcces({ action: `inscription`, email: e, mdp: t, ouverture: n })) return !1;
    let r = await clientSupabase.auth.signUp({
      email: e,
      password: t,
      options: {
        emailRedirectTo: adresseRetour(),
        data: {
          ouverture: n,
        },
      },
    });
    if (r.error) throw Error(messageErreurAuth(r.error.message));
    if (r.data.user && !r.data.user.identities?.length) throw Error(messageErreurAuth(`already registered`));
    return !!r.data.session;
  };
var motDePasseOublie = async (e) => {
    if (await demanderAcces({ action: `oublie`, email: e })) return;
    let t = await clientSupabase.auth.resetPasswordForEmail(e, {
      redirectTo: adresseRetour(),
    });
    if (t.error) throw Error(messageErreurAuth(t.error.message));
  };
// « Entrer sans mot de passe » : le lien reçu ouvre l'Espace, sans changer de mot de passe.
var lienParMail = async (e) => {
    if (!(await demanderAcces({ action: `lien`, email: e }))) throw Error(messageErreurAuth(``));
  };
var changerMotDePasse = async (e) => {
    let t = await clientSupabase.auth.updateUser({
      password: e,
    });
    if (t.error) throw Error(messageErreurAuth(t.error.message));
  };
var verifierLienEmail = async () => {
    let e = new URLSearchParams(location.search),
      t = e.get(`token_hash`),
      n = e.get(`type`);
    if (!t || !n) return null;
    if (
      (history.replaceState(null, ``, location.pathname + location.hash),
      (
        await clientSupabase.auth.verifyOtp({
          token_hash: t,
          type: n,
        })
      ).error)
    )
      throw Error(`Ce lien a expiré ou a déjà servi. Demandez-en un nouveau.`);
    return n;
  };
var sessionUtilisateur = async () => (await clientSupabase.auth.getSession()).data.session?.user.id ?? null;
var deconnecter = () => clientSupabase.auth.signOut();
var surConnexion = (e) => clientSupabase.auth.onAuthStateChange((t, n) => e(n?.user.id ?? null, t));
var ouvertureEnAttente = async () => (await clientSupabase.auth.getUser()).data.user?.user_metadata?.ouverture ?? null;
var charger = async () => {
    let [e, t, n, r, i, a, o, s, c, l, u, d] = (
        await Promise.all(
          [
            `organisation`,
            `profil`,
            `demande`,
            `demande_ligne`,
            `piece_jointe`,
            `message`,
            `version_livrable`,
            `historique`,
            `registre`,
            `fermeture`,
            `periode_preelectorale`,
            `commande`,
          ].map((e) => clientSupabase.from(e).select(`*`)),
        )
      ).map((e) => donnees(e)),
      f = await clientSupabase.from(`parametre`).select(`*`).maybeSingle(),
      [p, m, h, g, qs, mf, qa] = await Promise.all([
        clientSupabase.from(`brouillon`).select(`*`),
        clientSupabase
          .from(`journal`)
          .select(`*`)
          .order(`date`, {
            ascending: !1,
          })
          .limit(60),
        clientSupabase.from(`facture`).select(`*`),
        clientSupabase.from(`acces_compte`).select(`*`),
        clientSupabase.from(`question`).select(`*`).order(`creee`),
        clientSupabase.rpc(`mes_factures`),
        clientSupabase.from(`question_auto`).select(`id, le, organisation_id, auteur_id, cle, question, reponse`).not(`organisation_id`, `is`, null).order(`id`, { ascending: !1 }).limit(60),
      ]),
      _ = g.error ? [] : (g.data ?? []),
      v = p.data ?? [],
      y = e.map((e) => {
        let t = u.find((t) => t.organisation_id === e.id && t.fin >= new Date().toISOString().slice(0, 10));
        return {
          id: e.id,
          nom: e.nom,
          type: e.type,
          formule: e.formule,
          debut: e.statut !== `active` && e.formule === `relais` && e.brief?.jour ? e.brief.jour : e.debut,
          engagementMois: e.engagement_mois,
          statut: e.statut === `active` ? `active` : `a_activer`,
          siret: e.siret ?? void 0,
          codeService: e.code_service ?? void 0,
          bonCommande: e.bon_commande ?? void 0,
          numeroEngagement: e.numero_engagement ?? void 0,
          essai: e.essai ?? !1,
          jetonPaiement: e.jeton_paiement ?? void 0,
          virement: e.virement_le ?? void 0,
          fin: e.fin ?? e.brief?.fin ?? void 0,
          // comment la commande a été acceptée ; vide : compte ouvert en ligne, le premier mois ou le bon reste à faire
          accord: e.accord ?? null,
          lancement: e.brief ? { brief: e.brief } : void 0,
          valideur: e.valideur ?? null,
          passation: e.dossier_url ?? void 0,
          relaisSemaine: e.relais_semaine ?? !1,
          anniversaire: e.anniversaire ?? void 0,
          sansIA: e.sans_ia,
          periodePreelectorale: t
            ? {
                debut: t.debut,
                fin: t.fin,
                election: t.election,
              }
            : null,
          acces: _.filter((t) => t.organisation_id === e.id).map((e) => ({
            canal: e.canal,
            statut: e.statut,
            note: e.note ?? void 0,
            maj: e.maj,
          })),
        };
      }),
      b = t
        .filter((e) => e.actif !== !1)
        .map((e) => ({
          id: e.id,
          nom: e.nom,
          email: e.email,
          fonction: e.fonction ?? void 0,
          telephone: e.telephone ?? void 0,
          role: e.role,
          organisationId: e.organisation_id,
          plafondMensuel: e.plafond_mensuel,
          visiteVue: e.visite_vue,
          suppleantDes: e.suppleant_des ?? null,
          suppleantAu: e.suppleant_jusqu_au ?? null,
          absence: `suppleant_des` in e,
          mailsEtapes: e.mails_etapes !== !1,
        }))
        // la personne qui valide à la place du référent : elle n’a pas de compte, son lien arrive par mail
        .concat(e.filter((e) => e.valideur?.email).map((e) => ({ id: `valideur`, nom: e.valideur.nom, email: e.valideur.email, role: `contributeur`, valide: !0, organisationId: e.id, plafondMensuel: 0, visiteVue: !0, mailsEtapes: !0 }))),
      x = async (e) => ({
        ...e,
        src: e.chemin ? await adresseSignee(e.chemin) : void 0,
        ...(e.vues?.length ? { pages: (await Promise.all(e.vues.map(adresseSignee))).filter(Boolean) } : {}),
      }),
      S = await Promise.all(
        o.map(async (e) => ({
          ...e,
          fichiers: rangerFichiers(await Promise.all((e.fichiers ?? []).map(x))),
        })),
      );
    return {
      organisations: y,
      utilisateurs: b,
      demandes: n
        .sort((e, t) => t.creee.localeCompare(e.creee))
        .map((e) => ({
          id: e.id,
          numero: e.numero,
          organisationId: e.organisation_id,
          auteurId: e.auteur_id,
          titre: e.titre,
          lignes: r
            .filter((t) => t.demande_id === e.id)
            .map((e) => ({
              prestation: e.prestation,
              quantite: e.quantite,
            })),
          urgente: e.urgente,
          parution: e.parution,
          heure: e.heure ?? null,
          brief: e.brief,
          pieces: i.filter((t) => t.demande_id === e.id).map((e) => e.nom),
          statut: e.statut,
          creee: e.creee,
          unites: e.unites,
          unitesHorsForfait: e.unites_hors_forfait,
          livraison: e.livraison,
          corrections: e.corrections,
          messages: a
            .filter((t) => t.demande_id === e.id)
            .sort((e, t) => e.creee.localeCompare(t.creee))
            .map((e) => ({
              id: e.id,
              auteurId: e.auteur_id,
              date: e.creee,
              texte: e.texte,
              systeme: e.systeme,
              points: e.points?.length ? e.points : void 0,
            })),
          versions: S.filter((t) => t.demande_id === e.id)
            .sort((e, t) => e.numero - t.numero)
            .map((e) => ({
              id: e.id,
              numero: e.numero,
              date: e.creee,
              note: e.note ?? void 0,
              fichiers: e.fichiers,
            })),
          historique: s
            .filter((t) => t.demande_id === e.id)
            .sort((e, t) => e.id - t.id)
            .map((e) => ({
              date: e.date,
              statut: e.statut,
              par: e.par ?? `pilote`,
              type: e.type,
              detail: e.detail ?? void 0,
            })),
          brouillon: (() => {
            let t = v.find((t) => t.demande_id === e.id);
            return t
              ? {
                  date: t.maj,
                  ...t.contenu,
                }
              : null;
          })(),
        })),
      registre: c.map((e) =>
        e.type === `debit`
          ? {
              id: e.id,
              organisationId: e.organisation_id,
              periode: e.periode,
              type: `debit`,
              unites: e.unites,
              demandeId: e.demande_id,
              etat: e.etat,
              date: e.date,
            }
          : e.type === `ajustement`
            ? {
                id: e.id,
                organisationId: e.organisation_id,
                periode: e.periode,
                type: `ajustement`,
                unites: e.unites,
                motif: e.motif,
                source: e.source,
                commandeId: e.commande_id ?? void 0,
                date: e.date,
              }
            : {
                id: e.id,
                organisationId: e.organisation_id,
                periode: e.periode,
                type: e.type,
                unites: e.unites,
                motif: e.motif ?? void 0,
                date: e.date,
              },
      ),
      commandes: d.map((e) => ({
        id: e.id,
        organisationId: e.organisation_id,
        auteurId: e.auteur_id,
        unites: e.unites,
        prixUnitaire: Number(e.prix_unitaire),
        total: Number(e.total),
        statut: e.statut,
        bonCommande: e.bon_commande ?? void 0,
        numeroEngagement: e.numero_engagement ?? void 0,
        date: e.creee,
      })),
      prochainNumero: 0,
      fermetures: l.map((e) => ({
        debut: e.debut,
        fin: e.fin,
        motif: e.motif,
      })),
      capacite: f.data?.capacite_semaine ?? 30,
      pilote: {
        confirmation: f.data?.pilote_confirmation ?? !0,
        atelier: f.data?.pilote_atelier ?? !0,
        relances: f.data?.pilote_relances ?? !0,
        activation: f.data?.pilote_activation ?? !1,
        facturation: f.data?.pilote_facturation ?? !1,
      },
      journal: (m.data ?? []).map((e) => ({
        id: String(e.id),
        date: e.date,
        texte: texteJournal(e),
        demandeId: e.cible ?? void 0,
        organisationId: e.organisation_id ?? void 0,
        auto: !e.acteur,
      })),
      factures: (h.data ?? []).map((e) => ({
        id: e.id,
        organisationId: e.organisation_id,
        periode: e.periode,
        totalHT: Number(e.total_ht),
        statut: e.statut,
        date: e.date,
        lignes: e.lignes ?? [],
      })),
      // les vraies factures, en PDF (facture_emise) ; `factures` ci-dessus reste le relevé de chaque période
      facturesPdf: mf.error ? [] : (mf.data ?? []),
      // conversation « Une question », hors de toute demande ; absente tant que la table n'existe pas
      questions: qs.error ? null : (qs.data ?? []).map((e) => ({ id: e.id, auteurId: e.auteur_id, texte: e.texte, date: e.creee })),
      // les questions toutes prêtes déjà touchées, avec leur réponse automatique : elles reprennent leur place dans la même conversation
      questionsAuto: qa.error ? [] : (qa.data ?? []).reverse().map((e) => ({ id: e.id, auteurId: e.auteur_id, organisationId: e.organisation_id, date: e.le, cle: e.cle, q: e.question, r: e.reponse })),
    };
  };
var texteJournal = (e) =>
    ({
      statut: `Demande passée à « ${e.details?.vers ?? ``} »`,
      modification: `Demande modifiée par le client`,
      commande: `Commande de ${e.details?.unites ?? ``} unités`,
      inscription: `Nouveau compte`,
      activation: `Premières unités créditées`,
      bon_commande: `Bon de commande reçu`,
      commande_validee: `Commande validée`,
      invitation: `Collègue invité`,
      membre_retire: `Accès retiré`,
      acces: `Accès aux comptes mis à jour par le client`,
      acces_verifie: `Accès aux comptes vérifié`,
    })[e.action] ?? e.action;
var appelRpc = async (e, t) => donnees(await clientSupabase.rpc(e, t));
// une adresse signée sert cinquante minutes : la même image n'est pas rechargée à chaque relecture des données
var signees = new Map();
var adresseSignee = async (chemin) => {
  const s = signees.get(chemin);
  if (s && Date.now() - s.t < 3e6) return s.u;
  const u = (await clientSupabase.storage.from(`fichiers`).createSignedUrl(chemin, 3600)).data?.signedUrl;
  if (u) signees.set(chemin, { u, t: Date.now() });
  return u;
};
var api = {
    deposer: async (e) => {
      let t = {
        p_titre: e.titre,
        p_lignes: e.lignes,
        p_urgente: e.urgente,
        p_parution: e.parution,
        p_brief: e.brief,
      };
      if (!e.heure) return appelRpc(`deposer_demande`, t);
      try {
        return await appelRpc(`deposer_demande`, {
          ...t,
          p_heure: e.heure,
        });
      } catch (n) {
        if (!/function|fonction|schema cache/i.test(n.message)) throw n;
        return await appelRpc(`deposer_demande`, {
          ...t,
          p_brief: `${e.brief}\n\nHeure de publication souhaitée : ${e.heure.replace(`:`, ` h `)}`,
        });
      }
    },
    modifier: async (e, t, n) => {
      let r = {
        p_demande: e,
        p_titre: t.titre,
        p_lignes: t.lignes,
        p_urgente: t.urgente,
        p_parution: t.parution,
        p_brief: t.brief,
        p_detail: n,
      };
      if (!t.heure) return appelRpc(`modifier_demande`, r);
      try {
        return await appelRpc(`modifier_demande`, {
          ...r,
          p_heure: t.heure,
        });
      } catch (e) {
        if (!/function|fonction|schema cache/i.test(e.message)) throw e;
        return appelRpc(`modifier_demande`, {
          ...r,
          p_brief: `${t.brief}\n\nHeure de publication souhaitée : ${t.heure.replace(`:`, ` h `)}`,
        });
      }
    },
    confirmer: (e, t, n, r) =>
      appelRpc(`confirmer_demande`, {
        p_demande: e,
        p_unites: t ?? null,
        p_motif_ajustement: n ?? null,
        p_livraison: r ?? null,
      }),
    accord: (e, t) =>
      appelRpc(`donner_accord`, {
        p_demande: e,
        p_accepte: t,
      }),
    agir: (e, t, n) =>
      appelRpc(`changer_statut`, {
        p_demande: e,
        p_action: t,
        p_texte: n ?? null,
      }),
    ecrire: async (e, t, n, r) =>
      donnees(
        await clientSupabase.from(`message`).insert({
          demande_id: e,
          organisation_id: t,
          auteur_id: n,
          texte: r,
        }),
      ),
    ajuster: (e, t, n, r) =>
      appelRpc(`ajuster_unites`, {
        p_organisation: e,
        p_unites: t,
        p_source: n,
        p_motif: r,
      }),
    commander: (e) =>
      appelRpc(`commander_unites`, {
        p_unites: e,
      }),
    creerCompte: (e) =>
      appelRpc(`creer_compte`, {
        p_structure: e.structure,
        p_type: e.type,
        p_siret: e.siret,
        p_nom: e.nom,
        p_fonction: e.fonction,
        p_formule: e.formule,
        p_engagement: e.engagement,
        p_telephone: e.telephone || null,
        p_adresse: e.adresse || null,
        p_jeton: e.jeton || null,
      }),
    alerter: (e, t = `inscription`, n) => {
      clientSupabase.functions
        .invoke(`alerte`, {
          body: {
            organisation: e,
            motif: t,
            commande: n,
          },
        })
        .catch(() => null);
    },
    validerCommande: (e) =>
      appelRpc(`valider_commande`, {
        p_commande: e,
      }),
    notifier: (e, t) => {
      clientSupabase.functions
        .invoke(`notifier`, {
          body: {
            evenement: e,
            ...t,
          },
        })
        .catch(() => null);
    },
    inviter: async (e) => {
      let t = await clientSupabase.functions.invoke(`inviter`, {
        body: e,
      });
      if (t.error) {
        let e = `L’invitation n’a pas pu partir. Réessayez dans un instant.`;
        try {
          e = (await t.error.context?.json())?.erreur ?? e;
        } catch {}
        throw Error(e);
      }
      return t.data;
    },
    retirerMembre: (e) =>
      appelRpc(`retirer_membre`, {
        p_profil: e,
      }),
    reglerMembre: (e, t, n) =>
      appelRpc(`regler_membre`, {
        p_profil: e,
        p_role: t,
        p_plafond: n,
      }),
    activer: (e) =>
      appelRpc(`activer_organisation`, {
        p_organisation: e,
      }),
    capacite: async (e) =>
      donnees(
        await clientSupabase
          .from(`parametre`)
          .update({
            capacite_semaine: e,
          })
          .eq(`id`, !0),
      ),
    pilote: async (e, t) =>
      donnees(
        await clientSupabase
          .from(`parametre`)
          .update({
            [`pilote_${e}`]: t,
          })
          .eq(`id`, !0),
      ),
    sansIA: async (e, t) =>
      donnees(
        await clientSupabase
          .from(`organisation`)
          .update({
            sans_ia: t,
          })
          .eq(`id`, e),
      ),
    bonCommande: (e, t, n) =>
      appelRpc(`deposer_bon_commande`, {
        p_chemin: e,
        p_commande: t ?? null,
        p_engagement: n ?? null,
      }),
    annulerCommande: (e) =>
      appelRpc(`annuler_commande`, {
        p_commande: e,
      }),
    declarerAcces: (e, t, n) =>
      appelRpc(`declarer_acces`, {
        p_canal: e,
        p_statut: t,
        p_note: n ?? null,
      }),
    verifierAcces: (e, t, n, r) =>
      appelRpc(`verifier_acces`, {
        p_organisation: e,
        p_canal: t,
        p_ok: n,
        p_note: r ?? null,
      }),
    essai: async (e, t) =>
      donnees(
        await clientSupabase
          .from(`organisation`)
          .update({
            essai: t,
          })
          .eq(`id`, e),
      ),
    marquerVisite: () => appelRpc(`marquer_visite`, {}),
    // la correction et ses repères partent ensemble
    corriger: (e, t, n) => appelRpc(`demande_corriger`, { p_demande: e, p_texte: t, p_points: n ?? [] }),
    telecharger: async (e, t) => {
      let n = await clientSupabase.storage.from(`fichiers`).createSignedUrl(e, 600, { download: t || !0 });
      if (n.error || !n.data?.signedUrl) throw Error(`Fichier introuvable`);
      return n.data.signedUrl;
    },
    // la page se ferme juste après une validation : l'envoi se termine sans elle (keepalive)
    validerEnPartant: (e) => {
      try {
        let t = JSON.parse(localStorage.getItem(`sb-nfnbseonwgmtouxsaajd-auth-token`)).access_token,
          n = (n, r) => fetch(URL_SUPABASE + n, { method: `POST`, keepalive: !0, headers: { apikey: CLE_PUBLIABLE, authorization: `Bearer ${t}`, "content-type": `application/json` }, body: JSON.stringify(r) });
        n(`/rest/v1/rpc/changer_statut`, { p_demande: e, p_action: `valider`, p_texte: null }).then(() => n(`/functions/v1/notifier`, { evenement: `statut`, demande: e })).catch(() => null);
      } catch {}
    },
    confier: (e, t, n) => appelRpc(`confier_validation`, { p_profil: e, p_des: t ?? null, p_jusqu_au: n ?? null }),
    mailsEtapes: (e) => appelRpc(`regler_mails_etapes`, { p_actif: e }),
    monAbonnement: () => appelRpc(`mon_abonnement`, {}),
    arreterAbonnement: (mot, date) => appelRpc(`arreter_abonnement`, { p_mot: mot || null, p_date: date }),
    garderAbonnement: () => appelRpc(`garder_abonnement`, {}),
    // le brief de lancement ; la réponse dit combien de dates dépassent les unités
    brief: async (b) => {
      let r = await clientSupabase.functions.invoke(`projet`, { body: { action: `espace_brief`, brief: b } });
      if (r.error) throw Error((await r.error.context?.json?.().catch(() => null))?.erreur ?? `Votre brief n’est pas passé. Vos réponses sont gardées, réessayez dans un instant.`);
      return r.data;
    },
    monProjet: () => appelRpc(`mon_projet`, {}),
    monRelais: () => appelRpc(`mon_relais`, {}),
    finRelais: (e) => appelRpc(`mon_relais_fin`, { p_fin: e }),
    valideur: (e, t) => appelRpc(`regler_valideur`, { p_nom: e || null, p_email: t || null }),
    questionAuto: async (e, t, n) => donnees(await clientSupabase.from(`question_auto`).insert({ organisation_id: e, auteur_id: t, offre: n.offre, etape: n.etape, cle: n.cle, question: n.q, reponse: n.r })),
    question: async (e, t, n) => donnees(await clientSupabase.from(`question`).insert({ organisation_id: e, auteur_id: t, texte: n })),
    avis: async (e, t, n) => {
      let r = await clientSupabase.functions.invoke(`relecture`, { body: { action: `creer`, demande: e, usage: `avis`, nom: t, fonction: ``, email: n } });
      if (r.error) throw Error((await r.error.context?.json?.().catch(() => null))?.erreur ?? `Le message n’a pas pu partir. Réessayez dans un instant.`);
    },
    dossier: async (e, t) => {
      let n = await clientSupabase.storage.from(`fichiers`).list(`${e}/${t}`, { limit: 200, sortBy: { column: `created_at`, order: `desc` } });
      return n.error ? [] : (n.data ?? []).filter((e) => e.id).map((n) => ({ nom: n.name.replace(/^\d{13}-/, ``), chemin: `${e}/${t}/${n.name}` }));
    },
    bilan: async () => {
      let e = await clientSupabase.from(`bilan`).select(`periode, donnees`).not(`envoye_le`, `is`, null).order(`debut`, { ascending: !1 }).limit(1).maybeSingle();
      return e.error || !e.data ? null : { periode: e.data.periode, d: e.data.donnees };
    },
    lienFichier: async (e) => {
      let t = await clientSupabase.storage.from(`fichiers`).createSignedUrl(e, 600);
      if (t.error || !t.data?.signedUrl) throw Error(`Fichier introuvable`);
      return t.data.signedUrl;
    },
    facturer: (e) =>
      appelRpc(`emettre_factures`, {
        per: e,
      }),
    atelier: async (e, t = ``) => {
      if (
        (
          await clientSupabase.functions.invoke(`atelier`, {
            body: {
              demande: e,
              consigne: t,
            },
          })
        ).error
      )
        throw Error(`L’atelier n’a pas pu préparer le texte. Réessayez dans un instant.`);
    },
    // la facture du premier mois part par mail, avec l'IBAN
    parVirement: () => appelRpc(`ouverture_virement`, {}),
    facturePdf: async (e) => {
      let t = await appelRpc(`ma_facture`, { p_id: e });
      if (!t?.b64) throw Error(`La facture n’a pas pu s’ouvrir. Réessayez dans un instant.`);
      return { nom: t.nom, url: URL.createObjectURL(new Blob([Uint8Array.from(atob(t.b64), (e) => e.charCodeAt(0))], { type: `application/pdf` })) };
    },
    payer: async (e, t) => {
      let n = await clientSupabase.functions.invoke(`paiement`, {
        body: {
          objet: e,
          id: t,
        },
      });
      if (n.error || !n.data?.url) throw Error(`Le paiement n’a pas pu s’ouvrir. Réessayez dans un instant.`);
      location.href = n.data.url;
    },
    televerser: async (e, t, n) => {
      let r = `${e}/${t}/${Date.now()}-${n.name.replace(/[^\w.\-]+/g, `_`)}`;
      return (
        donnees(
          await clientSupabase.storage.from(`fichiers`).upload(r, n, {
            upsert: !1,
          }),
        ),
        r
      );
    },
    joindre: async (e, t, n) => {
      let r = await api.televerser(t, e, n);
      donnees(
        await clientSupabase.from(`piece_jointe`).insert({
          demande_id: e,
          organisation_id: t,
          nom: n.name,
          chemin: r,
        }),
      );
    },
    livrerVersion: async (e, t, n, r, i) => (
      donnees(
        await clientSupabase.from(`version_livrable`).insert({
          demande_id: e,
          organisation_id: t,
          numero: n,
          note: i || null,
          fichiers: r,
        }),
      ),
      appelRpc(`changer_statut`, {
        p_demande: e,
        p_action: `livrer_version`,
        p_texte: null,
      })
    ),
  };
