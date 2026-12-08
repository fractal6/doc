---
title: Kanban personnel et carte mentale pour idées et projets
description: "Utilisez Fractale seul comme kanban personnel et carte mentale : un tableau, des drafts comme boîte à idées, puis des branches en cercles quand ça grandit."
---

# Un kanban personnel et une carte mentale pour vos idées et projets

<div class="f6n-hero f6n-pink">
--8<-- "g-solo.html"
</div>

Utilisez Fractale en solo comme kanban personnel et carte mentale pour vos idées et projets : une organisation privée avec un tableau comme liste de choses à faire et, quand elle grandit, des branches comme carte.

--8<-- "mindmap.html"
« Je commence avec un seul tableau et je le remplis de cartes. Quand il déborde, j'ajoute des branches sous forme de cercles, et chaque sujet rejoint sa branche. »
{ .f6a-story }

## Le scénario

Vous travaillez seul, par exemple comme designer indépendant : vous jonglez entre vos clients, des idées de projets perso et la paperasse. Vous créez une organisation privée et commencez avec un seul tableau. Les branches viennent plus tard, quand le tableau devient trop chargé.

```mermaid
graph LR
  inbox["À trier"] --> exploring["En exploration"]
  exploring --> doing["En cours"]
  doing --> done["Terminé"]
```

## Le kanban personnel

Un tableau, appelé projet, contient des cartes rangées en colonnes. Le tableau, **Kanban personnel**, a quatre colonnes : **À trier**, **En exploration**, **En cours** et **Terminé**. Les cartes arrivent dans **À trier** et avancent vers la droite à mesure que le travail progresse. Voir [Projets et tableaux](../projects.md).

## La boîte à idées

Posez d'abord une pensée sur le tableau, sous forme de draft d'une ligne. Quand une idée mérite d'être suivie, convertissez le draft en fil de discussion, appelé [tension](../glossary.md#tension), et ajoutez-lui une étiquette : `idée` pour ce que vous voulez essayer, `plus-tard` pour ce que vous voulez garder. Consignez-y vos notes en commentaires et fermez-la quand c'est terminé.

## Quand ça grandit : la carte mentale { #mind-map }

Quand un seul tableau mélange clients, idées et paperasse, ajoutez des [branches](../glossary.md#branch), chacune étant un espace appelé [cercle](../glossary.md#circle) : **Clients**, **Idées** et **Admin**. Ajoutez ensuite des sous-branches, qui sont des sous-cercles : un par client, un par type d'idée. La carte de l'organisation devient votre carte mentale.

```mermaid
graph TD
  root(("Votre organisation")) --> clients(("Clients"))
  root --> ideas(("Idées"))
  root --> admin(("Admin"))
  clients --> clienta(("Client A"))
  clients --> clientb(("Client B"))
  ideas --> writing(("Écriture"))
  ideas --> side(("Projets perso"))
  root -.-> board["Tableau : Kanban personnel"]
```

Ouvrez les nouvelles tensions dans la bonne branche, et envoyez-y les anciennes avec **Déplacer**, sur la page de la tension. Une branche peut aussi avoir son propre tableau.

!!! note "Note"
    La carte dessine des cercles les uns dans les autres, pas des nœuds reliés par des traits. Vous ajoutez les branches avec des formulaires, pas en dessinant.

!!! tip "Pas trop tôt"
    Chaque branche est un endroit de plus à surveiller, et les étiquettes suffisent souvent au début. Voir [Avez-vous déjà besoin de cercles ?](organisation-layout.md#when-to-add-circles)

## Le second cerveau

Chaque cercle a un [mandat](../glossary.md#mandate), un court document avec une **Raison d’être**, des **Responsabilités**, des **Domaines** et des **Politiques**. Servez-vous-en comme page de notes de chaque branche : ce que veut le client, de quoi parle l'idée, quelles règles vous suivez pour vos factures.

Chaque mandat garde ses **Révisions**, et le panneau **Activité** de l'onglet **Vue d’ensemble** montre ce qui a changé récemment.

## Recette de réglages

| Réglage | Où | Valeur |
|---|---|---|
| Visibilité de l'organisation | Formulaire **Nouvelle Organisation** | **Private** |
| Colonnes du tableau | Onglet **Projets**, **Nouveau projet**, **Colonnes** | Partir de **Kanban simple**, renommer et **Ajouter une colone** |
| Étiquettes | Onglet **Paramètres**, **Etiquettes**, **+ Etiquette** | `idée`, `plus-tard` |
| Branches, plus tard | Onglet **Vue d’ensemble**, bouton **+**, onglet **Cercle** | Clients, Idées, Admin, puis les sous-cercles |

## Premiers pas

- **Étape 1** : inscrivez-vous, puis créez une organisation **Private**, avec le nom de votre choix, depuis **Nouvelle Organisation**, dans le menu sous votre nom d'utilisateur. Voir le [Démarrage rapide](../start/quickstart.md).
- **Étape 2** : dans l'onglet **Projets**, cliquez sur **Nouveau projet** et nommez-le **Kanban personnel**. Gardez les colonnes **Kanban simple**, renommez **À faire** en **À trier**, ajoutez **En exploration** après **À trier** avec **Ajouter une colone**, puis cliquez sur **Créer**.
- **Étape 3** : dans **Paramètres**, **Etiquettes**, créez `idée` et `plus-tard`. Voir [Créer et éditer des labels](../quick-help.md#org-label).
- **Étape 4** : notez chaque idée comme draft avec le bouton **+** de la colonne **À trier** ; tapez un titre et appuyez sur **Entrée**.
- **Étape 5** : à un rythme régulier, par exemple une fois par semaine, triez les drafts : ouvrez le menu (**...**) de chaque draft et choisissez **Convertir le draft en tension** ou **Supprimer le draft**. Faites glisser le reste d'une colonne à l'autre.
- **Étape 6** : quand le tableau devient trop chargé, ajoutez les trois cercles, puis un sous-cercle par client actif, et rédigez la **Raison d’être** de chacun ; une ligne suffit. Voir [Créer un cercle](../quick-help.md#circle-create).

## Plus tard : inviter un collaborateur

Quand un client ou un partenaire vous rejoint, invitez-le depuis l'onglet **Membres** avec **Inviter des personnes**. Il arrive comme [invité](../glossary.md#guest), sans rôle. Pour qu'il puisse travailler sur votre tableau, ajoutez-le aux **Collaborateurs** du projet, ou cochez **Autoriser les invités à modifier** dans les **Paramètres du projet**. Voir [Invitations et adhésion](../invitations.md).

[Créez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
