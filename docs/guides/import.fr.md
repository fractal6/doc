---
title: Importer une organisation depuis HolaSpirit
description: Importez vos cercles, rôles, mandats et politiques depuis un tableur HolaSpirit (.xlsx ou .csv) vers Fractale, puis invitez votre équipe.
---

# Importer une organisation depuis HolaSpirit

<div class="f6n-hero f6n-orange">
--8<-- "g-import.html"
</div>

Transférez une structure HolaSpirit existante dans Fractale en une étape à partir de son export tableur : vos [cercles](../glossary.md#circle), [rôles](../glossary.md#role), [mandats](../glossary.md#mandate) et politiques sont recréés automatiquement.

## Avant de commencer { #before-you-start }

Exportez la gouvernance de votre organisation depuis HolaSpirit au format tableur. Fractale accepte les fichiers `.xlsx` et `.csv` jusqu'à **10 Mo** et **10 000 lignes** par feuille.

| Format | Contenu | Remarques |
|---|---|---|
| `.xlsx` (recommandé) | Feuilles `Circles & Roles` et `Policies` dans un même fichier | Importe ensemble les cercles, rôles, mandats et politiques |
| `.csv` | Une seule feuille, nommée d'après le fichier | Gardez le nom de fichier `Circles & Roles.csv` ; les politiques ne sont pas incluses dans un seul CSV |

## Étape par étape { #step-by-step }

1. Ouvrez le menu sous votre nom d'utilisateur, en haut à droite, et cliquez sur **Nouvelle Organisation**.
2. Sous **Visibilité de l’organisation**, choisissez **Public** ou **Private**. Tous les cercles et rôles importés reçoivent cette visibilité.
3. Au-dessus du formulaire de création, cliquez sur **Importer une organisation** puis choisissez **Importer depuis HolaSpirit (tableur)**.
4. Saisissez le **Nom** de l'organisation. Le champ **A propos** est facultatif : si vous le remplissez, il remplace la raison d'être du cercle racine issue du fichier ; laissez-le vide pour conserver celle de l'export.
5. Cliquez ou déposez votre fichier `.xlsx` ou `.csv` dans **Cliquez ou déposez un fichier ici**, puis cliquez sur **Importer**.
6. Patientez quelques secondes pendant que Fractale construit la carte. Une fois terminé, votre nouvelle organisation s'ouvre dans l'onglet **Vue d’ensemble**, avec vous comme [propriétaire](../glossary.md#owner).

## Ce qui est importé { #what-is-imported }

| Dans HolaSpirit | Dans Fractale |
|---|---|
| Cercles et sous-cercles imbriqués | Cercles imbriqués en mode de [gouvernance](../glossary.md#governance) **Coordinated**, avec la visibilité choisie |
| Rôles | Rôles ouverts dans leur cercle |
| Raison d'être, Domaines, Redevabilités, Stratégie, Règles | Le mandat du cercle ou du rôle (le HTML est converti en Markdown ; la Stratégie est ajoutée à la suite de la Raison d'être) |
| Feuille `Policies` (`.xlsx`) | Politiques ajoutées au mandat du cercle ou du rôle correspondant |
| Rôles Premier lien, Coordinateur ou Facilitateur | [Autorité](../circle.md#coordinator) **Coordinator** (quand le nom du rôle contient *lead*, *leader*, *1er lien*, *premier lien*, *facilitateur* / *facilitatrice*, ou est *coordinateur* / *coordinatrice*) ; tous les autres rôles deviennent **Peer** |
| Rôles marqués `Template = TRUE` ou répétés à l'identique dans plusieurs cercles | **Modèles de Rôles** au niveau de l'organisation, liés à ces rôles |

Ce qui n'est **pas** importé :

- **Membres et affectations aux rôles** : seul votre compte est ajouté, en tant que propriétaire. Tous les rôles importés démarrent ouverts pour vous laisser inviter votre équipe à votre rythme.
- **Tensions, réunions et projets** : seule la structure de gouvernance (cercles, rôles, mandats et politiques) est importée.

## Vous utilisez un autre outil { #other-formats }

Vous migrez depuis une autre plateforme ou un fichier personnalisé ? Ouvrez le menu **Importer une organisation** sur la page de création et cliquez sur **J’ai un autre format**. Une demande pré-remplie s'ouvre vers l'équipe Fractale afin de vous aider à importer vos données.

## Après l'import { #next-steps }

1. **Vérifiez la carte** : parcourez vos cercles et mandats dans l'onglet **Vue d’ensemble** et ajustez la visibilité ou le mode de gouvernance d'un cercle si besoin. Voir [Cercles, rôles et permissions](../circle.md).
2. **Invitez votre équipe** : invitez vos membres dans l'organisation et proposez-leur leurs rôles ouverts. Voir [Invitations et adhésion](../invitations.md).
3. **Adaptez le vocabulaire (facultatif)** : si votre équipe préfère d'autres mots que *Tension* ou *Mandat*, renommez-les dans **Paramètres**. Voir [Terminologie](../settings.md#terminology).
