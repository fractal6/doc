---
title: Carte mentale et kanban personnel pour idées et projets
description: "Utilisez Fractale seul comme carte mentale et kanban personnel pour vos idées et projets : branches en cercles, notes dans les mandats, boîte à idées."
---

# Une carte mentale et un kanban personnel pour vos idées et projets

Fractale fonctionne aussi en solo, comme carte mentale et kanban personnel pour vos idées et projets : une organisation privée devient votre carte, et un tableau votre liste de choses à faire.

--8<-- "mindmap.html"
Des idées se ramifient depuis un centre en cercles imbriqués, et l'une d'elles devient une carte sur un tableau.

## Le scénario

Léa est designer indépendante. Elle jongle entre ses clients, des idées de projets perso et la paperasse. Elle crée une organisation privée, **Lea Studio**, qu'elle seule peut voir, et s'en sert comme second cerveau.

```mermaid
graph TD
  root(("Lea Studio")) --> clients(("Clients"))
  root --> ideas(("Idées"))
  root --> admin(("Admin"))
  clients --> acme(("Acme"))
  clients --> bakery(("Boulangerie"))
  ideas --> writing(("Écriture"))
  ideas --> side(("Projets perso"))
  root -.-> board["Tableau : Kanban personnel"]
```

## La carte mentale

La carte de l'organisation est la carte mentale. Chaque branche est un espace d'équipe, appelé [cercle](../glossary.md#circle) : **Clients**, **Idées** et **Admin**. Chaque sous-branche est un sous-cercle : un par client, un par type d'idée.

!!! note "Note"
    La carte est faite de cercles imbriqués, dessinés les uns dans les autres. Ce n'est pas un éditeur de carte mentale à nœuds et à liens : on ajoute et on organise les branches avec des formulaires, pas en traçant des liens.

## Le second cerveau

Chaque cercle a un [mandat](../glossary.md#mandate), un court document avec une **Raison d’être**, des **Responsabilités**, des **Domaines** et des **Politiques**. Léa s'en sert comme page de notes de chaque branche : ce que veut le client, de quoi parle l'idée, quelles règles elle suit pour ses factures.

L'historique est conservé : chaque mandat garde ses **Révisions**, et le panneau **Activité** de l'onglet **Vue d’ensemble** montre l'activité récente du cercle au premier plan.

## La boîte à idées

Une pensée arrive d'abord sur le tableau, sous forme de draft : une ligne, sans formulaire. Quand une idée mérite d'être suivie, Léa convertit le draft en fil de discussion, appelé [tension](../glossary.md#tension), et lui ajoute une étiquette : `idée` pour ce qu'elle veut essayer, `plus-tard` pour ce qu'elle veut garder.

## Le kanban personnel

Un tableau, appelé projet, contient des cartes rangées en colonnes. Le tableau de Léa s'appelle **Kanban personnel** et a quatre colonnes : **À trier**, **En exploration**, **En cours** et **Terminé**. Les drafts arrivent dans **À trier**, puis avancent vers la droite à mesure que le travail progresse. Voir [Projets et tableaux](../projects.md).

## Recette de réglages

| Réglage | Où | Valeur |
|---|---|---|
| Visibilité de l'organisation | Formulaire **Nouvelle Organisation** | **Private** |
| Branches | Onglet **Vue d’ensemble**, bouton **+**, onglet **Cercle** | Clients, Idées, Admin, puis les sous-cercles |
| Étiquettes | Onglet **Paramètres**, **Etiquettes**, **+ Etiquette** | `idée`, `plus-tard` |
| Colonnes du tableau | Onglet **Projets**, **Nouveau projet**, **Colonnes** | Partir de **Kanban simple**, renommer et **Ajouter une colone** |

## Première semaine

1. Jour 1 : inscrivez-vous, puis créez **Lea Studio** comme organisation **Private** depuis **Nouvelle Organisation**, dans le menu sous votre nom d'utilisateur. Voir le [Démarrage rapide](../start/quickstart.md).
2. Jour 1 : ajoutez les trois cercles, puis un sous-cercle par client actif. Voir [Créer un cercle](../_shorts/help.md#creer-un-cercle).
3. Jour 2 : rédigez la **Raison d’être** de chaque cercle ; une ligne suffit.
4. Jour 2 : dans **Paramètres**, **Etiquettes**, créez `idée` et `plus-tard`. Voir [Créer et éditer des labels](../_shorts/help.md#creer-et-editer-des-labels).
5. Jour 3 : dans l'onglet **Projets** du cercle racine, cliquez sur **Nouveau projet**, nommez-le **Kanban personnel**, gardez les colonnes **Kanban simple**, renommez **À faire** en **À trier**, ajoutez **En exploration** avec **Ajouter une colone**, placez-la après **À trier**, puis cliquez sur **Créer**.
6. Toute la semaine : notez chaque idée comme draft avec le bouton **+** de la colonne **À trier**. La première ligne est le titre et **Maj+Entrée** commence le message ; **Entrée** enregistre et **Échap** annule.
7. En fin de semaine : ouvrez le menu (**...**) de chaque draft et choisissez **Convertir le draft en tension** ou **Supprimer le draft**. Faites glisser le reste d'une colonne à l'autre.

## Plus tard : inviter un collaborateur

Quand un client ou un partenaire vous rejoint, invitez-le depuis l'onglet **Membres** avec **Inviter des personnes**. Il arrive comme [invité](../glossary.md#guest), c'est-à-dire sans rôle.

Pour qu'il puisse travailler sur votre tableau, ajoutez-le aux **Collaborateurs** du projet, ou cochez **Autoriser les invités à modifier** dans les **Paramètres du projet**. Voir [Invitations et adhésion](../invitations.md).

[Créez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
