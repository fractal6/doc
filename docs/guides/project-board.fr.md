---
title: Tableau kanban pour projets d'équipe
description: "Pilotez vos projets d'équipe sur un tableau kanban avec Fractale : projet dans un cercle, colonnes, drafts convertis en tensions, assignés et étiquettes."
---

# Tableau kanban pour projets d'équipe

Dans Fractale, un projet est un tableau kanban pour projets d'équipe : des colonnes de cartes, où chaque carte est un fil de discussion, appelé [tension](../glossary.md#tension), ou un draft rapide.

--8<-- "board.html"
Un tableau : les cartes passent de À faire à En cours puis à Terminé, et un draft devient une tension.

## Le scénario

Atelier Nova est une petite agence web. Son cercle **Web** compte trois rôles : Sam est [coordinateur](../glossary.md#coordinator), Inès et Tom sont [pairs](../glossary.md#peer). Jo, rédactrice indépendante, est [invitée](../glossary.md#guest). L'équipe mène le projet **Refonte du site** sur un seul tableau, avec une colonne **Relecture** ajoutée aux colonnes par défaut.

```mermaid
graph LR
  web(("Cercle Web")) --> project["Refonte du site"]
  project --> todo["À faire"]
  todo --> doing["En cours"]
  doing --> review["Relecture"]
  review --> done["Terminé"]
```

## Mener le projet

1. **Créez-le dans un cercle.** Cliquez sur le cercle **Web** de la carte, ouvrez l'onglet **Projets** et cliquez sur **Nouveau projet**. Créer un projet demande les droits de coordinateur sur ce cercle, ou d'être propriétaire. Donnez-lui un **Nom** et une **Description**.
2. **Choisissez les colonnes.** Sous **Colonnes**, la valeur par défaut est **Kanban simple** (**À faire**, **En cours**, **Terminé**). Le même menu liste les modèles de projet du cercle et de ses cercles parents, ainsi que **Créer un nouveau modèle de projet**. Renommez, réordonnez ou supprimez des colonnes, ajoutez **Relecture** avec **Ajouter une colone**, puis cliquez sur **Créer**.
3. **Ajoutez des tensions comme cartes.** Sur le tableau, cliquez sur **Ajouter des tensions au projet**, ou utilisez **Ajouter des tensions ici** dans le menu d'une colonne, et choisissez des tensions existantes.
4. **Notez des drafts.** Cliquez sur **+** dans l'en-tête d'une colonne et tapez : la première ligne est le titre, **Maj+Entrée** commence le message, **Entrée** enregistre. Un draft est une carte sans fil de discussion. Quand il lui en faut un, ouvrez son menu (**...**) et choisissez **Convertir le draft en tension**.
5. **Assignez et étiquetez.** Cliquez sur le titre d'une carte pour l'ouvrir dans un panneau latéral, puis renseignez ses **Assignés** et ses **Etiquettes**, commentez ou cliquez sur **S’abonner**. Pour retrouver des cartes, utilisez la barre **Tapez pour filter** et ses filtres par étiquette et par assigné.
6. **Sélectionnez plusieurs cartes et faites-les glisser.** Cliquez sur une carte pour la sélectionner, **Ctrl**+clic (**Cmd**+clic sous macOS) pour en ajouter, ou utilisez **Sélectionner toutes les cartes** dans le menu d'une colonne. Faire glisser une carte sélectionnée déplace toute la sélection. Les colonnes aussi se déplacent par glisser-déposer.
7. **Fermez le projet.** Dans l'onglet **Projets**, ouvrez le menu du projet (**...**) et cliquez sur **Fermer**. Les projets fermés sont listés sous **Fermé**, où **Réouvrir** les fait revenir.

Le détail des colonnes, des cartes et des modèles est dans [Projets et tableaux](../projects.md).

## Qui peut modifier le tableau

Ces personnes peuvent modifier le tableau :

| Qui | Comment elles obtiennent l'accès |
|---|---|
| Les coordinateurs des cercles liés, et le [propriétaire](../glossary.md#owner) | Toujours |
| Les **Collaborateurs** | Ajoutés par leur nom dans le formulaire du projet ou les **Paramètres du projet** |
| Les membres qui tiennent un rôle | **Autoriser les pairs à modifier** est coché |
| Les [invités](../glossary.md#guest) | **Autoriser les invités à modifier** est coché ; cela coche aussi **Autoriser les pairs à modifier** |

Les deux cases sont décochées par défaut. Modifiez-les dans le formulaire du projet, ou dans les **Paramètres du projet**, depuis l'icône de menu de la barre d'outils du tableau.

## Recette de réglages

| Réglage | Où | Valeur |
|---|---|---|
| Cercle | Onglet **Vue d’ensemble** | **Web**, gouvernance **Coordinated** |
| Colonnes | Formulaire **Nouveau projet** | **Kanban simple** plus **Relecture** |
| Collaborateurs | Formulaire **Nouveau projet** | Jo, la rédactrice |
| **Autoriser les pairs à modifier** | **Permissions** | Coché, pour qu'Inès et Tom puissent déplacer les cartes |
| **Autoriser les invités à modifier** | **Permissions** | Décoché ; Jo est déjà collaboratrice |
| Étiquettes | Onglet **Paramètres**, **Etiquettes** | `design`, `contenu`, `bug` |

!!! tip "Un tableau en feuille de route"
    Les colonnes sont du texte libre : un second tableau avec une colonne par trimestre fait une feuille de route simple. Enregistrez ces colonnes dans **Paramètres**, **Modèles de Projets** pour les réutiliser dans les sous-cercles.

## Première semaine

1. Jour 1 : Sam crée le projet et la colonne **Relecture**, ajoute Jo comme collaboratrice et coche **Autoriser les pairs à modifier**.
2. Jour 1 : Sam crée les étiquettes. Voir [Créer et éditer des labels](../_shorts/help.md#creer-et-editer-des-labels).
3. Jour 2 : chacun vide sa tête en drafts dans **À faire**.
4. Jour 3 : l'équipe convertit en tensions les drafts qui méritent une discussion et les assigne.
5. Chaque lundi, 15 minutes de revue hebdomadaire :
    1. Filtrez par assigné et vérifiez que chacun a une ou deux cartes dans **En cours**.
    2. Déplacez ce qui est fini dans **Terminé** et fermez ces tensions. Voir [Fermer/Rouvrir une tension](../_shorts/help.md#fermerrouvrir-une-tension).
    3. Convertissez ou supprimez les drafts restants.
    4. Prenez les cartes suivantes dans **À faire**.

[Lancez votre premier projet sur fractale.co](https://fractale.co/signup){:target="_blank"}
