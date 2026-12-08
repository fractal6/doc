---
title: "Tensions : discussions, tâches et gouvernance"
description: "Discutez, suivez vos tâches et menez la gouvernance dans les tensions Fractale : types, Markdown, mentions, étiquettes, assignés, recherche et export."
---

<style>
g { color: #1ca64c }
b { color: #209cee }
o { color: #e67e22 }
r { color: #ff5338 }
pr { color: #375a7f }
</style>

# Tensions : discussions, tâches et gouvernance

Un fil de discussion adressé à un [cercle](glossary.md#circle) ou à un [rôle](glossary.md#role), appelé [tension](glossary.md#tension), porte vos tâches, problèmes, questions et annonces, ainsi que les [mandats](glossary.md#mandate) des cercles et des rôles.

--8<-- "tension-life.html"
« Quelque chose me bloque : j'ouvre une tension et je l'adresse au cercle concerné. Deux collègues répondent, nous trouvons une solution, et la tension est fermée. »
{ .f6a-story }

!!! tip "Le mot « tension »"
    Une tension désigne l'écart entre là où vous êtes et là où vous voulez être : quelque chose à améliorer. Si le mot ne convient pas à votre équipe, un [propriétaire](circle.md#owner) peut le renommer dans toute l'organisation (*Ticket*, *Sujet*, *Proposition*…) : voir [Terminologie](settings.md#terminology).

    Le mot vient de l'[holacratie](glossary.md#holacracy), dont la [constitution](https://www.holacracy.org/constitution/5-0/){:target="_blank"} appelle « Tension » chaque écart entre la réalité d'un rôle et son potentiel. Fractale a repris le mot pour son sens physique : une force entre deux points, qui met les choses en mouvement. L'image vaut pour une tâche comme pour une question ou une annonce, et Fractale s'en sert pour tous ses fils de discussion, sans autre affiliation à l'holacratie.

Pour ouvrir une tension, cliquez sur le bouton **+** de la carte **Vue d’ensemble**, cliquez sur **+ Tension** dans l'onglet **Tensions**, ou ouvrez n'importe quel cercle ou rôle et adressez-lui une tension. Vous pouvez aussi ouvrir une tension en envoyant un email à un cercle ou à un rôle – voir [Ouvrir une tension par email](notifications.md#email-to-circle). Pour gagner du temps sur les sujets récurrents, les [coordinateurs](circle.md#coordinator) peuvent préremplir le formulaire avec des **Modèles de Tensions** réutilisables dans **Paramètres** → **Modèles de Tensions** (et [les partager avec les sous-cercles](settings.md#templates)).

## Les cinq types { #types }

Chaque tension a l'un de ces cinq types, qui fixe qui peut l'envoyer et qui est notifié à sa création :

| Type | Pour quoi l'utiliser | Qui peut l'envoyer | Qui est notifié à la création |
|---|---|---|---|
| **<g>Opérationnel</g>** | Tâches quotidiennes, problèmes, idées et nouvelles | Toute personne autorisée à créer des tensions dans le cercle | Référent (si adressée à un rôle), assignés, abonnés, coordinateurs et pairs du cercle destinataire |
| **<b>Gouvernance</b>** | Structure de l'organisation, cercles, rôles et mandats | Toute personne autorisée à créer des tensions dans le cercle | Comme Opérationnel |
| **<o>Question / Aide</o>** | Questions, demandes d'aide et clarifications | Toute personne autorisée à créer des tensions dans le cercle | Comme Opérationnel |
| **<r>Alerte</r>** | Messages internes urgents pour toute une [branche](glossary.md#branch) | Les [coordinateurs](circle.md#coordinator) du cercle destinataire (et les propriétaires) | Tous les membres ayant un rôle dans le cercle destinataire et ses sous-cercles (invités compris si adressée au cercle racine) |
| **<pr>Annonce</pr>** | Nouvelles pour toute l'organisation ou le public | Les coordinateurs du cercle racine (et les propriétaires) | Toutes les personnes qui suivent l'organisation |

L'auteur, les assignés ou les [coordinateurs](circle.md#coordinator) peuvent changer le type d'une tension par la suite en cliquant sur son badge de type. Voir [Notifications et email](notifications.md) pour le détail des règles de notification.

## Rédiger et mettre en forme { #writing }

La description et les commentaires d'une tension prennent en charge le Markdown. Basculez entre les onglets **Ecrire** et **Aperçu** en rédigeant, ou utilisez la barre d'outils de mise en forme pour les titres, le gras, l'italique, le barré, les citations, les liens, les listes, les listes à cocher, **Section repliable**, les mentions d'utilisateurs, les références de tensions et l'aide Markdown.

- **Listes à cocher** : écrivez des éléments `- [ ]` et `- [x]` ; l'auteur peut cocher ou décocher les cases en lecture, sans ouvrir l'éditeur.
- **Fichiers et images** : cliquez sur **Joindre** pour envoyer des fichiers, ou collez une image dans l'éditeur.

Des raccourcis ouvrent des sélecteurs en ligne et transforment les références en liens cliquables :

| Saisie | Ce que cela fait |
|---|---|
| `@nom_utilisateur` | Ouvre un sélecteur de membres, crée un lien vers son profil et le notifie |
| `0x...` | Ouvre un sélecteur de tensions (recherche par titre ou identifiant) et transforme un identifiant de tension (par ex. `0x1a2b`) en lien cliquable |
| `:mot` | Ouvre un sélecteur d'émojis |
| `https://...` | Transforme les URL en liens cliquables (les liens externes s'ouvrent dans un nouvel onglet) |

Dans les commentaires, vous pouvez réagir avec des émojis ou ouvrir le menu **...** pour **Copier le texte**, **Copier le lien**, **Editer** ou **Supprimer** un commentaire (**Ctrl**+double-clic sur l'un de vos commentaires pour l'éditer sur place). Vous pouvez aussi répondre par email depuis n'importe quelle notification – voir [Notifications et email](notifications.md).

### Attributs de liens et balises HTML { #formatting-extras }

Vous pouvez attacher des attributs à un lien Markdown en ajoutant des accolades juste après : `[libellé](url){target="_blank" title="..."}`. Les attributs pris en charge sont `target`, `title` et `class`. Les liens externes s'ouvrent dans un nouvel onglet par défaut : vous n'avez besoin de `target="_blank"` que pour les liens internes.

Vous pouvez aussi utiliser ces balises HTML : `<details>` et `<summary>` (sections repliables), `<u>` (souligné), `<span>`, `<div>`, `<a href="...">` et `<i class="...">`. Par exemple :

```markdown
<details>
<summary>Plus de détails</summary>

Les notes masquées restent repliées jusqu'à ce que quelqu'un clique sur le titre.
</details>
```

## Organiser une tension { #organising }

### Étiquettes { #labels }

Les étiquettes sont des pastilles de couleur utilisées pour classer et filtrer les tensions. Ajoutez-les ou retirez-les dans l'encadré **Etiquettes** à droite (ou à la création de la tension) ; l'auteur, les assignés et les coordinateurs peuvent modifier les étiquettes d'une tension.

Les coordinateurs et les [propriétaires](circle.md#owner) créent, modifient et suppriment les étiquettes dans **Paramètres** → **Etiquettes**, avec un nom, une description facultative et une couleur. Les étiquettes définies sur un cercle sont disponibles dans ce cercle et tous ses sous-cercles, celles du cercle destinataire apparaissant en premier.

### Assignés { #assignees }

Les assignés sont les personnes chargées du suivi d'une tension. Choisissez-les dans l'encadré **Assignés** à droite (ou à la création). Assigner une tension demande les droits de coordinateur sur le cercle destinataire (ou d'être propriétaire), et n'importe quel membre de l'organisation peut être assigné.

Être assigné à une tension :

- Vous donne le droit de modifier son titre, son type et ses étiquettes, et de la fermer ou la rouvrir.
- Vous notifie des commentaires et modifications (voir [Notifications et email](notifications.md)).
- Fait apparaître la tension sous l'icône cloche → **Assignés**.

### Abonnements { #subscriptions }

Fractale vous abonne à une tension quand vous la créez, la commentez, la fermez ou la rouvrez. Cliquez sur **S’abonner** ou **Se désabonner** à tout moment dans l'encadré **Notifications** à droite, ou sur **unsubscribe** au bas d'un email de notification.

Les notifications liées à un rôle – comme référent, assigné ou coordinateur – suivent ce rôle plutôt que votre abonnement. Voir [Notifications et email](notifications.md) pour les ajuster.

### Statut, épinglage, déplacement et projets { #lifecycle }

- **Fermer / Réouvrir** : l'auteur, les assignés et les coordinateurs peuvent **Fermer** une tension une fois résolue et la **Réouvrir** plus tard. Les tensions fermées sont masquées par défaut, mais restent recherchables et visibles avec le filtre **Statut**.
- **Epingler / Désépingler** : les coordinateurs peuvent **Epingler** les tensions importantes pour les garder en haut de la liste du cercle, et les **Désépingler** par la suite.
- **Déplacer** : ouvrez **Déplacer** dans le panneau de droite pour transférer une tension vers un autre cercle ou un autre rôle.
- **Projets** : utilisez l'encadré **Projets** dans le panneau de droite pour ajouter la tension comme carte dans un ou plusieurs tableaux kanban. Voir [Projets et tableaux kanban](projects.md).

## Rechercher, filtrer et exporter { #search-and-export }

Dans l'onglet **Tensions**, passez entre **Liste**, **Par cercles**, **Par étiquettes** et **Par assignés**, changez l'ordre avec **Trier par** (**Plus récent**, **Plus ancien**, **Activité**), et affinez la liste grâce aux filtres :

- **Type** – inclut **Plus de filtres** pour **Rôles ouverts**, **Rôles**, **Cercles**, **Rôles archivés** et **Cercles archivés**
- **Statut** – **Ouvert**, **Fermé** ou tous
- **Etiquette**, **Auteur** et **Profondeur** (cercle courant et enfants directs, ou tous les sous-cercles)

### Recherche et expressions entre guillemets { #search }

La barre de recherche parcourt les titres des tensions, leurs messages d'ouverture et leurs étiquettes.

- **Les mots sans guillemets** trouvent les tensions qui contiennent *au moins un* des mots saisis.
- **Le texte entre guillemets** (`"..."` ou `'...'`) exige que *tous* les mots entre guillemets figurent dans la même tension.

Utilisez les guillemets pour les adresses email ou les expressions de plusieurs mots : rechercher `"name@example.com"` ne renvoie que les tensions contenant cette adresse complète, tandis que `name@example.com` sans guillemets renvoie aussi les tensions mentionnant `name` ou `example.com` séparément. Vous pouvez combiner les deux dans une même requête, par exemple `"name@example.com" facture`.

### Exporter des tensions { #export }

Sur ordinateur, cliquez sur l'icône d'export à côté de **+ Tension** dans l'onglet **Tensions** pour télécharger les tensions filtrées au format tableur Excel (`.xlsx`).

Le fichier reprend toutes les tensions correspondantes sur l'ensemble des pages (jusqu'à 10 000 lignes), avec identifiant, titre, destinataire, statut, type, date de création, auteur, étiquettes, assignés, projets, nombre de commentaires et message d'ouverture – plus les colonnes du mandat publié dès que des tensions de gouvernance sont incluses.

## Tensions de gouvernance et contrats { #governance-tensions }

--8<-- "governance.html"
« Je modifie le mandat d'un rôle dans sa tension de gouvernance pour proposer un changement. Nous vérifions les différences ensemble, un coordinateur clique sur Publier, et le rôle se met à jour sur la carte. »
{ .f6a-story }

Chaque cercle et chaque rôle dans Fractale a sa propre tension de **Gouvernance** : un même fil réunit son mandat, ses révisions, ses discussions et son historique.

Ouvrez-en une depuis la carte **Vue d’ensemble** (menu **...** du cercle ou du rôle → **Editer** ou **Révisions**), ou depuis l'onglet **Tensions** (**Type** → **Gouvernance**, ou **Plus de filtres** → **Rôles** / **Cercles**).

Aux côtés de **Conversation**, une tension de gouvernance comporte des onglets supplémentaires :

- **Document** : le nom, la description et le mandat du cercle ou du rôle.
- **Révisions** : l'historique de chaque modification, avec comparaisons côte à côte.
- **Contrats** : affiché lorsqu'un changement demande l'accord de deux parties (voir ci-dessous).

Quand un coordinateur crée un cercle ou un rôle, Fractale le publie aussitôt et ferme sa tension de gouvernance ; vous pouvez la rouvrir ou la réviser à tout moment.

- **Proposer un changement** : tout membre peut modifier **Document** pour enregistrer une révision non publiée, en discuter dans **Conversation** et comparer les différences dans **Révisions**.
- **Le publier** : un coordinateur (ou un assigné ou un propriétaire) clique sur **Publier** pour appliquer la révision en ligne.

### Contrats : quand deux parties doivent s'accorder { #contracts }

Lorsqu'une action demande le consentement de deux parties, Fractale ouvre un **[contrat](glossary.md#contract)** sur la tension et applique le changement une fois que les deux ont accepté :

- Inviter une personne dans l'organisation ou sur un rôle (coordinateur et personne invitée – voir [Invitations et adhésion](invitations.md)).
- Demander à rejoindre une organisation (personne candidate et coordinateur).
- Déplacer un cercle ou un rôle vers un autre cercle lorsque vous n'avez pas les droits de coordinateur des deux côtés (coordinateur d'origine et coordinateur de destination).

Les contrats en attente apparaissent sous l'icône cloche (**Vous avez des contrats en attente**) et dans l'onglet **Contrats** de la tension, où les deux parties peuvent discuter dans le fil et cliquer sur **Accepter** ou **Décliner**.
