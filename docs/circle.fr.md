---
title: Cercles, rôles et permissions
description: "Cercles, rôles et permissions dans Fractale : visibilité, mandats, rôles ouverts, modèles, pairs, coordinateurs, gouvernance et archivage."
---

# Cercles, rôles et permissions

Les cercles, les rôles et les permissions décident qui voit quoi et qui peut modifier quoi : un [cercle](glossary.md#circle) regroupe des rôles autour d'une raison d'être, et chaque [rôle](glossary.md#role) a une autorité, **Peer** ou **Coordinator**.

--8<-- "org-tree.html"
« Nous partons d'un seul cercle pour toute l'organisation. Nous ajoutons un cercle par équipe, puis les rôles à l'intérieur, et chacun prend un rôle. »
{ .f6a-story }

## Cercles { #circles }

Un cercle est un espace qui organise des rôles, des politiques et des sous-cercles autour d'une raison d'être commune.

Sa visibilité détermine qui peut accéder à son contenu :

* **Public** : tout le monde.
* **Private** : les membres de l'organisation seulement, [invités](#guest) compris.
* **Secret** : seulement les personnes qui tiennent un rôle dans ce cercle.

La visibilité d'un cercle s'applique aussi aux rôles qui sont directement dedans.

## Rôles { #roles }

Un ***rôle*** est une responsabilité qu'une personne tient au nom de l'organisation, selon la définition d'[Holacracy](https://github.com/holacracyone){:target="_blank"}. La personne qui tient un rôle en est le [référent](glossary.md#lead-link).

Un rôle est décrit par son [mandat](glossary.md#mandate) : un nom et jusqu'à cinq rubriques (un cercle utilise les mêmes rubriques) :

1. **Raison d’être** : ce à quoi sert le rôle.
2. **Domaines** : ce que le rôle est seul à contrôler, comme des biens, des ressources ou des processus.
3. **Responsabilités** : des activités continues dont le rôle s'occupe, pour d'autres rôles ou pour sa raison d'être.
4. **Politiques** : les principes et directives qui gouvernent le rôle, y compris les délégations et limites d'autorité sur ses domaines.
5. **Règles** : des conditions concrètes qui traduisent les politiques en ce qui est autorisé, interdit ou requis, ajustables sans modifier la politique elle-même.

### Rôles ouverts { #open-roles }

Un rôle sans [référent](glossary.md#lead-link) est un **Rôle ouvert**. Retrouvez les rôles ouverts dans l'onglet **Tensions** via **Type** → **Plus de filtres** → **Rôles ouverts**, ou directement sur la carte **Vue d’ensemble**.

Pour pourvoir un rôle ouvert, un [coordinateur](#coordinator) (ou un [propriétaire](#owner)) ouvre son menu **...** et clique sur **Référent** pour inviter quelqu'un ou se lier directement.

### Modèles de rôles { #role-templates }

Les [coordinateurs](#coordinator) et les [propriétaires](#owner) peuvent définir des rôles réutilisables dans **Paramètres** → **Modèles de Rôles** (nom, couleur, courte description, autorité et mandat).

Les modèles définis dans un cercle sont automatiquement disponibles dans ce cercle et tous ses sous-cercles lors de la création d'un nouveau rôle. Voir [Paramètres de l'organisation](settings.md#templates).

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

### Matrice des droits

Ce que chacun peut faire dans un cercle, dans le mode par défaut **Coordinated** :

| Action | Invité | Pair | Coordinateur | Propriétaire |
|---|---|---|---|---|
| Créer une tension | Si autorisé[^guest] | Oui | Oui | Oui |
| Commenter une tension | Oui | Oui | Oui | Oui |
| Modifier, fermer ou rouvrir ses tensions ou celles qui lui sont assignées | Oui | Oui | Oui | Oui |
| Modifier, étiqueter, fermer ou rouvrir toute tension du cercle | Non | Non | Oui | Oui |
| Assigner des personnes à une tension | Non | Non | Oui | Oui |
| Envoyer une **Alerte** au cercle | Non | Non | Oui | Oui |
| Créer et modifier des rôles et des sous-cercles | Non | Non | Oui | Oui |
| Publier les modifications de mandat | Non | Non | Oui | Oui |
| Inviter quelqu'un sur un rôle | Non | Non | Oui | Oui |
| Créer projets, étiquettes et modèles | Non | Non | Oui | Oui |

[^guest]: Quand le paramètre d'organisation **Les invités peuvent créer des tensions** est activé, ce qui est le cas par défaut.

Voir [Que puis-je faire ?](start/what-can-i-do.md) pour les mêmes droits à l'échelle de toute l'organisation.

## Portée de l'autorité

- Si un cercle a des rôles coordinateur, seuls leurs référents et les propriétaires ont les droits de coordinateur sur lui.
- S'il n'en a aucun, ce sont les coordinateurs du cercle parent le plus proche qui en a un.

## Gouvernance { #governance }

Chaque cercle a un mode de gouvernance, choisi à la création et modifiable ensuite :

- **Coordinated**, par défaut : les rôles pair et coordinateur ont les droits décrits plus haut.
- **Agile** : chaque rôle du cercle a les droits de coordinateur dans ce cercle, sauf pour créer des projets, des étiquettes et des modèles. Utilisez-le pour donner plus de droits à une équipe sans faire de ses membres des coordinateurs.

## Archivage { #archiving }

Les cercles, les rôles et les organisations sont archivés plutôt que supprimés ; chaque changement d'état est enregistré sur la [tension de gouvernance](tension.md#governance-tensions) du cercle ou du rôle.

- **Rôles et cercles** : ouvrez le menu **...** sur la carte **Vue d’ensemble** (ou cliquez sur **Document** dans la tension de gouvernance) et choisissez **Archiver** ou **Désarchiver**. Archiver un cercle archive aussi ses sous-cercles et ses rôles (et détache leurs référents), ce qui demande les droits de coordinateur sur le cercle et sur chaque sous-cercle actif qu'il contient, ou d'être propriétaire. Par défaut, une case à cocher permet aussi de fermer toutes les tensions ouvertes rattachées au cercle ou au rôle archivé (et à ses sous-cercles). Les éléments archivés restent accessibles via **Tensions** → **Type** → **Plus de filtres** (**Rôles archivés** / **Cercles archivés**) et peuvent être désarchivés plus tard, tant que leur cercle parent est actif.
- **Organisations** : archiver l'organisation racine la masque des listes actives et d'**Explorer** sans supprimer ni archiver ses cercles internes, ses rôles, ses référents ou ses tensions. Elle apparaît dans l'onglet **Archivé** de votre profil et peut être désarchivée à tout moment.
