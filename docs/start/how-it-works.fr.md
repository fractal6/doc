---
title: Cercles, rôles et tensions expliqués
description: Cercles, rôles et tensions expliqués simplement. Comment une organisation Fractale est cartographiée, comment on y communique, et un tour de l'application.
---

# Cercles, rôles et tensions expliqués

Voici les cercles, rôles et tensions expliqués simplement : une organisation est un arbre d'équipes, appelées [cercles](../glossary.md#circle), où chacun tient des [rôles](../glossary.md#role) et échange par des fils de discussion, appelés [tensions](../glossary.md#tension).

--8<-- "org-tree.html"
Une carte d'organisation : le cercle racine apparaît, puis ses sous-cercles, puis les rôles, et les membres viennent se placer sur leurs rôles.

## La carte

L'organisation est le cercle racine. Elle se divise en sous-cercles, qui peuvent eux-mêmes se diviser, et chaque cercle contient des rôles. Chaque cercle et chaque rôle a un [mandat](../glossary.md#mandate), un court document qui précise sa raison d'être, ses responsabilités et ce qu'il contrôle.

Les membres voient la structure : on sait qui fait quoi et à qui s'adresser. Un cercle est **Public**, **Private** ou **Secret**, ce qui détermine qui peut le voir ; voir [Cercles, rôles et permissions](../circle.md).

Si vous connaissez d'autres outils, ce tableau fait la correspondance avec le vocabulaire de Fractale :

| Si vous connaissez | Dans Fractale |
|---|---|
| Un ticket, une issue ou un fil d'emails | Une tension |
| Une équipe | Un cercle |
| Une casquette que l'on porte | Un rôle |
| Une fiche de poste | Un mandat |
| Un responsable d'équipe | Un [coordinateur](../glossary.md#coordinator) |

## Les tensions

Une tension, c'est l'écart entre là où vous êtes et là où vous voulez être. En pratique, c'est un fil adressé à un cercle ou à un rôle pour suivre une tâche, un problème, une idée ou une question. Elle a un type (**Opérationnel**, **Gouvernance**, **Question / Aide**, **Alerte** ou **Annonce**), des commentaires, des étiquettes et des assignés, et elle est fermée une fois résolue.

--8<-- "tension-life.html"
La vie d'une tension : un rôle l'adresse à un cercle, des personnes la commentent, puis elle est fermée.

Pour en savoir plus, voir [Tensions](../tension.md).

## Tour de l'application

Chaque organisation a cinq onglets :

- **Vue d’ensemble** : la carte des cercles et des rôles. Cliquez sur l'un d'eux pour le mettre au premier plan et voir son mandat et son activité récente.
- **Tensions** : les tensions, en **Liste** ou regroupées **Par cercles**, **Par étiquettes** ou **Par assignés**.
- **Projets** : des tableaux kanban dont les cartes sont des tensions ou des drafts. Voir [Projets et tableaux](../projects.md).
- **Membres** : qui tient quel rôle, les **Invités** et les invitations **En attente**. Voir [Invitations et adhésion](../invitations.md).
- **Paramètres** : **Etiquettes**, **Modèles de Rôles**, **Modèles de Tensions**, **Modèles de Projets** et les paramètres de l'**Organisation**.

## Principes

Fractale repose sur trois principes :

- **Transparence** : chaque membre voit la structure de l'organisation et ses composants en fonction de ses rôles : [cercles, rôles et mandats](../circle.md), [tensions et journaux](../tension.md).
- **Prise de décision basée sur les tensions** : chaque membre peut communiquer par des tensions, discutées collectivement afin d'être résolues.
- **Adaptation** : les organisations sont dynamiques et évoluent grâce à un dialogue entre les institutions actuelles et les tensions ; cercles, rôles et mandats changent [de manière incrémentale](../_shorts/help.md) à mesure que l'organisation apprend.

## D'où vient Fractale { #where-it-comes-from }

Fractale s'inspire de plusieurs idées et initiatives[^1] :

- L'[holacratie](https://fr.wikipedia.org/wiki/Holacratie){:target="_blank"} et sa [constitution](https://www.holacracy.org/constitution){:target="_blank"}
- La [sociocratie](https://fr.wikipedia.org/wiki/Sociocratie){:target="_blank"}
- L'[organisation opale](https://reinventingorganisationswiki.com){:target="_blank"} (ou « sarcelle »)
- La [stigmergie](https://wiki.p2pfoundation.net/Stigmergy){:target="_blank"}
- Les outils collaboratifs pour développeurs tels que [GitLab](https://fr.wikipedia.org/wiki/GitLab){:target="_blank"} et [GitHub](https://github.com){:target="_blank"}
- La façon dont les organismes vivants sont conçus : des organes à la fois interdépendants et autonomes, qui agissent dans un but commun et s'adaptent aux tensions internes et externes
- Quelques expériences de la vie réelle

!!! tip "Pas besoin de connaître l'holacratie"
    Ce sont des inspirations, pas des prérequis. Commencez avec un cercle, quelques rôles et votre première tension ; le [Démarrage rapide](quickstart.md) prend cinq minutes.

[^1]: Fractale ne prétend se conformer à aucune d'entre elles et vise plutôt à s'adapter à une pluralité d'approches organisationnelles.
