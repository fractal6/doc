---
title: Tableau kanban pour projets d'équipe
description: "Pilotez vos projets d'équipe sur un tableau kanban avec Fractale : projet dans un cercle, colonnes, drafts convertis en tensions, assignés et étiquettes."
---

# Tableau kanban pour projets d'équipe

<div class="f6n-hero f6n-cyan">
--8<-- "g-project.html"
</div>

Un projet Fractale est le tableau kanban de votre équipe : des colonnes de cartes, où chaque carte est un fil de discussion, appelé [tension](../glossary.md#tension), ou un draft rapide.

--8<-- "board.html"
« Je prends une carte dans À faire, je la glisse dans En cours, puis dans Terminé. La note rapide que j'avais laissée en draft devient une tension le jour où elle demande une discussion. »
{ .f6a-story }

## Le scénario

Une petite agence web travaille dans un cercle **Web** qui compte trois rôles : un [coordinateur](../glossary.md#coordinator) et deux [pairs](../glossary.md#peer). Un rédacteur indépendant travaille avec eux comme [invité](../glossary.md#guest). L'équipe mène le projet **Refonte du site** sur un seul tableau, en quatre colonnes : **À faire**, **En cours**, **Relecture** et **Terminé**.

```mermaid
graph LR
  web(("Cercle Web")) --> project["Refonte du site"]
  project --> todo["À faire"]
  todo --> doing["En cours"]
  doing --> review["Relecture"]
  review --> done["Terminé"]
```

## Mener le projet

1. **Créez-le dans un cercle.** Dans l'onglet **Vue d’ensemble**, cliquez sur le cercle **Web**, ouvrez l'onglet **Projets** et cliquez sur **Nouveau projet** (vous devez être coordinateur de ce cercle, ou propriétaire). Donnez-lui un **Nom** et une **Description**.
2. **Choisissez les colonnes.** Sous **Colonnes**, la valeur par défaut est **Kanban simple** (**À faire**, **En cours**, **Terminé**) ; le même menu liste vos modèles de projet. Renommez, réordonnez ou supprimez des colonnes, ajoutez **Relecture** avec **Ajouter une colone**, puis cliquez sur **Créer**.
3. **Ajoutez des tensions comme cartes.** Sur le tableau, cliquez sur **Ajouter des tensions au projet**, ou sur **Ajouter des tensions ici** dans le menu d'une colonne, et choisissez des tensions existantes.
4. **Notez des drafts.** Cliquez sur **+** dans l'en-tête d'une colonne, tapez un titre et appuyez sur **Entrée**. Un draft est une carte sans fil de discussion ; quand il lui en faut un, ouvrez son menu (**...**) et choisissez **Convertir le draft en tension**.
5. **Assignez et étiquetez.** Cliquez sur le titre d'une carte pour l'ouvrir dans un panneau latéral, puis renseignez ses **Assignés** et ses **Etiquettes**, commentez ou cliquez sur **S’abonner**. Pour retrouver des cartes, utilisez la barre **Tapez pour filter**.
6. **Déplacez les cartes.** Faites glisser une carte vers une autre colonne. Pour en déplacer plusieurs, sélectionnez-les avec **Ctrl**+clic (**Cmd**+clic sous macOS) ou **Sélectionner toutes les cartes** dans le menu d'une colonne, puis faites glisser l'une d'elles. Les colonnes aussi se déplacent par glisser-déposer.
7. **Fermez le projet.** Dans l'onglet **Projets**, ouvrez le menu du projet (**...**) et cliquez sur **Fermer**. Rouvrez-le avec **Réouvrir**, depuis la liste **Fermé**.

Le détail des colonnes, des cartes et des modèles est dans [Projets et tableaux](../projects.md).

## Qui peut modifier le tableau

| Qui | Comment ils obtiennent l'accès |
|---|---|
| Les coordinateurs du cercle du projet, et le [propriétaire](../glossary.md#owner) | Toujours |
| Les **Collaborateurs** | Ajoutés par leur nom dans le formulaire du projet ou les **Paramètres du projet** |
| Les membres qui tiennent un rôle | **Autoriser les pairs à modifier** est coché |
| Les [invités](../glossary.md#guest) | **Autoriser les invités à modifier** est coché |

Les deux cases sont décochées par défaut. Modifiez-les dans le formulaire du projet, ou dans les **Paramètres du projet**, depuis le menu de la barre d'outils du tableau.

## Recette de réglages

| Réglage | Où | Valeur |
|---|---|---|
| Cercle | Onglet **Vue d’ensemble** | **Web**, avec un rôle de coordinateur et deux rôles de pair |
| Colonnes | Formulaire **Nouveau projet** | **Kanban simple** plus **Relecture** |
| Collaborateurs | Formulaire **Nouveau projet** | Le rédacteur indépendant |
| **Autoriser les pairs à modifier** | **Permissions** | Coché, pour que les deux pairs puissent déplacer les cartes |
| **Autoriser les invités à modifier** | **Permissions** | Décoché ; le rédacteur est déjà collaborateur |
| Étiquettes | Onglet **Paramètres**, **Etiquettes** | `design`, `contenu`, `bug` |

!!! tip "Un tableau en feuille de route"
    Les colonnes portent le nom que vous voulez : un second tableau avec une colonne par trimestre fait une feuille de route. Pour retrouver ces colonnes à la création d'un autre projet, enregistrez-les comme modèle dans l'onglet **Paramètres**, **Modèles de Projets**.

## Premiers pas

- **Étape 1** : le coordinateur crée le projet et la colonne **Relecture**, ajoute le rédacteur comme collaborateur et coche **Autoriser les pairs à modifier**.
- **Étape 2** : le coordinateur crée les étiquettes. Voir [Créer et éditer des labels](../quick-help.md#org-label).
- **Étape 3** : chacun vide sa tête en drafts dans **À faire**.
- **Étape 4** : l'équipe convertit en tensions les drafts qui méritent une discussion et les assigne.
- **Étape 5** : ensuite, à un rythme régulier, par exemple une fois par semaine, passez le tableau en revue :
    1. Filtrez par assigné et vérifiez que chacun a une ou deux cartes dans **En cours**.
    2. Déplacez ce qui est fini dans **Terminé** et fermez ces tensions. Voir [Fermer/Rouvrir une tension](../quick-help.md#tension-close).
    3. Convertissez ou supprimez les drafts restants.
    4. Prenez les cartes suivantes dans **À faire**.

[Lancez votre premier projet sur fractale.co](https://fractale.co/signup){:target="_blank"}
