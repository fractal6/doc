---
title: "Ce que vous pouvez faire dans Fractale : objectif et statut"
description: Que puis-je faire dans une organisation Fractale ? Par où commencer selon votre objectif, et les droits d'un visiteur, invité, membre ou coordinateur.
---

# Ce que vous pouvez faire dans une organisation

Trouvez par où commencer selon votre objectif, puis vérifiez ce que votre statut dans l'organisation vous permet.

## Par objectif

| Je veux… | Où et comment | En savoir plus |
|---|---|---|
| Suivre une tâche, un problème ou une question | Bouton **+** : ouvrez une [tension](../glossary.md#tension) | [Tensions](../tension.md) |
| Piloter un projet sur un tableau kanban | Onglet **Projets** | [Piloter un projet avec un tableau](../guides/project-board.md) |
| Organiser mes propres idées et projets | Une organisation privée | [Solo, idées et projets](../guides/solo.md) |
| Faire entrer des personnes | Onglet **Membres**, **Inviter des personnes** | [Invitations et adhésion](../invitations.md) |
| Recevoir moins de notifications | Se désabonner d'une tension, ne plus suivre une organisation | [Notifications et email](../notifications.md) |
| Cartographier mes équipes et qui fait quoi | Onglet **Vue d’ensemble**, bouton **+** | [Concevoir la structure de votre organisation](../guides/organisation-layout.md) |
| Décider qui voit un cercle | Visibilité du cercle | [Cercles, rôles et permissions](../circle.md) |
| Décider qui peut modifier un cercle | Autorité du rôle et mode de gouvernance du cercle | [Autorité](../circle.md#authority) |
| Personnaliser la terminologie ou les paramètres | Onglet **Paramètres** | [Paramètres de l'organisation](../settings.md) |
| Migrer une organisation existante depuis HolaSpirit | **Nouvelle Organisation**, **Importer une organisation** | [Importer une organisation](../guides/import.md) |

## Par statut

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

[^guest]: Si le paramètre d'organisation **Les invités peuvent créer des tensions** est activé (par défaut).
[^project]: Les collaborateurs du projet le peuvent toujours ; sinon, les paramètres du projet décident.
[^join]: Dans les organisations publiques où **Les utilisateurs peuvent rejoindre cette organisation** est activé ; un coordinateur valide la demande. Voir [Invitations et adhésion](../invitations.md).

!!! note "Portée d'un coordinateur"
    « Dans son cercle » couvre aussi les sous-cercles qui n'ont pas de rôle de coordinateur propre. Un cercle secret n'est visible que par les personnes qui y tiennent un rôle.

!!! tip "Cercles agiles"
    Dans un cercle **Agile**, chaque personne qui y tient un rôle a les droits d'un coordinateur, sauf pour les projets, les étiquettes et les modèles. Voir [Cercles, rôles et permissions](../circle.md).
