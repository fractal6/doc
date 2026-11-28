---
title: Holacratie, sociocratie, coopératives et associations
description: Structures et réglages en holacratie, sociocratie, coopérative, association avec Fractale, ainsi que pour entreprises, startups et projets open source.
---

# Structures en holacratie, sociocratie, coopérative, association

Cette page propose une structure prête à l'emploi en holacratie, sociocratie, coopérative, association, ainsi que pour l'entreprise classique, la startup à plat et la communauté open source.

Chaque section donne un arbre de [cercles](../glossary.md#circle) et de [rôles](../glossary.md#role) et une recette : le mode de gouvernance, la visibilité, qui coordonne et quels types de tension utiliser. Les réglages eux-mêmes sont expliqués dans [Concevoir la structure de votre organisation](organisation-layout.md).

!!! note "Types de tension utilisés ci-dessous"
    **Opérationnel** pour le travail courant, **Question / Aide** pour les questions, **Gouvernance** pour la structure et les [mandats](../glossary.md#mandate). **Alerte** notifie tous les membres sous le cercle ciblé et demande les droits de coordinateur sur ce cercle. **Annonce** ne s'envoie que depuis le cercle racine, par un coordinateur, à toutes les personnes qui suivent l'organisation. Voir [Tensions](../tension.md).

## Entreprise hiérarchique classique

Northwind Logistique a une équipe de direction et des services, chacun avec un responsable.

```mermaid
graph TD
  root(("Northwind")) --> mgmt(("Direction"))
  root --> sales(("Ventes"))
  root --> ops(("Opérations"))
  root --> hr(("RH, Secret"))
  mgmt --> ceo["PDG (Coordinateur)"]
  sales --> shead["Directeur commercial (Coordinateur)"]
  sales --> rep["Commercial (Pair)"]
  ops --> ohead["Directeur des opérations (Coordinateur)"]
  ops --> planner["Planificateur (Pair)"]
  hr --> hrm["Responsable RH (Coordinateur)"]
```

| Réglage | Valeur |
|---|---|
| Gouvernance | **Coordinated** dans tous les cercles |
| Visibilité | Organisation **Private** ; **RH** **Secret** |
| Qui coordonne | Un responsable par service ; le PDG dans le cercle racine, qui gère aussi les invitations |
| Types de tension | **Opérationnel** pour le travail, **Question / Aide** pour les questions aux autres services, **Alerte** pour les incidents |

## Startup à plat

Pixel Forge, ce sont huit personnes qui construisent toutes le produit. Les fondateurs gardent le cercle racine ; les cercles de travail sont ouverts à tous ceux qui y tiennent un rôle.

```mermaid
graph TD
  root(("Pixel Forge")) --> founders["Fondateur (Coordinateur)"]
  root --> build(("Produit"))
  root --> grow(("Croissance"))
  build --> dev["Développeur (Pair)"]
  build --> designer["Designer (Pair)"]
  grow --> marketing["Marketing (Pair)"]
  grow --> sales["Ventes (Pair)"]
```

| Réglage | Valeur |
|---|---|
| Gouvernance | **Agile** dans **Produit** et **Croissance**, pour que chaque titulaire de rôle puisse les modifier |
| Visibilité | Organisation **Private** ; tous les cercles **Private** |
| Qui coordonne | Les fondateurs, dans le cercle racine ; ils couvrent les sous-cercles, qui n'ont pas de rôle de coordinateur |
| Types de tension | **Opérationnel** pour presque tout, **Gouvernance** pour remodeler cercles et rôles |

!!! tip "Astuce"
    Dans un cercle **Agile**, créer des projets, des étiquettes et des modèles demande toujours un rôle de coordinateur. Voir [Que puis-je faire ?](../start/what-can-i-do.md)

## Association

La Banque alimentaire Rive Droite a un bureau de bénévoles et des équipes autour de chaque activité.

```mermaid
graph TD
  root(("Banque alimentaire Rive Droite")) --> board(("Bureau"))
  root --> collect(("Collecte"))
  root --> dist(("Distribution"))
  root --> comms(("Communication"))
  board --> chair["Président (Coordinateur)"]
  board --> treasurer["Trésorier (Pair)"]
  board --> secretary["Secrétaire (Pair)"]
  collect --> ccoord["Responsable d'équipe (Coordinateur)"]
  collect --> volunteer["Bénévole (Pair)"]
  dist --> dcoord["Responsable d'équipe (Coordinateur)"]
  comms --> editor["Rédacteur de la lettre d'information (Pair)"]
```

| Réglage | Valeur |
|---|---|
| Gouvernance | **Coordinated** pour **Bureau** ; **Agile** pour les cercles d'activité |
| Visibilité | Organisation **Public** ; **Bureau** **Private** |
| Qui coordonne | Le président dans le cercle racine ; un responsable d'équipe par activité |
| Types de tension | **Annonce** pour les nouvelles destinées aux soutiens qui suivent l'organisation, **Alerte** pour les appels urgents aux bénévoles, **Question / Aide** pour les questions |
| Paramètres de l'organisation | **Les utilisateurs peuvent rejoindre cette organisation** activé, pour que les nouveaux bénévoles puissent demander à entrer ; **Les invités peuvent créer des tensions** activé |

## Coopérative, sociocratie et holacratie { #cooperative-sociocracy-and-holacracy }

Les Communs est une coopérative de travail organisée en cercles imbriqués : chaque cercle décide dans son propre domaine, et un rôle de lien fait circuler les sujets entre un cercle et son cercle parent.

```mermaid
graph TD
  root(("Les Communs")) --> general(("Cercle général"))
  general --> facilitator["Facilitateur (Coordinateur)"]
  general --> prod(("Production"))
  general --> fin(("Finance"))
  general --> members(("Sociétaires"))
  prod --> plink["Premier lien (Coordinateur)"]
  prod --> rep["Second lien (Pair)"]
  prod --> worker["Salarié (Pair)"]
  fin --> flink["Premier lien (Coordinateur)"]
  fin --> accountant["Comptable (Pair)"]
  members --> mlink["Premier lien (Coordinateur)"]
  members --> onboarding["Accueil (Pair)"]
```

| Réglage | Valeur |
|---|---|
| Gouvernance | À la manière de l'[holacratie](../glossary.md#holacracy) : **Coordinated**, le premier lien est le coordinateur. À la manière de la [sociocratie](../glossary.md#sociocracy) : **Agile**, tous les rôles d'un cercle ont une autorité égale |
| Visibilité | Organisation **Private**, ou **Public** pour une coopérative qui publie sa structure |
| Qui coordonne | Un premier lien par cercle ; le facilitateur dans le cercle général |
| Types de tension | **Gouvernance** pour les rôles et les mandats, **Opérationnel** pour le travail, **Question / Aide** entre cercles |
| Rôles | Seconds liens et facilitateurs en **Modèles de Rôles**, réutilisés dans chaque cercle |

!!! tip "Rôles de lien"
    Une personne peut tenir des rôles dans plusieurs cercles. Pour un double lien sociocratique, la même personne tient un rôle dans un cercle et un autre dans son cercle parent.

## Communauté open source

Le projet Lumen est une bibliothèque open source avec des mainteneurs et des contributeurs.

```mermaid
graph TD
  root(("Lumen")) --> core(("Cœur"))
  root --> docs(("Documentation"))
  root --> community(("Communauté"))
  root --> security(("Sécurité, Secret"))
  root --> lead["Responsable du projet (Coordinateur)"]
  core --> maintainer["Mainteneur (Coordinateur)"]
  core --> reviewer["Relecteur (Pair)"]
  docs --> writer["Rédacteur de documentation (Pair)"]
  community --> moderator["Modérateur (Coordinateur)"]
  security --> responder["Référent sécurité (Coordinateur)"]
```

| Réglage | Valeur |
|---|---|
| Gouvernance | **Coordinated** pour **Cœur** et **Sécurité** ; **Agile** pour **Documentation** et **Communauté** |
| Visibilité | Organisation **Public** ; **Sécurité** **Secret** pour les signalements de vulnérabilités |
| Qui coordonne | Le responsable du projet dans le cercle racine ; les mainteneurs dans **Cœur** |
| Types de tension | **Opérationnel** pour les bugs et les fonctionnalités, **Question / Aide** pour les questions des utilisateurs, **Annonce** pour les versions |
| Paramètres de l'organisation | **Les utilisateurs peuvent rejoindre cette organisation** et **Les invités peuvent créer des tensions** activés |
| Modèles | **Modèles de Tensions** pour les rapports de bug et les demandes de fonctionnalité ; **N'autoriser que les tensions basées sur des modèles** si vous voulez que chaque signalement les suive |

## Première semaine, quel que soit le type

1. Jour 1 : choisissez la structure la plus proche ci-dessus et créez la racine et ses premiers cercles. Voir le [Démarrage rapide](../start/quickstart.md).
2. Jour 2 : réglez le mode de gouvernance et la visibilité de chaque cercle.
3. Jour 3 : créez les rôles de coordinateur, puis invitez leurs titulaires. Voir [Invitations et adhésion](../invitations.md).
4. Jour 4 : réglez les paramètres de l'organisation et les étiquettes.
5. Jour 5 : ouvrez les premières tensions et laissez la structure évoluer.

[Créez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
