## Organisation

### Définitions

**organisation** (fractale) : un groupe d'humains partageant une raison d'être commune (cercle racine ou ancre) composé de roles et de cercles.  

**Role** : une fonction réalisé par un membre avec un mandat donné.   

**Circle** : ensemble de role et de sous-cercles (équipe, groupe etc) avec un mandat donné.  

**Mandat** : document qui définit la fonction d'un role ou d'un cercle en explicitant :

* sa raison d'être : pourquoi il existe
* ses responsabilités (optionel) : quelle sont les attentes de ce role/cercle.
* ses politiques (optionel) : les regles d'acces à ses ressources.
* ses domaines (optionel) : quelle propriétés/ressources il contrôle.

**Tension** : Un fil de communication dans Fractale. Une tension peut être utilisée par exemple pour partager et gérer des tâches, questions, propositions etc. Elle a une destination qui peut être soit un rôle soit un cercle de l'organisation. Chaque tension nouvellement créé notifiera les membres en fonction de sa destination.
Une tension appartient à un type en fonction du sujet qu'elle traite. Il y a cinq types différents :

* **Opérationnelle** : Une catégorie générale de tension pour les activités quotidiennes. Cela peut être une tâche, un problème ou tout ce qui doit être partagé dans une organisation.
* **Gouvernance** : Pour les sujets relatifs à la gouvernance, la structure de l'organisation, les mandats, etc.
* **Help** : Pour les demandes d'aide, questions ou clarifications.
* **Alert**: Pour les alertes, communication interne.
* **Annonce**: Pour les annonces, communication externe.

Chaque type de tension a une politique de notification et une politique d'accès limitant respectivement  qui sera notifié lors de la création de la tension et qui peut le faire.
Voir [la section tension](https://doc.fractale.co/tension) pour en apprendre plus.


### Créer une organisation

Cliquez sur le bouton + dans le coin supérieur droit de la page. Cliquez ensuite sur le bouton 'Créer une nouvelle organisation'.

### Processus de gouvernance

Le processus de gouvernance permet de définir la portée des droits associés au roles dans l'organisation. Il existe deux processus de gouvernance :

###### Coordonné

Dans le mode coordoné, les rôles de coordinateur ont les droits suivant au sein de leurs cercles :

* création de rôles et de sous-cercles
* modification des rôles et des sous-cercles
* création de tensions et commentaires
* modification des tensions (titre, labels, assignés)
* déplacement des tensions

Les rôles normaux ont les droits suivante au sein de leurs cercles :

* création de tension et commentaires 
* fermer ses propres tensions 

###### Agile

Dans le mode agile les rôles ont les droits suivant au sein de leurs cercles :

* création de rôles et de sous-cercles
* modification des rôles et des sous-cercles
* création de tension et commentaires
* modification de tension (titre, labels, assignés)
* déplacement des tensions

Note: les droits d'un rôle associé à un cercle sont hérité dans les sous-cercles qui ne possède pas rôles


### Navigation dans l'organisation

Sur l'onglet de vue d'ensemble de l'organisation, vous pouvez naviguer dans votre organisation en cliquant sur un rôle ou un cercle. Le **focus** sera actualisé ainsi que :

* le chemin de l'organisation dans l'en-tête de la page indiquant votre localisation actuelle
* le mandat dans le cercle actuel
* les activités récentes du cercle


### Créer et éditer des labels

Dans le **panneau de paramètres**, le *menu labels* vous permet de créer, éditer et supprimer des labels.

Notez que les labels sont définis au niveau du cercle. Les labels qui peuvent être attachés à une tension sont ceux qui appartiennent à son destinataire, plus tous les labels définis à un niveau supérieur. En d'autres termes, les cercles enfants héritent des labels de leurs parents.


### Créer et éditer des rôles modèles

Dans le **panneau de paramètres**, le *menu rôles* vous permet de créer, éditer et supprimer des rôles.

Une fois qu'un rôle modèle est créé, vous pourrez l'utiliser lorsque vous créez un nouveau rôle dans votre organisation.

Ceci est utile lorsque vous voulez créer plusieurs rôles identiques dans différents cercles, qui partagent le même mandat.

Notez que les rôles modèles sont définis au niveau du cercle. Lorsque vous créez un rôle, vous pourrez utiliser les rôles modèles qui sont définis dans ce cercle ou dans n'importe quel cercle parent.


### Inviter un membre

De nouveaux membres peuvent être invités à rejoindre votre organisation. Vous pouvez inviter soit depuis l'onglet **membres**, en cliquant sur le bouton d'invitation, soit depuis le bouton d'invitation dans la carte d'organisation de l'onglet **vue d'ensemble**. Vous pouvez également inviter un nouveau membre à rejoindre un rôle que vous avez créé, bien que vous puissiez inviter des personnes qui sont déjà membres de votre organisation à rejoindre un rôle.

## Tensions

### Créer une tension

Cliquez sur le bouton plus situé dans le coin inférieur droit de l'écran.
Ou dans le menu arborescent basculable, cliquez sur le bouton plus (+) qui apparaît lorsque vous survolez une ligne.

Vous pouvez également créer une tension en cliquant sur l'info-bulle qui apparaît lorsque vous survolez un rôle/cercle dans la carte d'organisation.


### Fermer/Rouvrir une tension

Une tension peut être fermée ou rouverte à tout moment par les membres ayant des **droits suffisants**, lorsqu'ils la considèrent comme résolue. Les tensions fermées ne sont pas affichées par défaut mais peuvent toujours être consultées en utilisant les bons filtres dans la page des tensions.


### Ajouter un commentaire

Dans une page de tension, vous pouvez ajouter un commentaire à une tension dans le *sous-onglet conversation*.

### Ajouter/supprimer des assignés

Dans une page de tension, vous pouvez ajouter/supprimer des assignés en cliquant sur le bouton des assignés dans le panneau de droite.

### Ajouter/Supprimer des labels

Dans une page de tension, vous pouvez ajouter/supprimer des labels en cliquant sur le bouton des labels dans le panneau de droite.

Vous pouvez également ajouter des labels lors de la création d'une tension avec le bouton des labels en bas de la page.


## Rôles

### Créer un rôle

Dans le **panneau de vue d'ensemble**, cliquez sur le bouton plus (+) à droite de la barre de recherche. Dans la fenêtre qui s'ouvre, cliquez sur le bouton **Nouveau Rôle**. Vous pouvez entrer les informations du rôle dans le formulaire, puis cliquez sur "Créer le Rôle" pour ajouter le rôle.

Note1 : Le rôle sera créé à l'intérieur du cercle actuellement focalisé.  
Note2 : Pour chaque rôle créé, il y a une tension de gouvernance qui est co-créée automatiquement et qui permet de consulter et d'éditer l'historique des modifications du rôle.  
Note3 : Si vous cliquez sur **Soumettre la tension** au lieu de **Créer le Rôle**, seule une tension de gouvernance sera créée mais le rôle ne sera pas ajouté à votre organisation. Vous pouvez toujours l'éditer et l'ajouter plus tard.  


### Éditer un rôle

Si vous avez des droits suffisants, vous pouvez éditer les propriétés suivantes d'un rôle :

* son nom
* son mandat
* son autorité
* son lien principal (inviter ou quitter)

Pour éditer ces propriétés, ouvrez le panneau en cliquant soit sur l'info-bulle (les trois points à droite) qui apparaît au-dessus de chaque cercle dans la carte d'organisation (**onglet vue d'ensemble**), soit depuis le panneau latéral de la tension liée à ce rôle.


### Archiver un rôle

Dans l'**onglet vue d'ensemble**, cliquez sur le bouton "trois points" (...) à droite de la barre de recherche. Dans le menu qui s'ouvre, cliquez sur l'entrée **archiver le rôle** pour archiver le rôle focalisé (visible uniquement si vous avez les **droits suffisants**).

Vous pouvez également archiver un rôle sur la page de tension du rôle, en cliquant sur le bouton _action_ dans le panneau de droite.

Note : vous pouvez accéder à la page de tension d'un rôle en cliquant sur le bouton Éditer dans le bouton "trois points" (...).


### Quitter un rôle

Dans l'**onglet vue d'ensemble**, cliquez sur le bouton "trois points" (...) à droite de la barre de recherche. Dans le menu qui s'ouvre, cliquez sur l'entrée **quitter le rôle** pour quitter le rôle focalisé (visible uniquement si vous êtes **lié à** ce rôle).

Vous pouvez également quitter un rôle sur la page de tension du rôle, en cliquant sur le bouton _action_ dans le panneau de droite.

Note : vous pouvez accéder à la page de tension d'un rôle en cliquant sur le bouton Éditer dans le bouton "trois points" (...).


## Cercles

### Créer un cercle

Dans le panneau Vue d'ensemble, cliquez sur le bouton plus (+) à droite de la barre de recherche. Dans la fenêtre qui s'ouvre, cliquez sur le bouton **Nouveau Sous-Cercle**. Vous pouvez entrer les informations du cercle dans le formulaire, puis cliquez sur "Créer le Cercle" pour ajouter le cercle.

Note1 : Le cercle sera créé à l'intérieur du cercle actuellement focalisé.  
Note2 : Pour chaque cercle créé, il y a une tension de gouvernance qui est co-créée automatiquement et qui permet de consulter et d'éditer l'historique des modifications du cercle.  
Note3 : Si vous cliquez sur **Soumettre la tension** au lieu de **Créer le Cercle**, seule une tension de gouvernance sera créée mais le cercle ne sera pas ajouté à votre organisation. Vous pouvez toujours l'éditer et l'ajouter plus tard.  


### Éditer un cercle

Si vous avez des droits suffisants, vous pouvez éditer les propriétés suivantes d'un cercle :

* son nom
* son mandat
* son processus de gouvernance
* sa visibilité

Pour éditer ces propriétés, ouvrez le panneau en cliquant soit dans l'info-bulle (les trois points à droite) qui apparaît au-dessus de chaque cercle, soit depuis le panneau latéral de la tension liée à ce cercle.


### Archiver un cercle

Dans le panneau Vue d'ensemble, cliquez sur le bouton "trois points" (...) à droite de la barre de recherche. Dans le menu qui s'ouvre, cliquez sur l'entrée **archiver le cercle** pour archiver le cercle focalisé (visible uniquement si vous avez les **droits suffisants**).

Vous pouvez également archiver un cercle sur la page de tension du cercle, en cliquant sur le bouton _action_ dans le panneau de droite.

_Note_ : Vous pouvez accéder à la page de tension d'un cercle en cliquant sur le bouton Éditer dans le bouton "trois points" (...).  


