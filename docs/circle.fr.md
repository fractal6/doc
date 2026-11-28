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

Changer la visibilité d'un cercle la change aussi pour les rôles qui sont directement dedans.

## Rôles { #roles }

Selon la définition d'[Holacracy](https://github.com/holacracyone){:target="_blank"}, un ***rôle*** est une construction organisationnelle qu'une personne peut tenir et animer au nom de l'organisation. La personne qui tient un rôle en est le ***référent***.

La définition d'un rôle, son [mandat](glossary.md#mandate), comporte un nom descriptif et un ou plusieurs des éléments suivants :

1. une ***raison d'être*** : une capacité, un potentiel ou un but que le rôle poursuit ou exprime.
2. un ou plusieurs ***domaines*** : des ressources, des processus ou d'autres éléments que le rôle peut contrôler et réguler en exclusivité, comme sa propriété, au service de sa raison d'être.
3. une ou plusieurs ***responsabilités*** : des activités continues que le rôle gère et accomplit au service d'autres rôles ou de sa raison d'être.

Un rôle peut aussi porter des ***politiques*** : des délégations ou des limites d'autorité, ou des règles particulières qui s'appliquent à ce rôle.

## Adhésion

Votre adhésion à une organisation détermine vos droits d'accès et les ressources que vous pouvez atteindre. Elle prend l'une des formes suivantes.

#### Invité { #guest }

Une personne qui a rejoint l'organisation, par une invitation ou une demande d'adhésion, mais qui ne tient aucun rôle. Un invité peut lire les cercles publics et privés, commenter les tensions et, si l'organisation le permet, créer des tensions. Voir [Invitations et adhésion](invitations.md).

#### Membre { #member }

Une personne qui tient au moins un rôle. Ses droits viennent de l'[autorité](#authority) des rôles qu'elle tient. Quitter son dernier rôle fait redevenir un membre invité.

#### Propriétaire { #owner }

La personne qui a créé l'organisation en est le propriétaire. Un propriétaire a les droits de coordinateur dans tous les cercles, quels que soient les rôles qu'il tient. Une organisation peut avoir plusieurs propriétaires, et elle en garde toujours au moins un.

## Autorité { #authority }

En plus de son adhésion, une personne peut tenir un ou plusieurs rôles. Chaque rôle a un niveau d'autorité qui fixe ce que son référent peut faire dans le cercle où le rôle est défini.

#### Pair { #peer }

Un rôle **Peer** a les droits suivants dans son cercle :

* créer des tensions et des commentaires.
* modifier, fermer et rouvrir ses propres tensions, ou celles qui lui sont assignées.
* proposer des modifications de mandat.

#### Coordinateur { #coordinator }

Un rôle **Coordinator** a les droits d'un pair, plus les droits suivants dans son cercle :

* inviter des personnes sur les rôles du cercle.
* modifier, étiqueter, fermer et rouvrir toute tension adressée au cercle.
* assigner des personnes aux tensions et déplacer les tensions.
* créer des rôles et des sous-cercles.
* modifier les propriétés des cercles et des rôles : mandat, autorité, visibilité et mode de gouvernance.
* publier les modifications de mandat.
* créer des projets, des étiquettes et des modèles.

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

L'autorité donnée par un rôle s'applique dans les cercles comme suit :

- Si un cercle a un ou plusieurs rôles coordinateur, seuls leurs référents, et les propriétaires, ont les droits de coordinateur sur ce cercle.
- Si un cercle n'a pas de rôle coordinateur, ce sont les coordinateurs du cercle parent le plus proche qui en a un qui ont autorité sur lui.

## Gouvernance { #governance }

Chaque cercle a un mode de gouvernance :

- **Coordinated** : les rôles coordinateur détiennent l'autorité de gouvernance.
- **Agile** : tous les rôles ont la même autorité de gouvernance.

**Coordinated** est le mode par défaut à la création d'un cercle ; il peut être changé à la création ou plus tard. Il applique la différence entre pair et coordinateur décrite plus haut.

**Agile** donne à chaque rôle du cercle les droits de coordinateur dans ce cercle. C'est utile pour donner des droits étendus aux membres d'un cercle sans en faire des coordinateurs de l'organisation. Créer des projets, des étiquettes et des modèles demande toujours un rôle coordinateur.
