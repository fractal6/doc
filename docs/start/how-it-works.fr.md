---
title: Tensions, tableaux et cercles expliqués
description: "Tensions, tableaux et cercles en mots simples : par quoi commencer, comment cartographier votre organisation dans Fractale, et un tour de l'application."
---

# Tensions, tableaux et cercles expliqués

Fractale a trois briques : des fils de discussion, appelés [tensions](../glossary.md#tension), des tableaux kanban, appelés [projets](../projects.md), et une carte d'équipes, appelées [cercles](../glossary.md#circle), où chacun tient des [rôles](../glossary.md#role). Commencez avec les deux premières, et ajoutez des cercles quand le travail demande plus de structure.

## Pas à pas { #steps }

--8<-- "home.html"
« Je note une tâche dans une tension et nous en discutons. Elle devient une carte sur notre tableau. Plus tard, quand l'équipe grandit, nous ajoutons des cercles et des rôles. »
{ .f6a-story }

| Étape | Ce que vous obtenez | Quand |
|---|---|---|
| 1. [Des tensions](../tension.md) | Un fil par tâche, idée ou question, avec commentaires, étiquettes et assignés | Dès le départ |
| 2. [Un tableau](../projects.md) | Ce qui est à faire, en cours et terminé, d'un coup d'œil | Dès le départ |
| 3. [Des cercles et des rôles](../circle.md) | Des espaces séparés, chacun avec ses tensions, ses tableaux, sa visibilité et ses responsables | Quand un seul espace ne suffit plus |

Les cercles ajoutent de la hiérarchie, et la hiérarchie ajoute de la complexité, pour une équipe autant que pour une personne seule. Voir [Avez-vous déjà besoin de cercles ?](../guides/organisation-layout.md#when-to-add-circles)

## La carte

--8<-- "org-tree.html"
« Nous partons d'un seul cercle pour toute l'organisation. Nous ajoutons un cercle par équipe, puis les rôles à l'intérieur, et chacun prend un rôle. »
{ .f6a-story }

L'organisation est le cercle racine. Elle contient des sous-cercles et des rôles, et chaque sous-cercle peut avoir les siens. Chaque cercle et chaque rôle a un [mandat](../glossary.md#mandate) : sa page de présentation, qui dit à quoi il sert et ce que l'on peut en attendre.

Un cercle est **Public**, **Private** ou **Secret**, ce qui détermine qui peut le voir ; voir [Cercles, rôles et permissions](../circle.md).

Si vous venez d'autres outils :

| Si vous connaissez | Dans Fractale |
|---|---|
| Un ticket, une issue ou un fil d'emails | Une tension |
| Une équipe, un groupe | Un cercle |
| Une casquette que l'on porte | Un rôle |
| Un README, une fiche de poste | Un mandat |
| Un responsable d'équipe | Un [coordinateur](../glossary.md#coordinator) |

## Les tensions

Une tension, c'est l'écart entre là où vous êtes et là où vous voulez être. En pratique, c'est un fil que vous adressez à un cercle ou à un rôle au sujet d'une tâche, d'un problème, d'une idée ou d'une question. Elle a un type prédéfini (**Opérationnel**, **Gouvernance**, **Question / Aide**, **Alerte** ou **Annonce**), des commentaires, des étiquettes et des assignés. Vous la fermez une fois résolue.

--8<-- "tension-life.html"
« Quelque chose me bloque : j'ouvre une tension et je l'adresse au cercle concerné. Deux collègues répondent, nous trouvons une solution, et la tension est fermée. »
{ .f6a-story }

Voir [Tensions](../tension.md).

## Tour de l'application

Chaque organisation a cinq onglets :

- **Vue d’ensemble** : la carte des cercles et des rôles. Cliquez sur l'un d'eux pour voir son mandat et son activité récente.
- **Tensions** : les tensions, en **Liste** ou regroupées **Par cercles**, **Par étiquettes** ou **Par assignés**.
- **Projets** : des tableaux kanban dont les cartes sont des tensions ou des drafts. Voir [Projets et tableaux](../projects.md).
- **Membres** : qui tient quel rôle, les **Invités** et les invitations **En attente**. Voir [Invitations et adhésion](../invitations.md).
- **Paramètres** : **Etiquettes**, **Modèles de Rôles**, **Modèles de Tensions**, **Modèles de Projets** et les paramètres de l'**Organisation**.

## Principes

- **Transparence** : les membres voient qui fait quoi : [cercles, rôles et mandats](../circle.md), [tensions et journaux](../tension.md), selon leurs rôles.
- **Décisions guidées par les tensions** : les membres soulèvent des tensions et en discutent ensemble jusqu'à leur résolution.
- **Adaptation** : les membres font évoluer cercles, rôles et mandats [pas à pas](../quick-help.md) à mesure que l'organisation apprend.

## D'où vient Fractale { #where-it-comes-from }

Fractale s'inspire de :

- L'[holacratie](https://fr.wikipedia.org/wiki/Holacratie){:target="_blank"} et sa [constitution](https://www.holacracy.org/constitution){:target="_blank"}
- La [sociocratie](https://fr.wikipedia.org/wiki/Sociocratie){:target="_blank"}
- L'[organisation opale](https://reinventingorganisationswiki.com){:target="_blank"} (ou « sarcelle »)
- La [stigmergie](https://wiki.p2pfoundation.net/Stigmergy){:target="_blank"}
- Le [Manifeste agile](https://agilemanifesto.org/iso/fr/manifesto.html){:target="_blank"} et ses [principes](https://agilemanifesto.org/iso/fr/principles.html){:target="_blank"}, comme les équipes auto-organisées
- Les outils collaboratifs pour développeurs tels que [GitLab](https://fr.wikipedia.org/wiki/GitLab){:target="_blank"} et [GitHub](https://github.com){:target="_blank"}
- Les organismes vivants : des organes autonomes mais interdépendants, qui servent un but commun et s'adaptent aux tensions
- L'expérience de la vie réelle

!!! tip "Pas besoin de connaître l'holacratie"
    Fractale emprunte des idées à ces sources sans en suivre les règles. Commencez avec une première tension et un tableau ; le [Démarrage rapide](quickstart.md) prend cinq minutes.
