---
title: Réglages des notifications par email et dans l'appli
description: Réglages des notifications par email dans Fractale. Pourquoi vous êtes notifié, quels événements envoient un email, répondre par email, en recevoir moins.
---

# Réglages des notifications par email et dans l'application

Les réglages des notifications par email décident si les notifications que vous recevez dans l'application, sous la cloche en haut de la page, arrivent aussi dans votre boîte mail ; qui est notifié dépend de votre lien avec chaque [tension](glossary.md#tension).

--8<-- "notify.html"
Un événement sur une tension atteint la personne assignée, les abonnés et les coordinateurs du cercle, dans l'application et par email ; l'auteur de l'événement ne reçoit rien.

## Pourquoi ai-je reçu ceci ?

Chaque changement sur une tension, comme un nouveau commentaire ou une fermeture, est un événement. Vous en êtes notifié pour la première raison de ce tableau qui s'applique à vous :

| Vous êtes | Vous êtes notifié de |
|---|---|
| Mentionné avec `@nom_utilisateur` dans la tension ou un commentaire | L'événement qui vous mentionne |
| Le référent du rôle que décrit la tension | Tous les événements |
| Assigné à la tension | Tous les événements |
| Abonné à la tension | Création, commentaires, fermeture, réouverture, modifications de mandat, archivage, et personnes qui rejoignent, partent ou prennent un rôle |
| [Coordinateur](circle.md#coordinator) du cercle destinataire[^coordo] | Création, fermeture, modifications de mandat, archivage, personnes qui rejoignent, partent ou prennent un rôle, et déplacements vers un autre cercle. Pas les commentaires ni les réouvertures |
| [Pair](circle.md#peer) du cercle destinataire | Création et modifications de mandat seulement |
| La personne qui a fait le changement | Rien |

[^coordo]: Si le cercle n'a pas de coordinateur, ce sont les coordinateurs du cercle parent le plus proche qui en a un. Voir [Portée de l'autorité](circle.md#authority).

Deux types de tension touchent plus de monde, à la création seulement ; ensuite, le tableau ci-dessus s'applique :

- **Alerte** : toutes les personnes qui tiennent un rôle dans le cercle destinataire ou ses sous-cercles. Une alerte adressée au cercle racine atteint tous les membres de l'organisation, [invités](glossary.md#guest) compris.
- **Annonce** : toutes les personnes qui suivent l'organisation. Vous commencez à suivre une organisation quand vous la rejoignez.

Vous êtes abonné à une tension quand vous la créez, la commentez, la fermez ou la rouvrez. Une mention ne compte que pour les membres de l'organisation.

## Email

L'email est activé ou désactivé pour tout votre compte :

1. Ouvrez le menu de votre nom d'utilisateur en haut à droite et cliquez sur **Paramètres**.
2. Ouvrez **Notifications**.
3. Activez ou désactivez **Activer les notifications par e-mail.** C'est activé par défaut.

Les emails partent vers l'adresse de votre compte, que vous avez confirmée à l'inscription.

Quand l'email est activé, vous recevez un email pour une notification dans l'application qui porte sur l'un de ces événements : création, commentaire, fermeture, réouverture, modification de mandat, et personnes qui rejoignent, partent ou prennent un rôle. Les changements d'étiquettes, d'assignés ou de titre, l'archivage et les déplacements n'envoient jamais d'email. Deux exceptions restreignent cela :

- En tant que pair du cercle, vous ne recevez un email que pour la création et les modifications de mandat.
- En tant que coordinateur du cercle, vous ne recevez pas d'email pour un simple commentaire.

### Répondre par email

Répondez à un email de notification et votre réponse est publiée en commentaire sur la tension, sous votre nom. Elle doit venir de l'adresse de votre compte, et vous devez avoir le droit de commenter cette tension. Le message d'origine cité est retiré, et les pièces jointes sont ajoutées au commentaire.

### Le pied de l'email

Les emails sont rédigés en anglais. Chacun se termine par la raison de son envoi et un lien **View it on Fractale**, qui marque aussi la notification comme lue. Selon la raison, il ajoute :

| Raison | Lien dans le pied de l'email |
|---|---|
| Vous êtes abonné à la tension | **unsubscribe**, pour vous désabonner de cette tension |
| Vous suivez l'organisation (Annonce) | **unsubscribe**, pour ne plus recevoir aucune annonce de l'organisation |
| Vous êtes membre sous le cercle (Alerte) | **leave this organisation**, pour quitter l'organisation et ne plus recevoir ses alertes |

## Recevoir moins de notifications

- **Sur une tension** : dans l'encadré **Notifications** de la tension, cliquez sur **Se désabonner**. Cliquez sur **S’abonner** pour la suivre à nouveau.
- **Sur une organisation** : cliquez sur **Ne plus suivre** dans l'en-tête de l'organisation pour ne plus recevoir ses annonces, ou sur **Suivre** pour les recevoir.
- **Par email** : désactivez **Activer les notifications par e-mail.** ; les notifications dans l'application continuent.
- **Dans l'application** : cliquez sur la cloche pour ouvrir vos notifications. **Inbox** les liste, avec **Tout marquer comme lu** en haut ; **Assignés** liste les tensions qui vous sont assignées.

Une assignation, la tenue d'un rôle et les droits de coordinateur ne peuvent pas être mis en sourdine à part : demandez à être désassigné, ou [quittez le rôle](_shorts/help.md#quitter-un-role).

## Invitations et votes

Certains changements attendent une réponse avant de s'appliquer : une invitation dans l'organisation, une invitation sur un rôle, une demande d'adhésion, ou une tension déplacée entre deux cercles que les deux coordinateurs doivent approuver. Chacun est un contrat, avec ses propres notifications :

- **À son ouverture**, la personne invitée et les coordinateurs du cercle sont notifiés, avec un lien pour accepter ou décliner. La cloche affiche un second badge pour cela, intitulé **Vous avez des contrats en attente**. Une personne invitée par email qui n'a pas de compte reçoit un email avec un lien pour s'inscrire. Voir [Invitations et adhésion](invitations.md).
- **À chaque commentaire**, les mêmes personnes sont notifiées. Répondre à l'email publie un commentaire sur le contrat.
- **Quand il est accepté**, le changement est enregistré sur la tension et notifié comme tout autre événement.
- **Quand il est décliné**, les personnes qui ont voté dessus sont notifiées dans l'application.

Les emails d'invitation et de vote dépendent aussi de **Activer les notifications par e-mail.**, et leur pied renvoie vers vos réglages email.
