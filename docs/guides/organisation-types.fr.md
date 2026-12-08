---
title: Holacratie, sociocratie, coopératives et associations
description: "Huit structures d'organisation à monter dans Fractale : le problème résolu, le coût, et un kit de départ de cercles, rôles et modèles."
---

# Structures d'organisation dans Fractale : holacratie, sociocratie, coopérative, association

<div class="f6n-hero f6n-green">
--8<-- "g-types.html"
</div>

Fractale est un système d'exploitation pour les organisations. Vous construisez la structure dont la vôtre a besoin avec des [cercles](../glossary.md#circle), des [rôles](../glossary.md#role) et des [tensions](../glossary.md#tension), et vous la faites évoluer au fil du travail, pièce par pièce. Voici huit structures que d'autres organisations utilisent : le problème que chacune résout, ce qu'elle coûte et comment la monter.

--8<-- "s-typologies.html"

Huit formes que vous pouvez monter avec les mêmes cercles, rôles et liens — cliquez sur une forme pour y accéder. Votre statut juridique ne fige pas votre forme : une coopérative garde son assemblée et son conseil élu à la racine et peut faire fonctionner dessous des équipes autonomes ou des cercles façon sociocratie.

Vous savez déjà comment vous voulez travailler ? [Représentez votre organisation dans Fractale](organisation-layout.md#when-to-add-circles).

## Huit formes en un coup d'œil { #eight-shapes }

Chaque forme est un agencement de cercles, de rôles et d'autorité. Elles sont classées de la plus simple et centralisée à la plus distribuée.

| Forme | Principe | Elle résout | Elle convient à |
|---|---|---|---|
| [Organisation horizontale](#flat) | Un cercle, aucun niveau d'encadrement ; le travail vit sur des tableaux | Les validations qui ralentissent une petite équipe | Petite équipe, studio, jeune entreprise |
| [Hiérarchie pyramidale](#pyramid) | Services spécialisés sous la direction, un responsable par service | Le doute sur qui décide | Activité stable avec responsables identifiés |
| [Association et coopérative](#assembly-and-board) | Les membres élisent un conseil qui pilote ; des cercles font le quotidien | Plus de membres propriétaires que de personnes pour gérer | Associations, clubs, coopératives |
| [Squads et chapitres](#squads-and-chapters) | Cercles produit pluridisciplinaires croisés par des cercles métier | Les équipes produit qui attendent les services spécialisés | Organisations produit et logiciel |
| [Équipes autonomes](#self-managing-teams) | Équipes de terrain autonomes soutenues à la demande par un centre léger | Les décisions prises au siège, loin des personnes servies | Nombreuses unités locales semblables |
| [Façon holacratie](#holacracy) | Cercles imbriqués de rôles écrits, mis à jour en réunion de gouvernance | L'autorité attachée aux personnes plutôt qu'à des rôles écrits | Équipes qui mettent chaque responsabilité par écrit |
| [Façon sociocratie](#sociocracy) | Cercles à autorité égale décidant par consentement avec membres partagés | Les décisions imposées à ceux qui les appliquent | Coopératives, collectifs, écoles |
| [Communauté ouverte](#open-community) | Des invités entrent en public et gagnent des rôles dans des groupes | Des personnes extérieures qui veulent contribuer sans être recrutées | Projets open source, réseaux de bénévoles |

Partez de la forme la plus simple qui correspond à votre fonctionnement actuel. [Mélanger et changer](#mix-and-change) décrit les passages de l'une à l'autre, et [Autres structures](#other-structures) en présente quatre de plus.

## Avec quoi vous construisez { #how-to-read }

| Brique | Ce que c'est |
|---|---|
| [Cercle](../glossary.md#circle) | Une équipe ou un sujet. Un cercle peut contenir d'autres cercles. |
| [Rôle](../glossary.md#role) | Une fonction avec un [mandat](../glossary.md#mandate) écrit et une [autorité](../circle.md#authority), pair ou coordinateur. |
| [Mode de gouvernance](../circle.md#governance) | Réglé cercle par cercle. **Coordinated** : les coordinateurs modifient le cercle. **Agile** : chaque rôle du cercle le peut. |
| [Tension](../glossary.md#tension) | Tout ce que vous soulevez : une tâche, une question, une proposition de changer un rôle ou un cercle. |
| [Tableau de projet](../projects.md) | Des colonnes kanban pour un travail qui a une fin. |
| [Modèles](../settings.md#templates) | Des rôles, des formulaires de tension et des tableaux définis une fois et réutilisés dans chaque cercle. |

Vous gardez la main sur la structure :

- **Mélanger** : vous réglez le mode de gouvernance cercle par cercle ; un service **Coordinated** peut côtoyer une équipe **Agile**.
- **Réarranger** : depuis le menu **...** d'un cercle sur la carte **Vue d’ensemble**, vous modifiez son mode et son mandat ou vous l'archivez, et **Déplacer** envoie un rôle ou un cercle sous un autre parent. Voir [Gouvernance](../circle.md#governance) et [Archivage](../circle.md#archiving).
- **Garder l'historique** : chaque cercle et chaque rôle possède sa [tension de gouvernance](../tension.md#governance-tensions). Tout membre y propose un changement, et un coordinateur clique sur **Publier**.

<div class="f6s-legend" aria-label="Légende des schémas">
  <span><i class="f6s-dot f6s-dot-circle"></i> Cercle</span>
  <span><i class="f6s-dot f6s-dot-coord"></i> Rôle Coordinateur</span>
  <span><i class="f6s-dot f6s-dot-peer"></i> Rôle Pair</span>
  <span><i class="f6s-line"></i> Cercles qui travaillent ensemble, dans les deux sens</span>
</div>

!!! note "La visibilité est un second choix, à part"
    Une structure règle la façon dont vos cercles décident. Qui peut voir chaque cercle relève d'un autre réglage : vous pouvez monter chaque structure ci-dessous dans une organisation publique ou privée, et masquer un seul cercle pour les sujets sensibles. L'option **Les utilisateurs peuvent rejoindre cette organisation** concerne les organisations publiques. Voir [Qui voit quoi](organisation-layout.md#who-sees-what).

## Les huit formes { #shapes }

Chaque forme ci-dessous montre sa carte de cercles, son principe, le problème qu'elle résout, son coût et sa mise en place dans Fractale. Elle se termine par un **kit de départ** : les paramètres, cercles, rôles, étiquettes et modèles à créer. [Monter un kit de départ à la main](#first-steps) donne les étapes. Dans les kits, un modèle marqué *partagé* est [partagé avec les sous-cercles](../settings.md#templates).

### Organisation horizontale { #flat }

Un seul cercle, aucun niveau d'encadrement : vous proposez un projet, vous rejoignez un tableau, et vous le quittez une fois le travail livré.

--8<-- "s-flat.html"

**Principe** : tout le monde siège au même niveau ; chacun rejoint les projets qui ont du sens et l'équipe se défait une fois le travail livré. Un projet qui a une fin vit sur un tableau kanban plutôt que dans un cercle permanent (voir [Avez-vous déjà besoin de cercles ?](organisation-layout.md#when-to-add-circles)). Référence : [Valve, Handbook for New Employees](https://cdn.akamai.steamstatic.com/apps/valve/Valve_NewEmployeeHandbook.pdf).

- **Résout** : les validations qui ralentissent une petite équipe. Chacun choisit les projets qu'il juge les plus utiles.
- **Coûte** : le guide cité ci-dessus dresse la liste des points faibles de cette structure, dont « aider les nouveaux à trouver leur place » et « prévoir à plus de quelques mois ».
- **Changez quand** : un tableau ne se vide jamais, ou un groupe a besoin de ses propres rôles. Donnez un cercle à ce travail : [Avez-vous déjà besoin de cercles ?](organisation-layout.md#when-to-add-circles).

**Dans Fractale** : un seul cercle **Coordinated**. Le fondateur tient un rôle de coordinateur et crée les tableaux ; les autres tiennent un rôle de pair. Votre équipe règle deux points hors de Fractale : le nombre de volontaires nécessaire pour lancer un projet et la façon dont les pairs se font des retours.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Proposition de projet** (`Opérationnel`, partagé) | Rubriques : *Objectif · Pourquoi maintenant · Qui souhaite rejoindre · Périmètre* · Étiquette : `Proposition` |
    | **Modèle de Tension** | **Retour entre pairs** (`Question / Aide`, partagé) | Rubriques : *Contexte · Ce qui a bien fonctionné · Ce qu'on ajuste* |
    | **Modèle de Projet** | **Flux projet** (partagé) | Colonnes : `Proposition` → `Actif` → `Livré` (cocher **Autoriser les pairs à modifier** sur chaque tableau) |

### Hiérarchie pyramidale { #pyramid }

Des services sous un même cercle de direction, avec un responsable par service.

--8<-- "s-pyramid.html"

**Principe** : chaque service regroupe les personnes d'un même métier (opérations, commerce, finance, RH) et a un responsable qui assure le lien unique avec la direction et valide les décisions de son périmètre. Références : [Organizational structure](https://en.wikipedia.org/wiki/Organizational_structure) · [Fayolisme](https://en.wikipedia.org/wiki/Fayolism) · [Fayol, 1917](https://fr.wikisource.org/wiki/Administration_industrielle_et_g%C3%A9n%C3%A9rale).

- **Résout** : le doute sur qui décide. Chaque service a un responsable, et chaque demande suit un seul chemin vers le haut.
- **Coûte** : la première référence ci-dessus nomme le problème typique : une communication « plutôt rigide, qui rend l'organisation lente et peu flexible ».
- **Changez quand** : les demandes d'une équipe s'accumulent chez son responsable. Passez ce cercle en **Agile** et laissez les autres en l'état : [Équipes autonomes](#self-managing-teams).

**Dans Fractale** : chaque cercle est en **Coordinated**, avec le responsable de service comme rôle de coordinateur et les spécialistes comme pairs. Fractale connaît les coordinateurs d'un cercle et aucun lien hiérarchique de personne à personne ; ces liens et les budgets restent en dehors.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Demande d'arbitrage** (`Gouvernance`, partagé) | Rubriques : *Contexte · Options étudiées · Recommandation · Validation attendue* · Étiquette : `Validation` |
    | **Modèle de Tension** | **Demande inter-services** (`Question / Aide`, partagé) | Rubriques : *Service demandeur · Livrable attendu · Échéance · Priorité* · Étiquette : `Inter-services` |
    | **Modèle de Tension** | **Déclaration d'incident** (`Alerte`, partagé) | Rubriques : *Impact · Pilote · Mesure immédiate · Cause racine* · Étiquette : `Incident` |
    | **Modèle de Projet** | **Suivi de service** (partagé) | Colonnes : `Entrée` → `Validé` → `En cours` → `Revue` → `Terminé` |

### Association et coopérative { #assembly-and-board }

Les membres élisent un conseil qui pilote l'organisation, et des cercles d'activité font vivre le quotidien : une forme qui convient aux associations et aux coopératives.

--8<-- "s-assembly.html"

**Principe** : tous les membres réunis en assemblée générale (un membre, une voix) votent les orientations, les comptes et le conseil d'administration ; le conseil gère les affaires courantes et soutient les équipes d'activité. Références : [Identité coopérative](https://ica.coop/en/cooperatives/cooperative-identity) · [Assemblée générale annuelle](https://en.wikipedia.org/wiki/Annual_general_meeting).

- **Résout** : une organisation qui a plus de membres propriétaires que de personnes pour la gérer. Ils élisent un conseil et votent les grands choix en assemblée.
- **Coûte** : entre deux assemblées, le conseil décide pour tous les membres, qui dépendent de ses comptes rendus pour suivre.
- **Changez quand** : une activité grandit en plusieurs équipes qui attendent le conseil. Faites-les fonctionner en [Équipes autonomes](#self-managing-teams).

**Dans Fractale** : les membres de l'organisation forment l'assemblée ; le Conseil est un cercle **Coordinated**, et chaque activité un cercle **Agile** avec un responsable d'équipe. Tenez le vote, le contrôle du quorum et la durée des mandats hors de Fractale, puis consignez chaque résolution adoptée dans une tension sur le cercle racine.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Résolution d'AG** (`Gouvernance`, partagé) | Rubriques : *Résolution · Exposé · Quorum · Vote (Pour / Contre / Abstention) · Décision* · Étiquette : `Assemblée` |
    | **Modèle de Tension** | **Réunion du conseil** (`Opérationnel`, sur le Conseil) | Rubriques : *Ordre du jour · Point budget et activités · Décisions · Prochaine séance* |
    | **Modèle de Tension** | **Appel à bénévoles** (`Alerte`, partagé) | Rubriques : *Activité · Besoins · Date et lieu · Comment participer* · Étiquette : `Bénévoles` |
    | **Modèle de Tension** | **Actualité de l'organisation** (`Annonce`, sur la racine) | Rubriques : *Résumé · Détails · Comment s'impliquer* |
    | **Modèle de Projet** | **Événement et activité** (partagé) | Colonnes : `Idées` → `Planifié` → `Besoin bénévoles` → `Terminé` |
    | **Modèle de Projet** | **Décisions du conseil** (sur le Conseil) | Colonnes : `À discuter` → `Voté` → `En action` → `Clôturé` |

### Squads et chapitres { #squads-and-chapters }

Des squads produit livrent en autonomie, et des chapitres métier gardent des pratiques communes entre squads : la structure connue sous le nom de modèle Spotify.

--8<-- "s-squads.html"

**Principe** : chaque **Squad** est une petite équipe pluridisciplinaire qui possède une partie du produit (son Product owner ordonne les priorités ; la squad choisit comment construire). Chaque **Chapitre** réunit les personnes d'un même métier entre squads pour harmoniser les pratiques et accompagner les progressions. Références : [Scaling Agile @ Spotify](https://blog.crisp.se/2012/11/14/henrikkniberg/scaling-agile-at-spotify) · [Le Guide Scrum](https://scrumguides.org/scrum-guide.html) · [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) · [Autonomie à grande échelle chez Spotify](https://doi.org/10.1016/j.jss.2023.111649).

- **Résout** : les équipes produit qui attendent les services spécialisés. Chaque squad réunit les compétences nécessaires pour livrer.
- **Coûte** : chaque personne appartient à deux groupes et suit deux responsables : le product owner pour le quoi, le responsable de chapitre pour le comment.
- **Changez quand** : les squads partagent un même backlog et se bloquent entre elles. Voir *Équipe d'équipes* dans [Autres structures](#other-structures).

**Dans Fractale** : les squads sont des cercles **Agile** avec un Product owner coordinateur, et les chapitres des cercles **Coordinated** à côté. Un cercle a un seul parent : chaque personne tient donc deux rôles, un dans sa squad et un dans son chapitre. Pour une matrice fonction/projet, mettez les fonctions en cercles et chaque projet dans un tableau avec des **Collaborateurs**.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Story produit** (`Opérationnel`, partagé) | Rubriques : *Objectif utilisateur · Critères d'acceptation · Dépendances · Liens* · Étiquette : `Fonctionnalité` |
    | **Modèle de Tension** | **Blocage inter-squads** (`Alerte`, partagé) | Rubriques : *Squad bloquée · Squad bloquante · Impact · Piste de déblocage* · Étiquette : `Blocage` |
    | **Modèle de Tension** | **RFC de chapitre** (`Gouvernance`, sur les Chapitres) | Rubriques : *Contexte · Proposition · Compromis · Plan d'adoption* · Étiquette : `RFC` |
    | **Modèle de Tension** | **Rétrospective** (`Opérationnel`, partagé) | Rubriques : *À garder · À arrêter · À tester · Actions* |
    | **Modèle de Projet** | **Sprint squad** (partagé) | Colonnes : `Backlog` → `Prêt` → `En cours` → `En revue` → `Terminé` |
    | **Modèle de Projet** | **Feuille de route chapitre** (sur les Chapitres) | Colonnes : `Proposé` → `En essai` → `Adopté` |

### Équipes autonomes { #self-managing-teams }

Des équipes de terrain gèrent leur propre travail, et un petit centre de services les soutient à la demande : le modèle « pêche », proche de ce qu'on appelle en France l'« entreprise libérée ».

--8<-- "s-teams.html"

**Principe** : la périphérie dirige et le centre sert la périphérie. Chaque équipe locale gère elle-même son planning, ses recrutements et ses clients sans chef, sollicite un centre léger pour l'administratif et s'appuie sur un coach qui conseille sans décider. Références : [Buurtzorg – Our story](https://www.buurtzorg.com/our-story) · [Peach Organization (S3)](https://patterns.sociocracy30.org/peach-organization.html) · [Étude de cas Buurtzorg](https://doi.org/10.1007/s41469-024-00184-y) · [Entreprise libérée](https://fr.wikipedia.org/wiki/Entreprise_lib%C3%A9r%C3%A9e).

- **Résout** : les décisions prises au siège, loin des personnes que les équipes servent. Chaque équipe planifie, recrute et organise son propre travail.
- **Coûte** : les équipes doivent se ressembler et partager quelques règles. Un membre qui cumule les tâches de gestion devient un chef que personne n'a choisi.
- **Changez quand** : les membres d'une équipe se marchent sur les pieds et ont besoin de rôles écrits : [Cercles de rôles](#holacracy).

**Dans Fractale** : les cercles d'équipe fonctionnent en **Agile**, sans rôle de coordinateur ; le centre de services est un cercle **Coordinated**. Le coach tient un rôle de pair dans un cercle Coaching à part, sans droit dans les équipes. Les propriétaires gardent leurs droits sur chaque cercle : convenez qu'ils restent en dehors des décisions d'équipe.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Décision d'équipe** (`Gouvernance`, partagé) | Rubriques : *Situation · Proposition · Avis et objections des pairs · Décision retenue* · Étiquette : `Décision équipe` |
    | **Modèle de Tension** | **Demande de support** (`Question / Aide`, partagé) | Rubriques : *Équipe · Besoin adressé au centre de services · Urgence · Contexte* · Étiquette : `Support` |
    | **Modèle de Tension** | **Rétrospective d'équipe** (`Opérationnel`, partagé) | Rubriques : *Ce qui a bien marché · Frictions · Ajustements à tester* |
    | **Modèle de Projet** | **Opérations d'équipe** (partagé) | Colonnes : `Nouveau` → `Pris en charge` → `En cours` → `Terminé` |
    | **Modèle de Projet** | **Guichet services** (sur Centre de services) | Colonnes : `Demandé` → `En cours` → `En attente` → `Résolu` |

### Cercles de rôles, façon holacratie { #holacracy }

L'autorité réside dans des rôles écrits, au sein de cercles imbriqués, et l'équipe met ces rôles à jour en réunion de gouvernance.

--8<-- "s-holacracy.html"

**Principe** : chaque rôle a par écrit une raison d'être, des domaines (contrôle exclusif) et des responsabilités (activités récurrentes) ; son titulaire décide dans ce mandat, et un leader de cercle attribue les rôles et les priorités. Références : [Constitution Holacracy v5.0](https://www.holacracy.org/constitution/5-0/) · [How Holacracy works](https://www.holacracy.org/how-it-works/).

- **Résout** : l'autorité qui dépend de la personne. Le mandat écrit dit ce que chaque rôle décide, et son titulaire le décide sans demander.
- **Coûte** : des règles écrites à apprendre, et une réunion de gouvernance à chaque changement de rôle.
- **Changez quand** : le leader de cercle ralentit chaque changement de rôle. Passez le cercle en **Agile** : [Cercles au consentement](#sociocracy).

**Dans Fractale** : des cercles **Coordinated** imbriqués. Le leader de cercle est le rôle de coordinateur ; Facilitateur et Secrétaire sont des rôles de pair définis une fois comme **Modèles de Rôles**. Fractale n'a pas encore de rôle de représentant ou de lien : les membres d'un sous-cercle envoient des tensions au cercle parent, ou y tiennent un rôle de pair. Menez élections et tours d'objections dans la tension, puis le leader de cercle clique sur **Publier**.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Proposition de gouvernance** (`Gouvernance`, partagé) | Rubriques : *Tension · Proposition (rôle ou politique) · Questions de clarification · Réactions · Objections et intégration* · Étiquette : `Gouvernance` |
    | **Modèle de Tension** | **Réunion tactique** (`Opérationnel`, partagé) | Rubriques : *Tour d'ouverture · Listes de contrôle · Indicateurs · Point projets · Ordre du jour et actions · Clôture* · Étiquette : `Tactique` |
    | **Modèle de Tension** | **Demande à un rôle** (`Opérationnel`, partagé) | Rubriques : *Rôle sollicité · Prochaine action ou projet attendu · Contexte* |
    | **Modèle de Projet** | **Projets tactiques** (partagé) | Colonnes : `En attente` → `Prochaine action` → `En cours` → `Terminé` |
    | **Modèle de Projet** | **File de gouvernance** (partagé) | Colonnes : `Tensions` → `Proposition` → `En revue` → `Adopté` |

### Cercles au consentement, façon sociocratie { #sociocracy }

Des cercles à autorité égale décident par consentement et partagent des membres pour faire circuler les retours : l'une des formes de la « gouvernance partagée ».

--8<-- "s-sociocracy.html"

**Principe** : chaque cercle porte un but et un domaine clairs et décide par consentement (absence d'objection argumentée). En sociocratie, les cercles partagent aussi des membres avec leur cercle parent pour garder une boucle de rétroaction dans les deux sens. Références : [Sociocracy basics](https://www.sociocracyforall.org/sociocracy/) · [Circle structure](https://www.sociocracyforall.org/organizational-circle-structure-in-sociocracy/) · [Consent decision-making](https://www.sociocracyforall.org/consent-decision-making/) · [Gouvernance partagée](https://fr.wikipedia.org/wiki/Gouvernance_partag%C3%A9e).

- **Résout** : les décisions imposées à ceux qui les appliquent. Une proposition passe dès qu'aucun membre du cercle n'a d'objection argumentée.
- **Coûte** : chaque décision de politique demande un tour avec tout le cercle, et chaque tour demande un facilitateur.
- **Changez quand** : un cercle a besoin d'une personne pour trancher les priorités du quotidien. Donnez à un rôle l'autorité de coordinateur et passez le cercle en **Coordinated**.

**Dans Fractale** : chaque cercle fonctionne en **Agile** et chaque rôle est un pair. Fractale n'a pas encore de rôle de lien ou de délégué : pour relier deux cercles, donnez à un membre un rôle de pair dans chacun. Dans un cercle **Agile**, chaque rôle peut publier : convenez de cliquer sur **Publier** après le tour de consentement.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Proposition au consentement** (`Gouvernance`, partagé) | Rubriques : *Proposition · Questions de clarification · Réactions rapides · Tour de consentement et objections · Décision et date de révision* · Étiquette : `Consentement` |
    | **Modèle de Tension** | **Réunion de cercle** (`Opérationnel`, partagé) | Rubriques : *Tour d'ouverture · Points admin et compte rendu · Consentement à l'ordre du jour · Sujets · En attente · Clôture* |
    | **Modèle de Tension** | **Élection sans candidat** (`Gouvernance`, partagé) | Rubriques : *Rôle et durée · Critères · Nominations et motifs · Tour d'ajustement · Consentement* · Étiquette : `Élection` |
    | **Modèle de Projet** | **Suivi de cercle** (partagé) | Colonnes : `En attente` → `Proposition` → `Tour de consentement` → `Actif` → `Évalué` |

### Communauté ouverte { #open-community }

Des contributeurs extérieurs entrent comme invités et gagnent des rôles dans des groupes thématiques animés par un noyau de mainteneurs : une forme qui convient aux projets open source et aux réseaux de bénévoles.

--8<-- "s-community.html"

**Principe** : le travail se fait en public. Chacun peut entrer comme invité pour signaler un bug ou poser une question ; les contributeurs gagnent les rôles de relecteur puis de mainteneur dans les groupes thématiques, la plupart des choix passent par consensus paresseux (`+1` / `0` / `-1`), et seuls les blocages remontent au comité de pilotage. Références : [How the ASF works](https://www.apache.org/foundation/how-it-works/) · [Gouvernance de Kubernetes](https://github.com/kubernetes/community/blob/main/governance.md).

- **Résout** : les personnes qui veulent contribuer sans être recrutées. Elles entrent comme [invités](../glossary.md#guest), puis gagnent un rôle de relecteur ou de mainteneur dans un groupe thématique.
- **Coûte** : une proposition attend les objections avant de passer, et le travail entre groupes « implique une certaine surcharge », selon la seconde référence ci-dessus.
- **Changez quand** : les mainteneurs d'un groupe ne peuvent plus suivre chaque contribution. Créez un second cercle de groupe et déplacez-y une partie des tensions.

**Dans Fractale** : les membres du comité de pilotage tiennent des rôles de coordinateur dans le cercle racine ; chaque groupe thématique est un cercle **Coordinated** avec un mainteneur coordinateur et des relecteurs pairs. L'organisation est publique, avec **Les utilisateurs peuvent rejoindre cette organisation** activé : un visiteur clique sur **Rejoindre cette organisation** et arrive comme invité une fois sa demande acceptée par un coordinateur. Un coordinateur invite un invité actif sur un rôle : Fractale ne promeut personne de lui-même. Menez un groupe de travail transverse sur un tableau du cercle racine, avec des **Collaborateurs**.

??? abstract "Kit de départ : paramètres, cercles et modèles"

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
    | **Modèle de Tension** | **Rapport de bug** (`Opérationnel`, partagé) | Rubriques : *Étapes pour reproduire · Attendu · Observé · Environnement / version* · Étiquette : `Bug` |
    | **Modèle de Tension** | **Amélioration / RFC** (`Opérationnel`, partagé) | Rubriques : *Problème · Proposition · Alternatives · Impact migration* · Étiquette : `RFC` |
    | **Modèle de Tension** | **Vote consensus paresseux** (`Gouvernance`, partagé) | Rubriques : *Proposition · Votes (+1 / 0 / -1 argumenté) · Date de clôture* · Étiquette : `Vote` |
    | **Modèle de Tension** | **Notes de version** (`Annonce`, sur la racine) | Rubriques : *Points forts · Changements incompatibles · Contributeurs* · Étiquette : `Version` |
    | **Modèle de Projet** | **Tri des tickets** (partagé) | Colonnes : `Tri` → `Accepté` → `En cours` → `En revue` → `Publié` |
    | **Modèle de Projet** | **Feuille de route** (sur la racine) | Colonnes : `RFC` → `Planifié` → `En cours` → `Livré` |

## Mélanger et changer { #mix-and-change }

Chaque cercle porte son propre mode de gouvernance : une organisation peut donc réunir plusieurs structures.

- Une pyramide avec une équipe autonome : les services restent en **Coordinated** et un cercle d'équipe fonctionne en **Agile**.
- Une coopérative qui livre un produit : le conseil élu siège à la racine, avec des squads et des chapitres en dessous.

--8<-- "s-evolve.html"

Au départ, le travail passe d'un cercle spécialisé à l'autre, entre Design et Ingénierie. L'organisation emprunte une idée à un autre modèle : elle teste un cercle Produit A qui réunit les deux métiers, aux côtés des cercles spécialisés. Elle passe ensuite à deux cercles, Produit A et Produit B, chacun réunissant les deux métiers. Le cercle Finance reste partagé à chaque étape.

Les changements courants, un cercle à la fois :

| Vous constatez | Vous changez | Détails |
|---|---|---|
| Un cercle attend son coordinateur à chaque modification | Passez ce cercle en **Agile** | [Gouvernance](../circle.md#governance) |
| Une équipe a besoin d'une personne pour trancher les priorités | Passez le cercle en **Coordinated** et vérifiez qu'un de ses rôles a l'autorité de coordinateur | [Autorité](../circle.md#authority) |
| Un tableau ne se vide jamais | Créez un cercle pour ce travail et déplacez-y ses tensions | [Avez-vous déjà besoin de cercles ?](organisation-layout.md#when-to-add-circles) |
| Un cercle abrite deux équipes | Créez un second cercle et envoyez-y une partie des rôles avec **Déplacer** | [Contrats](../tension.md#contracts) |
| Les personnes d'un même métier sont réparties dans plusieurs équipes | Ajoutez un cercle pour ce métier et donnez-y un second rôle à chacune | [Squads et chapitres](#squads-and-chapters) |
| Plusieurs cercles ont besoin du même rôle | Définissez-le une fois comme **Modèle de Rôle** | [Modèles de rôles](../circle.md#role-templates) |
| Un cercle n'a plus de travail | Archivez-le avec **Archiver** ; son historique reste consultable | [Archivage](../circle.md#archiving) |

## Autres structures { #other-structures }

Quatre autres structures que vous pouvez rencontrer, avec la structure ci-dessus la plus proche de chacune.

| Structure | En une phrase | Correspondance dans Fractale | Référence |
|---|---|---|---|
| Matrice | Chaque personne répond à deux responsables, en général fonction et projet | [Squads et chapitres](#squads-and-chapters) : des cercles pour les fonctions, un tableau avec **Collaborateurs** par projet | [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) |
| Équipe d'équipes | Plusieurs petites équipes construisent un même produit avec un seul product owner et un backlog partagé | [Squads et chapitres](#squads-and-chapters) : un cercle produit contenant des cercles d'équipe **Agile** et un tableau backlog partagé | [LeSS](https://less.works/less/framework) |
| Team Topologies | Des équipes produit soutenues par des équipes plateforme, facilitation et spécialistes | [Équipes autonomes](#self-managing-teams) : les équipes produit sont les cercles d'équipe, l'équipe plateforme le centre de services et l'équipe de facilitation le cercle Coaching ; une équipe de spécialistes a son propre cercle | [Team Topologies](https://teamtopologies.com/key-concepts) |
| Fédération | Des organisations indépendantes envoient des délégués dans une instance commune à périmètre limité | [Façon sociocratie](#sociocracy) : un cercle par organisation membre plus un cercle des délégués | [Delegate Circle](https://patterns.sociocracy30.org/delegate-circle.html) · [Fractal Organization](https://patterns.sociocracy30.org/fractal-organization.html) |

## Monter un kit de départ à la main { #first-steps }

- **Étape 1** : choisissez la structure la plus proche ci-dessus et créez votre organisation, publique ou privée. Voir le [Démarrage rapide](../start/quickstart.md).
- **Étape 2** : dans **Paramètres** → **Organisation**, réglez les options d'accès et, si besoin, la **Terminologie**.
- **Étape 3** : dans **Paramètres**, créez les **Etiquettes**, **Modèles de Rôles**, **Modèles de Tensions** et **Modèles de Projets** du kit sur le cercle racine (cochez **Partager avec les sous-cercles** sur les modèles de tensions et de projets).
- **Étape 4** : créez les cercles de départ avec leur mode de gouvernance, puis ajoutez les rôles à partir de vos **Modèles de Rôles** et invitez les membres. Voir [Invitations et adhésion](../invitations.md).
- **Étape 5** : ouvrez votre premier tableau depuis un **Modèle de Projet** et vos premières tensions à partir des **Modèles de Tensions**. Faites évoluer la structure plus tard, pièce par pièce : [Mélanger et changer](#mix-and-change).

[Créez votre organisation sur fractale.co](https://fractale.co/signup){:target="_blank"}
