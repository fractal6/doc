---
title: Projets et tableaux kanban
description: "Projets et tableaux kanban dans Fractale : colonnes, cartes faites de tensions ou de drafts, modèles, collaborateurs, droits de modification et clôture."
---

# Projets et tableaux kanban

Les projets et les tableaux kanban permettent à un cercle de suivre son travail : un projet est un tableau de colonnes dont les cartes sont des [tensions](glossary.md#tension) ou des drafts.

--8<-- "board.html"
Un tableau : les cartes passent de À faire à En cours puis à Terminé, et un draft devient une tension.

Pour un exemple pas à pas, voir [Piloter un projet avec un tableau](guides/project-board.md).

## Projets

Un projet appartient au cercle où il a été créé et apparaît dans l'onglet **Projets** de ce cercle, sous **Ouvert** ou **Fermé**. L'onglet liste aussi les **Projets des sous-cercles**.

Un projet a un **Nom** (100 caractères au plus), une **Description** facultative (280 caractères au plus), une disposition de colonnes, des **Collaborateurs** et des **Permissions**. Toute personne qui voit le cercle voit ses projets ; les collaborateurs les voient toujours.

Créer un projet demande les droits de coordinateur sur le cercle, ou d'être [propriétaire](circle.md#owner) : dans l'onglet **Projets**, cliquez sur **Nouveau projet**. Depuis le menu du projet (**...**) dans la liste, les mêmes personnes peuvent l'**Editer**, le **Déplacer** vers un autre cercle, le **Fermer** ou le **Réouvrir**.

## Colonnes

Les colonnes sont du texte libre : chacune a un nom, une description et une couleur. Sur le tableau, la case **Add column** (libellé en anglais), après la dernière colonne, en ajoute une, et le menu de la colonne (**...**) propose **Editer**, **Ajouter des tensions ici**, **Sélectionner toutes les cartes**, **Supprimer la colonne** et **Retirer les éléments de cette colonne**. Faites glisser l'en-tête d'une colonne pour réordonner les colonnes.

Les tensions ajoutées avec **Ajouter des tensions au projet** arrivent dans une colonne **Triage** au début du tableau. Cette colonne n'a pas de menu, ne peut pas être déplacée, et reste masquée tant qu'elle est vide.

## Cartes

Une carte est de l'un de ces deux types :

- **Une tension** : la carte ouvre la tension, avec ses commentaires, ses étiquettes et ses assignés. Une tension peut figurer dans plusieurs projets.
- **Un draft** : un titre et un message facultatif, sans fil de discussion. Créez-en un avec le **+** de l'en-tête d'une colonne ; la première ligne est le titre. Quand il lui faut un fil, ouvrez son menu et choisissez **Convertir le draft en tension**, ou **Supprimer le draft**.

Pour ajouter des tensions existantes, cliquez sur **Ajouter des tensions au projet** sur le tableau, ou sur **Ajouter des tensions ici** dans le menu d'une colonne. Depuis la page d'une tension, la section **Projets** ajoute la tension à un projet.

Faites glisser une carte pour la déplacer. Cliquez sur une carte pour la sélectionner, **Ctrl**+clic (**Cmd**+clic sous macOS) pour en sélectionner d'autres, ou utilisez **Sélectionner toutes les cartes** dans le menu d'une colonne ; faire glisser une carte sélectionnée déplace toute la sélection. L'ajout d'une tension à un projet et le déplacement de sa carte apparaissent dans l'historique de la tension.

## Modèles

Un nouveau projet démarre avec la disposition **Kanban simple** : **À faire**, **En cours** et **Terminé**. Le même menu liste les modèles de projet disponibles dans le cercle et **Créer un nouveau modèle de projet**.

Les modèles de projet se gèrent dans l'onglet **Paramètres**, sous **Modèles de Projets**. Un modèle défini dans un cercle avec l'option **Récursif** activée est aussi disponible dans ses sous-cercles. Créer et modifier des modèles demande les droits de coordinateur sur ce cercle.

## Qui peut modifier un tableau

Modifier le tableau, c'est ajouter, déplacer et retirer des colonnes, des cartes et des drafts. Ces personnes peuvent le faire :

| Qui | Quand |
|---|---|
| Les coordinateurs du cercle du projet, et les propriétaires | Toujours |
| Les **Collaborateurs** | Toujours ; ajoutez-les dans le formulaire du projet ou dans **Paramètres du projet** |
| Les membres qui tiennent un rôle | **Autoriser les pairs à modifier** est coché |
| Les [invités](circle.md#guest) | **Autoriser les invités à modifier** est coché ; le cocher coche aussi **Autoriser les pairs à modifier** |

Les deux options sont décochées par défaut. Modifiez-les dans le formulaire du projet, ou dans la section **Permissions** des **Paramètres du projet**, ouverts depuis la barre d'outils du tableau.

!!! note
    Les collaborateurs et les deux options n'ouvrent que le tableau. Renommer, déplacer, fermer le projet et changer ses paramètres demandent toujours les droits de coordinateur sur son cercle.
