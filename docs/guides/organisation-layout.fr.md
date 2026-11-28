---
title: Organigramme en cercles et rôles
description: Construisez un organigramme vivant en cercles et rôles avec Fractale. Quand créer un cercle, un rôle ou un projet, qui voit quoi, et les erreurs à éviter.
---

# Organigramme en cercles et rôles

Une organisation Fractale est un organigramme en cercles et rôles qui reste vivant : les équipes sont des [cercles](../glossary.md#circle), les responsabilités sont des [rôles](../glossary.md#role), et les deux évoluent à mesure que l'organisation apprend.

--8<-- "org-tree.html"
Une carte d'organisation : le cercle racine apparaît, puis ses sous-cercles, puis les rôles, et les membres viennent se placer sur leurs rôles.

## Le scénario

Brightside est une entreprise de 30 personnes qui développe une application mobile. Elle se cartographie avec trois cercles sous la racine : **Produit**, **Communauté** et **Opérations**, plus un cercle **RH** secret à l'intérieur d'**Opérations**.

```mermaid
graph TD
  root(("Brightside")) --> product(("Produit"))
  root --> community(("Communauté"))
  root --> ops(("Opérations"))
  root --> ceo["PDG (Coordinateur)"]
  product --> plead["Responsable produit (Coordinateur)"]
  product --> dev["Développeur (Pair)"]
  product --> design["Designer (Pair)"]
  community --> clead["Responsable communauté (Coordinateur)"]
  community --> support["Support (Pair)"]
  ops --> finance["Finance (Coordinateur)"]
  ops --> hr(("RH, Secret"))
  hr --> people["Chargé RH (Coordinateur)"]
```

## Règles de base

- **Un cercle est une raison d'être durable.** Créez-en un pour un domaine d'activité qui existera encore l'an prochain : Produit, Ventes, Finance.
- **Un rôle est une responsabilité tenue par une personne.** Il répond à la question « qui fait quoi ». Une personne peut tenir plusieurs rôles, dans plusieurs cercles.
- **Un mandat est la fiche du manuel de l'équipe.** Chaque cercle et chaque rôle a un [mandat](../glossary.md#mandate) avec une **Raison d’être**, des **Responsabilités**, des **Domaines** et des **Politiques**. Écrivez ce qu'un nouveau venu doit savoir.
- **Un projet limité dans le temps est un tableau, pas un cercle.** Un lancement ou une refonte va sur un tableau de projet, dans le cercle qui en a la charge. Voir [Piloter un projet avec un tableau](project-board.md).
- **Commencez petit.** La racine et deux à quatre cercles suffisent le premier jour. Ajoutez des sous-cercles quand un cercle devient trop chargé.

## Qui voit quoi

Chaque cercle a une visibilité :

| Visibilité | Qui peut le voir |
|---|---|
| **Public** | Le monde entier. |
| **Private** | Uniquement les membres de l'organisation. |
| **Secret** | Uniquement les rôles à l'intérieur de ce cercle. |

Vous la choisissez à la création du cercle. Pour la changer ensuite, faites un clic droit sur le cercle dans la carte, ou utilisez le bouton de menu de son info-bulle, et choisissez **Visibilité**. Le changement s'applique au cercle et à ses rôles, pas à ses sous-cercles. Le cercle racine ne peut pas être **Secret**.

Brightside garde l'organisation **Private** et rend **RH** **Secret** : les discussions sur les salaires restent entre les personnes qui y tiennent un rôle.

## Qui peut modifier quoi

Chaque cercle a un mode de [gouvernance](../glossary.md#governance), choisi dans le formulaire du cercle sous **Gouvernance** et modifiable ensuite avec **Gouvernance** dans le même menu :

- **Coordinated**, par défaut : seuls les rôles d'autorité coordinateur ont les droits de modification dans leur cercle.
- **Agile** : tous les rôles du cercle ont les droits de modification, sans distinction.

Un cercle sans rôle de coordinateur est couvert par les coordinateurs de ses cercles parents. Voir [Cercles, rôles et permissions](../circle.md#authority) pour les règles complètes.

!!! tip "Rôles répétés"
    Si plusieurs cercles ont besoin du même rôle, par exemple un facilitateur, définissez-le une fois dans **Paramètres**, **Modèles de Rôles**. Les sous-cercles peuvent utiliser les modèles de leurs cercles parents. Voir [Créer et éditer des rôles modèles](../_shorts/help.md#creer-et-editer-des-roles-modeles).

## Recette de réglages

| Réglage | Où | Valeur |
|---|---|---|
| Visibilité de l'organisation | Formulaire **Nouvelle Organisation** | **Private** |
| Cercles | Onglet **Vue d’ensemble**, bouton **+**, onglet **Cercle** | Produit, Communauté, Opérations ; RH dans Opérations |
| Gouvernance | Formulaire du cercle, **Gouvernance** | **Coordinated** partout ; **Agile** pour Communauté |
| Visibilité de RH | Formulaire du cercle, ou **Visibilité** dans son menu | **Secret** |
| Rôles | Onglet **Vue d’ensemble**, bouton **+**, onglet **Rôle** | Un coordinateur par cercle, des pairs pour le reste |
| Rôles partagés | **Paramètres**, **Modèles de Rôles** | Facilitateur |

## Erreurs à éviter

- **Un cercle par personne.** Un cercle est un domaine d'équipe. Une personne tient des rôles ; donnez-lui des rôles, pas un cercle.
- **Une imbrication trop profonde.** Au-delà de trois niveaux, on se perd dans la carte. Préférez plus de cercles côte à côte.
- **Des cercles pour les projets.** Un projet qui se termine laisse un cercle vide derrière lui. Utilisez un tableau.
- **Des mandats vides.** Un rôle sans raison d'être n'apprend à personne ce qu'il peut en attendre. Une phrase suffit.

## Première semaine

1. Jour 1 : créez l'organisation et rédigez sa **Raison d’être**. Voir [Créer une organisation](../_shorts/help.md#creer-une-organisation).
2. Jour 1 : ajoutez les deux à quatre premiers cercles. Voir [Créer un cercle](../_shorts/help.md#creer-un-cercle).
3. Jour 2 : ajoutez un rôle de coordinateur par cercle, puis les rôles de pair. Voir [Créer un rôle](../_shorts/help.md#creer-un-role).
4. Jour 3 : invitez les personnes sur leurs rôles. Voir [Invitations et adhésion](../invitations.md).
5. Jour 4 : réglez la visibilité des cercles sensibles, par exemple **Secret** pour RH.
6. Jour 5 : demandez à chaque titulaire de rôle de rédiger la **Raison d’être** et les **Responsabilités** de son rôle.

La structure continue d'évoluer grâce aux tensions de type **Gouvernance** ; voir les [types de tension](../tension.md).

[Cartographiez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
