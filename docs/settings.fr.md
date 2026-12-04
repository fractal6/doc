---
title: Paramètres de l'organisation et personnalisation
description: "Configurez votre organisation Fractale : avatar, options d'accès et de tensions, terminologie personnalisée, étiquettes et modèles."
---

# Paramètres de l'organisation et personnalisation

Dans l'onglet **Paramètres** d'un [cercle](glossary.md#circle), vous réglez les options de l'organisation et le vocabulaire personnalisé, et vous gérez les étiquettes et modèles disponibles dans ce cercle.

Toute personne connectée peut ouvrir **Paramètres** sur un cercle pour consulter sa configuration ; modifier les réglages demande les droits suivants :

| Section | Qui peut modifier | Portée |
|---|---|---|
| **Organisation** – avatar et options | [Coordinateurs](circle.md#coordinator) du cercle racine et [propriétaires](circle.md#owner) | Toute l'organisation |
| **Organisation** – **Terminologie** | Propriétaires | Toute l'organisation |
| **Etiquettes**, **Modèles de Rôles**, **Modèles de Tensions**, **Modèles de Projets** | Coordinateurs du cercle et propriétaires | Cercle courant (et sous-cercles s'ils sont hérités) |

## Organisation { #organisation }

La section **Organisation** (**Paramètres de l’organisation**) réunit les réglages qui s'appliquent à toute l'organisation.

- **Modifier l'organisation ou le cercle courant** : l'encart en haut propose les liens **Editer l’organisation (cercle racine)** – et **Editer le cercle courant** lorsque vous êtes sur un sous-cercle. Chaque lien ouvre la [tension de gouvernance](tension.md#governance-tensions) où vous modifiez le nom, la description, le [mandat](glossary.md#mandate), la visibilité et le mode de gouvernance du cercle.
- **Avatar** : cliquez sur **Modifier l'avatar** pour téléverser une image pour l'organisation, ou sur **Supprimer** pour revenir à ses initiales.

Quatre options contrôlent l'adhésion, les [tensions](glossary.md#tension) et l'épinglage dans l'organisation :

| Option | Par défaut | Effet |
|---|---|---|
| **Les utilisateurs peuvent rejoindre cette organisation** | Désactivé (activé si créée publique) | Affiche un bouton **Rejoindre cette organisation** pour permettre aux visiteurs connectés de demander à entrer comme [invité](glossary.md#guest) dans une organisation publique. Voir [Invitations et adhésion](invitations.md). |
| **Les invités peuvent créer des tensions** | Activé | Autorise les invités à ouvrir de nouvelles tensions. Désactivé, ils peuvent toujours lire et commenter. Voir [Invitations et adhésion](invitations.md). |
| **N'autoriser que les tensions basées sur des modèles** | Désactivé | Masque l'option **Tension vierge** dès qu'au moins un modèle existe dans le cercle, obligeant à choisir un **Modèle de Tension** à l'ouverture d'une tension. |
| **Afficher les tensions épinglées des sous-cercles** | Désactivé | Affiche aussi les tensions épinglées dans les sous-cercles en haut de la liste des cercles parents. |

## Terminologie { #terminology }

Dans le bloc **Terminologie** en bas des **Paramètres de l’organisation**, un [propriétaire](circle.md#owner) peut renommer deux termes clés dans toute l'interface de l'organisation :

- **Tension** – par exemple *Ticket*, *Tâche*, *Proposition* ou *Sujet*.
- **Mandat** – par exemple *Charte*, *Readme*, *Constitution* ou *Règlement*.

Avec la terminologie personnalisée, une équipe qui n'utilise pas le vocabulaire de l'[Holacratie](glossary.md#holacracy) travaille dans Fractale avec les mots qu'elle connaît ; les fonctionnalités restent les mêmes. Les exports tableur des tensions reprennent aussi le terme choisi pour **Tension**.

Saisissez un terme de remplacement et cliquez sur **Enregistrer**, puis rechargez la page pour l'appliquer partout. Pour revenir au mot par défaut, videz le champ et cliquez sur **Enregistrer**.

## Étiquettes et modèles { #templates }

Dans les quatre autres onglets de **Paramètres**, vous gérez les étiquettes et modèles définis sur le cercle courant. Chaque onglet affiche aussi les éléments hérités des cercles parents et ceux définis dans les sous-cercles, pour que les coordinateurs voient où ils se trouvent.

| Onglet | Ce qu'il définit | Héritage dans les sous-cercles | Référence |
|---|---|---|---|
| **Etiquettes** | Étiquettes colorées (nom, couleur, description facultative) pour classer et filtrer les tensions | Toujours héritées par les sous-cercles | [Tensions – Étiquettes](tension.md#labels) |
| **Modèles de Rôles** | Définitions de [rôles](glossary.md#role) réutilisables (nom, couleur, description, autorité et mandat) | Toujours hérités par les sous-cercles | [Cercles, rôles et permissions](circle.md) |
| **Modèles de Tensions** | Formulaires de tension pré-remplis (nom, description, titre, message, type, étiquettes et assignés) | Partagés avec les sous-cercles si **Récursif** est coché | [Tensions](tension.md) |
| **Modèles de Projets** | Dispositions de colonnes kanban réutilisables (nom, description et colonnes) | Partagés avec les sous-cercles si **Récursif** est coché | [Projets et tableaux](projects.md) |
