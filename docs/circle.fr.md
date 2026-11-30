---
title: Cercles, rôles et permissions
description: Cercles, rôles et permissions dans Fractale. Qui voit un cercle, les droits des pairs, coordinateurs, invités et propriétaires, les modes de gouvernance.
---

# Cercles, rôles et permissions

Les cercles, les rôles et les permissions décident qui voit quoi et qui peut modifier quoi : un [cercle](glossary.md#circle) regroupe des rôles autour d'une raison d'être, et chaque [rôle](glossary.md#role) a une autorité, **Peer** ou **Coordinator**.

```mermaid
graph TD
  root(("Organisation (cercle racine)")) --> ops(("Cercle Opérations"))
  root --> owner["Propriétaire"]
  ops --> coordo["Rôle coordinateur"]
  ops --> peer1["Rôle pair"]
  ops --> peer2["Rôle pair"]
  root --> guest["Invité, sans rôle"]
```

## Cercles { #circles }

Un cercle est un espace qui organise des rôles, des politiques et des sous-cercles autour d'une raison d'être commune.

Sa visibilité détermine qui peut accéder à son contenu :

* **Public** : tout le monde.
* **Private** : les membres de l'organisation seulement, [invités](#guest) compris.
* **Secret** : seulement les personnes qui tiennent un rôle dans ce cercle.

La visibilité d'un cercle s'applique aussi aux rôles qui sont directement dedans.

## Rôles { #roles }

Un ***rôle*** est une responsabilité qu'une personne tient au nom de l'organisation, selon la définition d'[Holacracy](https://github.com/holacracyone){:target="_blank"}. La personne qui tient un rôle en est le ***référent***.

Un rôle est décrit par son [mandat](glossary.md#mandate) : un nom et un ou plusieurs des éléments suivants :

1. une ***raison d'être*** : ce à quoi sert le rôle.
2. des ***domaines*** : ce que le rôle est seul à contrôler, comme des ressources ou des processus.
3. des ***responsabilités*** : des activités continues dont le rôle s'occupe, pour d'autres rôles ou pour sa raison d'être.

Un rôle peut aussi porter des ***politiques*** : des règles, ou des délégations et des limites d'autorité, qui s'appliquent à ce rôle.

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

Un rôle **Peer** peut créer des tensions et des commentaires, modifier, fermer et rouvrir ses propres tensions ou celles qui lui sont assignées, et proposer des modifications de mandat.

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
