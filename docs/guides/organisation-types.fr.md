---
title: Holacratie, sociocratie, coopératives et associations
description: "Huit modèles d'organisation pour Fractale – de l'équipe à plat à l'holacratie et la sociocratie – avec cercles, modèles de rôles, tensions et projets."
---

# Structures d'organisation dans Fractale : holacratie, sociocratie, coopérative, association

<div class="f6n-hero f6n-green">
--8<-- "g-types.html"
</div>

Quand vous créez une organisation dans Fractale, vous n'avez pas besoin d'inventer vos [cercles](../glossary.md#circle), vos [rôles](../glossary.md#role), vos formulaires et vos tableaux en partant de zéro. Cette page propose une **typologie de huit modèles d'organisation de départ** – de l'équipe à plat à l'[holacratie](../glossary.md#holacracy), la [sociocratie](../glossary.md#sociocracy), la coopérative ou la communauté ouverte. Chaque modèle traduit un mode d'organisation réel en briques Fractale prêtes à l'emploi : cercles de départ, réglages, [terminologie personnalisée](../settings.md#terminology), **Modèles de Rôles**, **Modèles de Tensions**, **Modèles de Projets** et **Etiquettes**.

| Modèle | Gouvernance | Rituels et tableaux inclus | Convient à |
|---|---|---|---|
| [Équipe à plat](#flat) | Un seul cercle **Coordinated** | Propositions de projet, retours entre pairs, tableau simple | Petite équipe, studio ou jeune entreprise |
| [Pyramide](#pyramid) | Tous les cercles en **Coordinated**, un responsable chacun | Demandes d'arbitrage, demandes inter-services, suivi avec validation | Activité stable avec responsables identifiés |
| [Association et coopérative](#assembly-and-board) | Conseil **Coordinated**, cercles d'activité **Agile** | Résolutions d'AG, appels à bénévoles, tableaux événement et conseil | Associations, clubs, coopératives |
| [Équipes autonomes](#self-managing-teams) | Équipes **Agile** autour d'un centre **Coordinated** | Décisions d'équipe, demandes de support, tableaux équipe et guichet | Nombreuses unités locales autonomes |
| [Façon holacratie](#holacracy) | Cercles **Coordinated** imbriqués à mandats écrits | Propositions de gouvernance, réunions tactiques, tableaux dédiés | Équipes qui mettent chaque responsabilité par écrit |
| [Façon sociocratie](#sociocracy) | Tous les cercles en **Agile**, autorité égale | Propositions au consentement, réunions de cercle, élections sans candidat | Coopératives, collectifs, écoles |
| [Squads et chapitres](#squads-and-chapters) | Squads **Agile** + chapitres métier **Coordinated** | User stories, blocages, RFC de chapitre, tableaux sprint et métier | Organisations produit et logiciel |
| [Communauté ouverte](#open-community) | Comité de pilotage et groupes thématiques **Coordinated** | Bugs/RFC, votes au consensus paresseux, tableaux tri et feuille de route | Projets ouverts, réseaux de bénévoles |

Prenez le modèle le plus simple qui correspond à votre fonctionnement actuel ; vous ferez évoluer cercles, rôles et modèles au fil du temps avec des [tensions de gouvernance](../tension.md#governance-tensions). Sept autres structures sont résumées dans [Autres structures](#other-structures).

## Ce que contient chaque modèle { #how-to-read }

Chaque modèle combine six briques Fractale configurées dans **Paramètres** (voir [Paramètres de l'organisation](../settings.md#templates)) :

1. **Paramètres et terminologie** – options d'accès (**Les utilisateurs peuvent rejoindre cette organisation**, **Les invités peuvent créer des tensions**, **N'autoriser que les tensions basées sur des modèles**), et vocabulaire optionnel pour **Tension** et **Mandat**.
2. **Cercles et rôles de départ** – l'arborescence initiale de cercles (mode de gouvernance de chacun) et leurs premiers rôles.
3. **Etiquettes** – étiquettes colorées définies sur le cercle racine et héritées par tous les sous-cercles.
4. **Modèles de Rôles** – rôles réutilisables (nom, [autorité](../circle.md#authority) et [mandat](../glossary.md#mandate) écrit) hérités partout.
5. **Modèles de Tensions** – formulaires pré-remplis (type, rubriques, étiquette par défaut, option **Récursif** activée) qui traduisent les réunions, votes ou demandes propres à chaque méthode.
6. **Modèles de Projets** – dispositions de colonnes kanban réutilisables (option **Récursif** activée) adaptées au suivi de ce type d'organisation.

<div class="f6s-legend" aria-label="Légende des schémas">
  <span><i class="f6s-dot f6s-dot-circle"></i> Cercle (trait plein)</span>
  <span><i class="f6s-dot f6s-dot-coord"></i> Rôle Coordinateur</span>
  <span><i class="f6s-dot f6s-dot-peer"></i> Rôle Pair</span>
  <span><i class="f6s-line"></i> Cercles qui travaillent ensemble, dans les deux sens</span>
</div>

!!! note "La visibilité est un choix à part"
    Un modèle règle la façon dont les cercles décident, pas qui peut les voir. Chaque modèle fonctionne dans une organisation publique ou privée, et n'importe quel cercle peut être masqué au reste de l'organisation pour les sujets sensibles. Voir [Qui voit quoi](organisation-layout.md#who-sees-what). L'option **Les utilisateurs peuvent rejoindre cette organisation** concerne les organisations publiques.

!!! note "Ce que Fractale n'automatise pas"
    Fractale garde une gouvernance légère : il n'intègre ni décompte de vote, ni moteur d'élection, ni tour de consentement, ni rôle de lien/représentant dédié, et un cercle n'a qu'un seul parent. Les modèles prennent en charge ces rituels grâce aux **Modèles de Tensions** et aux conventions d'équipe, puis un coordinateur clique sur **Publier** pour appliquer un changement de rôle ou de mandat. Dans un cercle **Agile**, chaque rôle peut publier un changement de gouvernance, tandis que créer des projets, étiquettes et modèles demande toujours un coordinateur ou un [propriétaire](../glossary.md#owner).

## Équipe à plat { #flat }

Aucun niveau d'encadrement : un seul espace commun où chacun propose des projets et forme des équipes temporaires sur des tableaux.

--8<-- "s-flat.html"

**Principe** : tout le monde siège au même niveau ; chacun rejoint les projets qui ont du sens et l'équipe se défait une fois le travail livré. Un projet qui a une fin vit sur un tableau kanban plutôt que dans un cercle permanent (voir [Avez-vous déjà besoin de cercles ?](organisation-layout.md#when-to-add-circles)). Référence : [Valve, Handbook for New Employees](https://cdn.akamai.steamstatic.com/apps/valve/Valve_NewEmployeeHandbook.pdf) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | **Tension** → *Sujet* · **Mandat** → *Règles du jeu* (facultatif) |
| **Cercles de départ** | **Organisation** (`Coordinated`) : Fondateur (`Coordinateur`), Membre de l'équipe (`Pair`) |
| **Etiquettes** | `Proposition`, `En cours`, `Bloqué`, `Décision` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Membre de l'équipe** (`Pair`) | Raison d’être : proposer, rejoindre et livrer des projets entre pairs. Responsabilités : tenir les tableaux à jour, partager avancées et blocages. |
| **Modèle de Tension** | **Proposition de projet** (`Opérationnel`, récursif) | Rubriques : *Objectif · Pourquoi maintenant · Qui souhaite rejoindre · Périmètre* · Étiquette : `Proposition` |
| **Modèle de Tension** | **Retour entre pairs** (`Question / Aide`, récursif) | Rubriques : *Contexte · Ce qui a bien fonctionné · Ce qu'on ajuste* |
| **Modèle de Projet** | **Flux projet** (récursif) | Colonnes : `Proposition` → `Actif` → `Livré` (cocher **Autoriser les pairs à modifier** sur chaque tableau) |

**Ce qui reste une convention d'équipe** : le nombre de volontaires nécessaire pour lancer un projet et le rythme des retours entre pairs.

## Pyramide { #pyramid }

Hiérarchie fonctionnelle classique : des services spécialisés sous une direction, un responsable par unité, une escalade claire.

--8<-- "s-pyramid.html"

**Principe** : les personnes sont regroupées par métier (opérations, commerce, finance, RH). Chaque service a un responsable qui assure le lien unique avec la direction et valide les décisions de son périmètre. Références : [Organizational structure](https://en.wikipedia.org/wiki/Organizational_structure) · [Fayolisme](https://en.wikipedia.org/wiki/Fayolism) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | **Tension** → *Ticket* · **Mandat** → *Charte* (facultatif) |
| **Cercles de départ** | **Organisation** (`Coordinated`) : Direction générale (`Coordinateur`)<br>↳ **Service A** (`Coordinated`) : Responsable de service (`Coordinateur`), Spécialiste (`Pair`)<br>↳ **Service B** (`Coordinated`) : Responsable de service (`Coordinateur`), Spécialiste (`Pair`)<br>↳ **Service C** (`Coordinated`) : Responsable de service (`Coordinateur`), Spécialiste (`Pair`) |
| **Etiquettes** | `Validation`, `Inter-services`, `Incident`, `Bloqué` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Responsable de service** (`Coordinateur`) | Raison d’être : planifier, coordonner et atteindre les objectifs du service. Responsabilités : répartir la charge, valider les changements, escalader les blocages. |
| **Modèle de Rôle** | **Spécialiste** (`Pair`) | Raison d’être : réaliser le travail dans le périmètre du service. Responsabilités : exécuter les tâches, signaler risques et dépendances. |
| **Modèle de Tension** | **Demande d'arbitrage** (`Gouvernance`, récursif) | Rubriques : *Contexte · Options étudiées · Recommandation · Validation attendue* · Étiquette : `Validation` |
| **Modèle de Tension** | **Demande inter-services** (`Question / Aide`, récursif) | Rubriques : *Service demandeur · Livrable attendu · Échéance · Priorité* · Étiquette : `Inter-services` |
| **Modèle de Tension** | **Déclaration d'incident** (`Alerte`, récursif) | Rubriques : *Impact · Pilote · Mesure immédiate · Cause racine* · Étiquette : `Incident` |
| **Modèle de Projet** | **Suivi de service** (récursif) | Colonnes : `Entrée` → `Validé` → `En cours` → `Revue` → `Terminé` |

**Ce qui reste une convention d'équipe** : les liens hiérarchiques individuels (Fractale connaît des coordinateurs de cercle, pas des supérieurs de personne à personne) et les budgets.

## Association et coopérative { #assembly-and-board }

Les membres élisent un conseil qui pilote l'organisation ; des cercles d'activité font vivre le quotidien avec salariés et bénévoles.

--8<-- "s-assembly.html"

**Principe** : tous les membres réunis en assemblée générale (un membre, une voix) votent les orientations, les comptes et le conseil d'administration ; le conseil gère les affaires courantes et soutient les équipes d'activité. Références : [Identité coopérative](https://ica.coop/en/cooperatives/cooperative-identity) (en anglais) · [Instances dirigeantes d'une association](https://www.service-public.gouv.fr/particuliers/vosdroits/F1121).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Activé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | **Tension** → *Sujet* · **Mandat** → *Statuts* (facultatif) |
| **Cercles de départ** | **Organisation** (`Coordinated`) : Présidence (`Coordinateur`)<br>↳ **Conseil d'administration** (`Coordinated`) : Trésorerie (`Pair`), Secrétariat (`Pair`), Membre du conseil (`Pair`)<br>↳ **Activité A** (`Agile`) : Responsable d'équipe (`Coordinateur`), Bénévole (`Pair`)<br>↳ **Activité B** (`Agile`) : Responsable d'équipe (`Coordinateur`), Bénévole (`Pair`) |
| **Etiquettes** | `Assemblée`, `Budget`, `Bénévoles`, `Événement` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Membre du conseil** (`Pair`) | Raison d’être : piloter l'organisation entre deux assemblées et représenter les membres. Responsabilités : préparer le budget, suivre les activités. |
| **Modèle de Rôle** | **Responsable d'équipe** (`Coordinateur`) | Raison d’être : animer un cercle d'activité et accueillir les bénévoles. Responsabilités : organiser les tâches, informer le conseil. |
| **Modèle de Rôle** | **Bénévole** (`Pair`) | Raison d’être : contribuer à l'activité du cercle. Responsabilités : prendre des tâches, partager l'avancement. |
| **Modèle de Tension** | **Résolution d'AG** (`Gouvernance`, récursif) | Rubriques : *Résolution · Exposé · Quorum · Vote (Pour / Contre / Abstention) · Décision* · Étiquette : `Assemblée` |
| **Modèle de Tension** | **Réunion du conseil** (`Opérationnel`, sur le Conseil) | Rubriques : *Ordre du jour · Point budget et activités · Décisions · Prochaine séance* |
| **Modèle de Tension** | **Appel à bénévoles** (`Alerte`, récursif) | Rubriques : *Activité · Besoins · Date et lieu · Comment participer* · Étiquette : `Bénévoles` |
| **Modèle de Tension** | **Actualité de l'organisation** (`Annonce`, sur la racine) | Rubriques : *Résumé · Détails · Comment s'impliquer* |
| **Modèle de Projet** | **Événement et activité** (récursif) | Colonnes : `Idées` → `Planifié` → `Besoin bénévoles` → `Terminé` |
| **Modèle de Projet** | **Décisions du conseil** (sur le Conseil) | Colonnes : `À discuter` → `Voté` → `En action` → `Clôturé` |

**Ce qui reste une convention d'équipe** : la tenue du vote en assemblée générale, le contrôle du quorum et la durée des mandats ; consignez chaque résolution adoptée dans une tension sur le cercle racine.

## Équipes autonomes { #self-managing-teams }

Des équipes de terrain autonomes décident de tout leur travail ; un petit centre de services les soutient à la demande (modèle « pêche »).

--8<-- "s-teams.html"

**Principe** : la périphérie dirige et le centre sert la périphérie. Chaque équipe locale gère elle-même son planning, ses recrutements et ses clients sans chef, sollicite un centre léger pour l'administratif et s'appuie sur un coach qui conseille sans décider. Références : [Buurtzorg – Our story](https://www.buurtzorg.com/our-story) · [Peach Organization (S3)](https://patterns.sociocracy30.org/peach-organization.html) · [Cell Structure Design](https://betacodex.org/the-betacodex/laws-and-concepts/cell-structure-design) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | Par défaut (**Tension** / **Mandat**) |
| **Cercles de départ** | **Organisation** (`Coordinated`)<br>↳ **Équipe A** (`Agile`) : Membre de l'équipe (`Pair`) ×3<br>↳ **Équipe B** (`Agile`) : Membre de l'équipe (`Pair`) ×3<br>↳ **Centre de services** (`Coordinated`) : Responsable des services (`Coordinateur`), Administration (`Pair`)<br>↳ **Coaching** (`Coordinated`) : Coach (`Pair`) |
| **Etiquettes** | `Conseil`, `Support`, `Décision équipe`, `Scission` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Membre de l'équipe** (`Pair`) | Raison d’être : servir les bénéficiaires locaux et cogérer l'équipe. Responsabilités : partager le planning, répartir les tâches de gestion, décider en équipe. |
| **Modèle de Rôle** | **Coach** (`Pair`) | Raison d’être : aider les équipes à régler leurs tensions et gagner en autonomie sans décider à leur place. Domaines : accompagnement seul (aucune autorité opérationnelle). |
| **Modèle de Tension** | **Décision d'équipe** (`Gouvernance`, récursif) | Rubriques : *Situation · Proposition · Avis et objections des pairs · Décision retenue* · Étiquette : `Décision équipe` |
| **Modèle de Tension** | **Demande de support** (`Question / Aide`, récursif) | Rubriques : *Équipe · Besoin adressé au centre de services · Urgence · Contexte* · Étiquette : `Support` |
| **Modèle de Tension** | **Rétrospective d'équipe** (`Opérationnel`, récursif) | Rubriques : *Ce qui a bien marché · Frictions · Ajustements à tester* |
| **Modèle de Projet** | **Opérations d'équipe** (récursif) | Colonnes : `Nouveau` → `Pris en charge` → `En cours` → `Terminé` |
| **Modèle de Projet** | **Guichet services** (sur Centre de services) | Colonnes : `Demandé` → `En cours` → `En attente` → `Résolu` |

**Ce qui reste une convention d'équipe** : faire tourner les tâches de gestion dans chaque équipe pour éviter un chef caché, et convenir que les propriétaires n'interviennent pas au-dessus des équipes.

## Cercles de rôles, façon holacratie { #holacracy }

L'autorité appartient à des rôles écrits dans des cercles imbriqués, mis à jour par des réunions de gouvernance et des réunions tactiques.

--8<-- "s-holacracy.html"

**Principe** : chaque rôle a par écrit une raison d'être, des domaines (contrôle exclusif) et des responsabilités (activités récurrentes) ; son titulaire décide librement dans ce mandat, et un leader de cercle attribue les rôles et les priorités. Références : [Constitution Holacracy v5.0](https://www.holacracy.org/constitution/5-0/) · [How Holacracy works](https://www.holacracy.org/how-it-works/) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | Par défaut (**Tension** / **Mandat**) |
| **Cercles de départ** | **Organisation** (`Coordinated`) : Leader de cercle (`Coordinateur`), Facilitateur (`Pair`), Secrétaire (`Pair`)<br>↳ **Cercle A** (`Coordinated`) : Leader de cercle (`Coordinateur`), Facilitateur (`Pair`), Secrétaire (`Pair`), Rôles métier (`Pair`)<br>↳ **Cercle B** (`Coordinated`) : Leader de cercle (`Coordinateur`), Facilitateur (`Pair`), Secrétaire (`Pair`), Rôles métier (`Pair`) |
| **Etiquettes** | `Gouvernance`, `Tactique`, `Politique`, `Indicateur` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Leader de cercle** (`Coordinateur`) | Raison d’être : porter la raison d'être globale du cercle. Responsabilités : attribuer les rôles, fixer les priorités, répartir les ressources. |
| **Modèle de Rôle** | **Facilitateur** (`Pair`) | Raison d’être : faire respecter le cadre des réunions tactiques et de gouvernance. Responsabilités : animer les tours, tester les objections. |
| **Modèle de Rôle** | **Secrétaire** (`Pair`) | Raison d’être : garder la mémoire écrite du cercle. Responsabilités : planifier les réunions, consigner les décisions, interpréter les politiques. |
| **Modèle de Tension** | **Proposition de gouvernance** (`Gouvernance`, récursif) | Rubriques : *Tension · Proposition (rôle ou politique) · Questions de clarification · Réactions · Objections et intégration* · Étiquette : `Gouvernance` |
| **Modèle de Tension** | **Réunion tactique** (`Opérationnel`, récursif) | Rubriques : *Tour d'ouverture · Listes de contrôle · Indicateurs · Point projets · Ordre du jour et actions · Clôture* · Étiquette : `Tactique` |
| **Modèle de Tension** | **Demande à un rôle** (`Opérationnel`, récursif) | Rubriques : *Rôle sollicité · Prochaine action ou projet attendu · Contexte* |
| **Modèle de Projet** | **Projets tactiques** (récursif) | Colonnes : `En attente` → `Prochaine action` → `En cours` → `Terminé` |
| **Modèle de Projet** | **File de gouvernance** (récursif) | Colonnes : `Tensions` → `Proposition` → `En revue` → `Adopté` |

**Ce qui reste une convention d'équipe** : Fractale n'a pas encore de rôle de représentant/lien dédié (les membres d'un sous-cercle envoient des tensions au cercle parent, ou y tiennent un rôle Pair) ; les élections et tours d'objections se font dans la tension avant que le leader de cercle ne clique sur **Publier**.

## Cercles au consentement, façon sociocratie { #sociocracy }

Des cercles semi-autonomes à autorité égale, qui décident par consentement et font circuler les retours entre niveaux.

--8<-- "s-sociocracy.html"

**Principe** : chaque cercle porte un but et un domaine clairs et décide par consentement (absence d'objection argumentée). En sociocratie, les cercles partagent aussi des membres avec leur cercle parent pour garder une boucle de rétroaction dans les deux sens. Références : [Sociocracy basics](https://www.sociocracyforall.org/sociocracy/) · [Circle structure](https://www.sociocracyforall.org/organizational-circle-structure-in-sociocracy/) · [Consent decision-making](https://www.sociocracyforall.org/consent-decision-making/) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Agile** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | **Tension** → *Proposition* · **Mandat** → *Domaine* (facultatif) |
| **Cercles de départ** | **Cercle général** (`Agile`) : Membre du cercle (`Pair`) ×3<br>↳ **Cercle mission** (`Agile`) : Membre du cercle (`Pair`) ×2<br>↳ **Cercle A** (`Agile`) : Leader (`Pair`), Facilitateur (`Pair`), Secrétaire (`Pair`), Membre du cercle (`Pair`)<br>↳ **Cercle B** (`Agile`) : Leader (`Pair`), Facilitateur (`Pair`), Secrétaire (`Pair`), Membre du cercle (`Pair`) |
| **Etiquettes** | `Consentement`, `Élection`, `Révision`, `Politique` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Leader** (`Pair`) | Raison d’être : coordonner les opérations dans le cadre des politiques du cercle. Responsabilités : garder la vue d'ensemble, préparer les réunions avec le Facilitateur. |
| **Modèle de Rôle** | **Facilitateur** (`Pair`) | Raison d’être : garantir l'équité des tours de parole et du consentement. Responsabilités : guider les tours, tester et intégrer les objections. |
| **Modèle de Rôle** | **Secrétaire** (`Pair`) | Raison d’être : garder la mémoire du cercle accessible. Responsabilités : consigner décisions et dates de révision, tenir le journal du cercle. |
| **Modèle de Rôle** | **Membre du cercle** (`Pair`) | Raison d’être : contribuer au but du cercle et participer aux décisions par consentement. Responsabilités : participer aux tours, relire les propositions. |
| **Modèle de Tension** | **Proposition au consentement** (`Gouvernance`, récursif) | Rubriques : *Proposition · Questions de clarification · Réactions rapides · Tour de consentement et objections · Décision et date de révision* · Étiquette : `Consentement` |
| **Modèle de Tension** | **Réunion de cercle** (`Opérationnel`, récursif) | Rubriques : *Tour d'ouverture · Points admin et compte rendu · Consentement à l'ordre du jour · Sujets · En attente · Clôture* |
| **Modèle de Tension** | **Élection sans candidat** (`Gouvernance`, récursif) | Rubriques : *Rôle et durée · Critères · Nominations et motifs · Tour d'ajustement · Consentement* · Étiquette : `Élection` |
| **Modèle de Projet** | **Suivi de cercle** (récursif) | Colonnes : `En attente` → `Proposition` → `Tour de consentement` → `Actif` → `Évalué` |

**Ce qui reste une convention d'équipe** : Fractale n'a pas encore de rôle de lien/délégué dédié (pour relier deux cercles aujourd'hui, donnez à un membre un rôle Pair dans chacun) ; convenez de ne cliquer sur **Publier** qu'une fois le consentement obtenu, puisque chaque rôle d'un cercle **Agile** peut publier.

## Squads et chapitres { #squads-and-chapters }

Des squads produit pluridisciplinaires livrent en autonomie pendant que des chapitres métier partagent pratiques et accompagnement.

--8<-- "s-squads.html"

**Principe** : chaque **Squad** est une petite équipe pluridisciplinaire qui possède une partie du produit (son Product owner ordonne les priorités ; la squad choisit comment construire). Chaque **Chapitre** réunit les personnes d'un même métier entre squads pour harmoniser les pratiques et accompagner les progressions. Références : [Scaling Agile @ Spotify](https://blog.crisp.se/wp-content/uploads/2012/11/SpotifyScaling.pdf) · [Le Guide Scrum](https://scrumguides.org/scrum-guide.html) · [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Désactivé · **Les invités peuvent créer des tensions** : Activé |
| **Terminologie** | **Tension** → *Ticket* · **Mandat** → *Charte* (facultatif) |
| **Cercles de départ** | **Organisation** (`Coordinated`)<br>↳ **Squad A** (`Agile`) : Product owner (`Coordinateur`), Membre de la squad (`Pair`) ×3<br>↳ **Squad B** (`Agile`) : Product owner (`Coordinateur`), Membre de la squad (`Pair`) ×3<br>↳ **Chapitre A** (`Coordinated`) : Responsable de chapitre (`Coordinateur`), Membre du chapitre (`Pair`) ×2<br>↳ **Chapitre B** (`Coordinated`) : Responsable de chapitre (`Coordinateur`), Membre du chapitre (`Pair`) ×2 |
| **Etiquettes** | `Fonctionnalité`, `Bug`, `Blocage`, `RFC`, `Dette technique` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Product owner** (`Coordinateur`) | Raison d’être : maximiser la valeur produit livrée par la squad. Responsabilités : tenir le backlog, clarifier les priorités, synchroniser la feuille de route. |
| **Modèle de Rôle** | **Responsable de chapitre** (`Coordinateur`) | Raison d’être : faire progresser le métier et accompagner les membres entre squads. Responsabilités : animer les standards, accompagner les parcours. |
| **Modèle de Rôle** | **Membre de la squad** (`Pair`) | Raison d’être : concevoir, développer, tester et livrer dans la squad. Responsabilités : livrer les stories, signaler les blocages. |
| **Modèle de Rôle** | **Membre du chapitre** (`Pair`) | Raison d’être : contribuer aux pratiques métier communes. Responsabilités : relire les RFC, partager les retours d'expérience. |
| **Modèle de Tension** | **Story produit** (`Opérationnel`, récursif) | Rubriques : *Objectif utilisateur · Critères d'acceptation · Dépendances · Liens* · Étiquette : `Fonctionnalité` |
| **Modèle de Tension** | **Blocage inter-squads** (`Alerte`, récursif) | Rubriques : *Squad bloquée · Squad bloquante · Impact · Piste de déblocage* · Étiquette : `Blocage` |
| **Modèle de Tension** | **RFC de chapitre** (`Gouvernance`, sur les Chapitres) | Rubriques : *Contexte · Proposition · Compromis · Plan d'adoption* · Étiquette : `RFC` |
| **Modèle de Tension** | **Rétrospective** (`Opérationnel`, récursif) | Rubriques : *À garder · À arrêter · À tester · Actions* |
| **Modèle de Projet** | **Sprint squad** (récursif) | Colonnes : `Backlog` → `Prêt` → `En cours` → `En revue` → `Terminé` |
| **Modèle de Projet** | **Feuille de route chapitre** (sur les Chapitres) | Colonnes : `Proposé` → `En essai` → `Adopté` |

**Ce qui reste une convention d'équipe** : chaque personne tient deux rôles (un dans sa Squad, un dans son Chapitre) puisqu'un cercle n'a qu'un seul parent ; pour une matrice classique fonction/projet, mettez les fonctions en cercles et chaque projet dans un tableau avec des **Collaborateurs**.

## Communauté ouverte { #open-community }

Ouverte aux contributeurs extérieurs : les droits se gagnent en contribuant, et les groupes thématiques possèdent leur périmètre.

--8<-- "s-community.html"

**Principe** : le travail se fait en public. Chacun peut entrer comme invité pour signaler un bug ou poser une question ; les contributeurs gagnent les rôles de relecteur puis de mainteneur dans les groupes thématiques, la plupart des choix passent par consensus paresseux (`+1` / `0` / `-1`), et seuls les blocages remontent au comité de pilotage. Références : [How the ASF works](https://www.apache.org/foundation/how-it-works/) · [Gouvernance de Kubernetes](https://github.com/kubernetes/community/blob/master/governance.md) (en anglais).

**Paramètres et cercles de départ**

| Élément | Configuration |
|---|---|
| **Racine et accès** | Racine : **Coordinated** · **Les utilisateurs peuvent rejoindre cette organisation** : Activé · **Les invités peuvent créer des tensions** : Activé · **N'autoriser que les tensions basées sur des modèles** : Activé |
| **Terminologie** | **Tension** → *Ticket* · **Mandat** → *Charte* (facultatif) |
| **Cercles de départ** | **Organisation** (`Coordinated`) : Membre du comité de pilotage (`Coordinateur`) ×3<br>↳ **Groupe A** (`Coordinated`) : Mainteneur (`Coordinateur`), Relecteur (`Pair`) ×2<br>↳ **Groupe B** (`Coordinated`) : Mainteneur (`Coordinateur`), Relecteur (`Pair`) ×2 |
| **Etiquettes** | `Bug`, `RFC`, `Premier pas`, `Vote`, `Version` |

**Modèles inclus**

| Type | Modèle | Détails |
|---|---|---|
| **Modèle de Rôle** | **Membre du pilotage** (`Coordinateur`) | Raison d’être : veiller à la santé, aux biens et à la charte de la communauté. Responsabilités : trancher les escalades, encadrer les élections. |
| **Modèle de Rôle** | **Mainteneur** (`Coordinateur`) | Raison d’être : porter la feuille de route et la qualité d'un groupe thématique. Responsabilités : trier les tickets, parrainer les nouveaux relecteurs, valider les versions. |
| **Modèle de Rôle** | **Relecteur** (`Pair`) | Raison d’être : relire les contributions et guider les nouveaux venus. Responsabilités : trier, faire des retours, accompagner les contributeurs. |
| **Modèle de Tension** | **Rapport de bug** (`Opérationnel`, récursif) | Rubriques : *Étapes pour reproduire · Attendu · Observé · Environnement / version* · Étiquette : `Bug` |
| **Modèle de Tension** | **Amélioration / RFC** (`Opérationnel`, récursif) | Rubriques : *Problème · Proposition · Alternatives · Impact migration* · Étiquette : `RFC` |
| **Modèle de Tension** | **Vote consensus paresseux** (`Gouvernance`, récursif) | Rubriques : *Proposition · Votes (+1 / 0 / -1 argumenté) · Date de clôture* · Étiquette : `Vote` |
| **Modèle de Tension** | **Notes de version** (`Annonce`, sur la racine) | Rubriques : *Points forts · Changements incompatibles · Contributeurs* · Étiquette : `Version` |
| **Modèle de Projet** | **Tri des tickets** (récursif) | Colonnes : `Tri` → `Accepté` → `En cours` → `En revue` → `Publié` |
| **Modèle de Projet** | **Feuille de route** (sur la racine) | Colonnes : `RFC` → `Planifié` → `En cours` → `Livré` |

**Ce qui reste une convention d'équipe** : l'échelle de confiance (un coordinateur invite un [invité](../glossary.md#guest) actif sur un rôle de Relecteur ou de Mainteneur) et les groupes de travail transverses (portés par un tableau dans le cercle racine avec des **Collaborateurs**).

## Autres structures { #other-structures }

Sept autres structures que vous pouvez rencontrer, et le modèle ci-dessus qui s'en rapproche le plus.

| Structure | En une phrase | Correspondance dans Fractale | Référence |
|---|---|---|---|
| Matrice | Chaque personne répond à deux responsables, en général fonction et projet | [Squads et chapitres](#squads-and-chapters) : des cercles pour les fonctions, un tableau avec **Collaborateurs** par projet | [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) |
| Équipe d'équipes | Plusieurs petites équipes construisent un même produit avec un seul product owner et un backlog partagé | [Squads et chapitres](#squads-and-chapters) : un cercle produit contenant des cercles d'équipe **Agile** et un tableau backlog partagé | [LeSS](https://less.works/less/framework) |
| Quatre types d'équipes | Des équipes produit soutenues par des équipes plateforme, facilitation et spécialistes | Un cercle par équipe, son type indiqué dans sa **Raison d’être** | [Team Topologies](https://teamtopologies.com/key-concepts) |
| Marché interne | De très petites unités tiennent leurs comptes et s'achètent et se vendent des services | [Équipes autonomes](#self-managing-teams) avec un coordinateur par unité ; prix et comptes restent hors de Fractale | [Amoeba management](https://global.kyocera.com/inamori/about/manager/amoeba/) |
| Fédération | Des organisations indépendantes envoient des délégués dans une instance commune à périmètre limité | [Façon sociocratie](#sociocracy) : un cercle par organisation membre plus un cercle des délégués | [Delegate Circle](https://patterns.sociocracy30.org/delegate-circle.html) |
| Modèle de système viable | Chaque unité répète cinq fonctions : opérations, coordination, contrôle, veille et politique | Une grille de vérification plutôt qu'un modèle : vérifier que chaque cercle couvre ces cinq rôles | [Viable system model](https://en.wikipedia.org/wiki/Viable_system_model) |
| Organisations opales | Une famille fondée sur l'autogouvernance, la plénitude et la raison d'être évolutive | [Équipes autonomes](#self-managing-teams) ou [Façon holacratie](#holacracy) | [Reinventing Organizations](https://en.wikipedia.org/wiki/Reinventing_Organizations) |

## Mettre en place un modèle dès aujourd'hui { #first-steps }

- **Étape 1** : choisissez le modèle le plus proche ci-dessus et créez votre organisation, publique ou privée. Voir le [Démarrage rapide](../start/quickstart.md).
- **Étape 2** : dans **Paramètres** → **Organisation**, réglez les options d'accès et, si besoin, la **Terminologie**.
- **Étape 3** : dans **Paramètres**, créez les **Etiquettes**, **Modèles de Rôles**, **Modèles de Tensions** et **Modèles de Projets** du modèle sur le cercle racine (cochez **Récursif** sur les modèles de tensions et de projets).
- **Étape 4** : créez les cercles de départ avec leur mode de gouvernance, puis ajoutez les rôles à partir de vos **Modèles de Rôles** et invitez les membres. Voir [Invitations et adhésion](../invitations.md).
- **Étape 5** : ouvrez votre premier tableau depuis un **Modèle de Projet**, créez vos premières tensions à partir des **Modèles de Tensions**, puis ajustez la structure au fil du temps avec des tensions de **Gouvernance**.

[Créez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
