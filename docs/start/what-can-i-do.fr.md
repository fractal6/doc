---
title: "Que puis-je faire ? Droits par objectif et par statut"
description: Que puis-je faire dans une organisation Fractale ? Par où commencer selon votre objectif, et les droits d'un visiteur, invité, membre ou coordinateur.
---

# Que puis-je faire ?

Que puis-je faire dans une organisation ? Cela dépend de votre objectif et de votre statut ; les deux tableaux ci-dessous répondent à chacun.

## Par objectif

| Je veux… | Où et comment | En savoir plus |
|---|---|---|
| Cartographier mes équipes et qui fait quoi | Onglet **Vue d’ensemble**, bouton **+** : ajoutez des cercles et des rôles | [Concevoir la structure de votre organisation](../guides/organisation-layout.md) |
| Suivre une tâche, un problème ou une question | Bouton **+** : ouvrez une [tension](../glossary.md#tension) | [Tensions](../tension.md) |
| Piloter un projet sur un tableau kanban | Onglet **Projets** | [Piloter un projet avec un tableau](../guides/project-board.md) |
| Faire entrer des personnes | Onglet **Membres**, **Inviter des personnes** | [Invitations et adhésion](../invitations.md) |
| Décider qui voit un cercle | Visibilité du cercle : **Public**, **Private** ou **Secret** | [Cercles, rôles et permissions](../circle.md) |
| Décider qui peut modifier un cercle | Autorité du rôle (pair ou coordinateur) et mode de gouvernance du cercle | [Autorité](../circle.md#authority) |
| Recevoir moins de notifications | Se désabonner d'une tension, ne plus suivre une organisation | [Notifications et email](../notifications.md) |
| Organiser mes propres idées et projets | Une organisation privée, rien qu'à vous | [Solo, idées et projets](../guides/solo.md) |

## Par statut

Votre statut dans une organisation est l'un des suivants ; le [glossaire](../glossary.md) définit chaque terme.

- **Visiteur** : ne fait pas partie de l'organisation.
- **[Invité](../glossary.md#guest)** : a été invité, sans rôle.
- **[Membre](../glossary.md#member)** : tient au moins un rôle ; le tableau suppose un rôle de [pair](../glossary.md#peer).
- **[Coordinateur](../glossary.md#coordinator)** : tient un rôle de coordinateur dans un cercle.
- **[Propriétaire](../glossary.md#owner)** : a créé l'organisation ou en a été nommé propriétaire.

| Action | Visiteur | Invité | Membre | Coordinateur | Propriétaire |
|---|---|---|---|---|---|
| Voir les cercles publics et leurs tensions | Oui | Oui | Oui | Oui | Oui |
| Voir les cercles privés | Non | Oui | Oui | Oui | Oui |
| Créer une tension | Non | Si autorisé[^guest] | Oui | Oui | Oui |
| Commenter une tension | Non | Oui | Oui | Oui | Oui |
| Modifier, étiqueter, fermer ou rouvrir une tension | Non | Les siennes ou assignées | Les siennes ou assignées | Dans son cercle | Oui |
| Assigner des personnes à une tension | Non | Non | Non | Dans son cercle | Oui |
| Créer et modifier cercles, rôles et mandats | Non | Non | Non | Dans son cercle | Oui |
| Inviter quelqu'un dans l'organisation | Non | Non | Non | Dans le cercle racine | Oui |
| Inviter quelqu'un sur un rôle | Non | Non | Non | Dans son cercle | Oui |
| Créer projets, étiquettes et modèles | Non | Non | Non | Dans son cercle | Oui |
| Modifier un tableau de projet | Non | Si autorisé[^project] | Si autorisé[^project] | Dans les cercles liés | Oui |
| Demander à rejoindre | Si autorisé[^join] | - | - | - | - |

[^guest]: Quand le paramètre d'organisation **Les invités peuvent créer des tensions** est activé, ce qui est le cas par défaut.
[^project]: Les collaborateurs du projet peuvent toujours le modifier. Sinon, les paramètres du projet décident si les membres, puis les invités, peuvent le modifier.
[^join]: Seulement dans les organisations publiques où **Les utilisateurs peuvent rejoindre cette organisation** est activé ; un coordinateur valide la demande. Voir [Invitations et adhésion](../invitations.md).

!!! note "Portée d'un coordinateur"
    « Dans son cercle » couvre aussi les sous-cercles qui n'ont pas de rôle de coordinateur propre. Un cercle secret n'est visible que par les personnes qui y tiennent un rôle.

!!! tip "Cercles agiles"
    Dans un cercle dont le mode de gouvernance est **Agile**, chaque personne qui tient un rôle dans ce cercle y a les droits d'un coordinateur, sauf pour les projets, les étiquettes et les modèles. Voir [Cercles, rôles et permissions](../circle.md).
