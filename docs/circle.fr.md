---
title: Cercles, rôles et permissions
description: "Les cercles, rôles et permissions de Fractale fixent qui voit quoi et qui modifie quoi : visibilité, mandats, pairs, coordinateurs, modes de gouvernance."
---

# Cercles, rôles et permissions

Les cercles, les rôles et les permissions décident qui voit quoi et qui peut modifier quoi : un [cercle](glossary.md#circle) regroupe des rôles autour d'une raison d'être, et chaque [rôle](glossary.md#role) a une autorité, **Peer** ou **Coordinator**.

--8<-- "org-tree.html"
« Nous partons d'un seul cercle pour toute l'organisation. Nous ajoutons un cercle par équipe, puis les rôles à l'intérieur, et chacun prend un rôle. »
{ .f6a-story }

## Cercles { #circles }

Un cercle est un espace qui organise des rôles, des politiques et des sous-cercles autour d'une raison d'être commune. Cette raison d'être s'inscrit dans son [mandat](#mandate).

Un cercle et tous ses sous-cercles forment une [branche](glossary.md#branch). Certaines choses s'appliquent à toute une branche : une [**Alerte**](tension.md#types), l'[archivage](#archiving), ainsi que les [étiquettes et modèles](settings.md#templates) partagés avec les sous-cercles.

Sa visibilité détermine qui peut accéder à son contenu :

* **Public** : tout le monde.
* **Private** : les membres de l'organisation seulement, [invités](#guest) compris.
* **Secret** : seulement les personnes qui tiennent un rôle dans ce cercle.

La visibilité d'un cercle s'applique aussi aux rôles qui sont directement dedans, mais pas à ses sous-cercles : chaque cercle a sa propre visibilité.

## Rôles { #roles }

Un ***rôle*** est une responsabilité qu'une personne tient au nom de l'organisation, selon la définition d'[Holacracy](https://github.com/holacracyone){:target="_blank"}. La personne qui tient un rôle en est le [référent](glossary.md#lead-link).

Ce qu'un rôle fait s'inscrit dans son [mandat](#mandate).

### Rôles ouverts { #open-roles }

Un rôle sans [référent](glossary.md#lead-link) est un **Rôle ouvert**. Retrouvez les rôles ouverts dans l'onglet **Tensions** via **Type** → **Plus de filtres** → **Rôles ouverts**, ou sur la carte **Vue d’ensemble**.

Pour pourvoir un rôle ouvert, un [coordinateur](#coordinator) (ou un [propriétaire](#owner)) ouvre son menu **...** et clique sur **Référent** pour inviter quelqu'un ou se lier directement.

### Modèles de rôles { #role-templates }

Les [coordinateurs](#coordinator) et les [propriétaires](#owner) peuvent définir des rôles réutilisables dans **Paramètres** → **Modèles de Rôles** (nom, couleur, courte description, autorité et [mandat](#mandate)).

Les modèles définis dans un cercle sont disponibles dans ce cercle et tous ses sous-cercles quand vous créez un rôle. Voir [Paramètres de l'organisation](settings.md#templates).

## Mandat { #mandate }

Le mandat est la page de présentation d'un cercle ou d'un rôle, son « README » : ce qu'un nouveau venu lit pour savoir à quoi il sert et ce qu'il peut en attendre.

Une phrase suffit pour commencer : la **Raison d’être**. Les autres rubriques sont facultatives ; ajoutez-en une (**Ajouter des responsabilités**, **Ajouter des domaines**…) quand la même question revient souvent.

| Rubrique | La question à laquelle elle répond |
|---|---|
| **Raison d’être** | À quoi sert ce cercle ou ce rôle ? |
| **Responsabilités** | Que peut-on en attendre, de façon continue ? |
| **Domaines** | Qu'est-ce qu'il est seul à contrôler, et pour quoi faut-il lui demander d'abord ? |
| **Politiques** | Quels principes le guident, et comment les autres peuvent-ils utiliser ses domaines ? |
| **Règles** | Concrètement, qu'est-ce qui est autorisé, interdit ou requis ? |

Ces rubriques rendent l'organisation lisible : chacun trouve la réponse au même endroit, sans demander autour de soi. Et le mandat appartient au groupe : un membre [propose une modification](tension.md#governance-tensions), un coordinateur la publie, et chaque révision reste consultable.

Pour lire un mandat, cliquez sur le cercle ou le rôle dans la carte **Vue d’ensemble**. Votre organisation peut lui donner un autre nom (*Charte*, *Readme*…) : voir [Terminologie](settings.md#terminology).

## Adhésion

Votre adhésion détermine ce à quoi vous avez accès dans une organisation. Elle prend l'une des formes suivantes.

#### Invité { #guest }

Une personne qui a rejoint l'organisation mais qui ne tient aucun rôle. Un invité peut lire les cercles publics et privés, commenter les tensions et, si l'organisation le permet, créer des tensions. Voir [Invitations et adhésion](invitations.md).

#### Membre { #member }

Une personne qui tient au moins un rôle. Ses droits viennent de l'[autorité](#authority) des rôles qu'elle tient. Un membre qui quitte son dernier rôle redevient invité.

#### Propriétaire { #owner }

La personne qui a créé l'organisation en est le propriétaire. Un propriétaire a les droits de coordinateur dans tous les cercles, quels que soient les rôles qu'il tient, mais n'est [notifié](notifications.md) que comme un coordinateur du cercle racine. Une organisation peut avoir plusieurs propriétaires, et elle en garde toujours au moins un.

## Autorité { #authority }

Chaque rôle a une autorité, **Peer** ou **Coordinator**, qui fixe ce que son référent peut faire dans le cercle du rôle.

#### Pair { #peer }

Un rôle **Peer** peut créer des tensions et des commentaires, modifier, fermer et rouvrir ses propres tensions ou celles qui lui sont assignées, et [proposer des modifications de mandat](tension.md#governance-tensions).

#### Coordinateur { #coordinator }

Un rôle **Coordinator** a les droits d'un pair et gère son cercle :

* toute tension adressée au cercle : la modifier, l'étiqueter, l'assigner, la déplacer, la fermer et la rouvrir.
* les rôles et les sous-cercles : les créer, modifier leur mandat, leur autorité, leur visibilité et leur mode de gouvernance, et publier les modifications de mandat.
* les invitations sur les rôles du cercle.
* les projets, les étiquettes et les modèles.

Inviter quelqu'un dans l'organisation elle-même demande les droits de coordinateur sur le cercle racine, ou d'être propriétaire. Voir [Invitations et adhésion](invitations.md).

### Matrice des droits { #rights-matrix }

Ce que chacun peut faire, dans le mode par défaut **Coordinated**. Un visiteur ne fait pas partie de l'organisation, et la colonne Pair correspond à un [membre](#member) qui ne tient que des rôles de pair.

| Action | Visiteur | Invité | Pair | Coordinateur | Propriétaire |
|---|---|---|---|---|---|
| Voir les cercles publics et leurs tensions | Oui | Oui | Oui | Oui | Oui |
| Voir les cercles privés | Non | Oui | Oui | Oui | Oui |
| Créer une tension | Non | Si autorisé[^guest] | Oui | Oui | Oui |
| Commenter une tension | Non | Oui | Oui | Oui | Oui |
| Modifier, étiqueter, fermer ou rouvrir une tension | Non | Les siennes ou assignées | Les siennes ou assignées | Dans son cercle | Oui |
| Assigner des personnes à une tension | Non | Non | Non | Dans son cercle | Oui |
| Envoyer une **Alerte** | Non | Non | Non | Dans son cercle | Oui |
| Envoyer une **Annonce** | Non | Non | Non | Du cercle racine | Oui |
| Créer et modifier des rôles et des sous-cercles | Non | Non | Non | Dans son cercle | Oui |
| Publier les modifications de mandat | Non | Non | Non | Dans son cercle | Oui |
| Inviter quelqu'un sur un rôle | Non | Non | Non | Dans son cercle | Oui |
| Inviter quelqu'un dans l'organisation | Non | Non | Non | Du cercle racine | Oui |
| Créer projets, étiquettes et modèles | Non | Non | Non | Dans son cercle | Oui |
| Modifier un tableau de projet | Non | Si autorisé[^project] | Si autorisé[^project] | Dans les cercles liés[^linked] | Oui |
| Demander à rejoindre | Si autorisé[^join] | - | - | - | - |

[^guest]: Quand le paramètre d'organisation **Les invités peuvent créer des tensions** est activé, ce qui est le cas par défaut.
[^project]: Les collaborateurs du projet le peuvent toujours ; sinon, les paramètres du projet décident. Voir [Projets et tableaux](projects.md).
[^linked]: Les cercles auxquels le projet est lié : un projet peut être partagé entre plusieurs cercles.
[^join]: Dans les organisations publiques où **Les utilisateurs peuvent rejoindre cette organisation** est activé ; un coordinateur valide la demande. Voir [Invitations et adhésion](invitations.md).

///Footnotes Go Here///

« Dans son cercle » va aussi loin que la [portée de l'autorité](#scope) ci-dessous, et le mode [Agile](#governance) l'élargit. Pour un résumé par statut, voir [Qui peut faire quoi](start/what-can-i-do.md).

## Portée de l'autorité { #scope }

- Si un cercle a des rôles coordinateur, seuls leurs référents et les propriétaires ont les droits de coordinateur sur lui.
- S'il n'en a aucun, ce sont les coordinateurs du cercle parent le plus proche qui en a un.

## Gouvernance { #governance }

Chaque cercle a un mode de gouvernance, choisi à la création et modifiable ensuite :

- **Coordinated**, par défaut : les rôles pair et coordinateur ont les droits décrits plus haut.
- **Agile** : chaque rôle du cercle a les droits de coordinateur dans ce cercle, sauf pour créer des projets, des étiquettes et des modèles. Utilisez-le pour donner plus de droits à une équipe sans faire de ses membres des coordinateurs.

## Archivage { #archiving }

Vous archivez les cercles, les rôles et les organisations au lieu de les supprimer ; Fractale enregistre chaque changement d'état sur la [tension de gouvernance](tension.md#governance-tensions) du cercle ou du rôle.

- **Rôles et cercles** : ouvrez le menu **...** sur la carte **Vue d’ensemble** (ou cliquez sur **Document** dans la tension de gouvernance) et choisissez **Archiver** ou **Désarchiver**. Archiver un cercle archive aussi ses sous-cercles et ses rôles (et détache leurs référents), ce qui demande les droits de coordinateur sur le cercle et sur chaque sous-cercle actif qu'il contient, ou d'être propriétaire. Par défaut, une case à cocher permet aussi de fermer toutes les tensions ouvertes rattachées au cercle ou au rôle archivé (et à ses sous-cercles). Les éléments archivés restent accessibles via **Tensions** → **Type** → **Plus de filtres** (**Rôles archivés** / **Cercles archivés**) et peuvent être désarchivés plus tard, tant que leur cercle parent est actif.
- **Organisations** : archiver l'organisation racine la masque des listes actives et d'**Explorer** sans supprimer ni archiver ses cercles internes, ses rôles, ses référents ou ses tensions. Elle apparaît dans l'onglet **Archivé** de votre profil et peut être désarchivée à tout moment.
