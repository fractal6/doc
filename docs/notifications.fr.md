---
title: Réglages des notifications par email et dans l'appli
description: "Qui est notifié dans Fractale, dans l'appli et par email : ce que vous recevez, répondre ou ouvrir une tension par email, et en recevoir moins."
---

# Réglages des notifications par email et dans l'application

Fractale vous notifie, dans l'application et par email, de ce qui se passe sur les [tensions](glossary.md#tension) qui vous concernent et dans les cercles où vous tenez un rôle ; jamais de vos propres actions.

--8<-- "notify.html"
« Je ferme une tension. La personne assignée, les abonnés et les coordinateurs du cercle sont prévenus, dans l'application et par email. Je ne reçois rien : je le sais déjà. »
{ .f6a-story }

Cliquez sur la cloche en haut de la page pour voir vos notifications : **Inbox** les liste, avec **Tout marquer comme lu** en haut ; **Assignés** liste les tensions qui vous sont assignées.

Les emails sont activés par défaut et partent vers l'adresse de votre compte. Pour les couper, ouvrez le menu de votre nom d'utilisateur en haut à droite, cliquez sur **Paramètres**, ouvrez **Notifications** et désactivez **Activer les notifications par e-mail.**

## Qui est notifié

=== "Ce que vous recevez"

    <table>
    <thead>
    <tr><th colspan="2">Vous êtes</th><th>Notification + email</th><th>Notification seule</th></tr>
    </thead>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Impliqué dans la tension</th><td><strong>Référent</strong> du rôle dont parle la tension, ou <strong>assigné</strong></td><td>Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Tout le reste (déplacement, titre, étiquettes, assignés, mandat archivé...)</td></tr>
    <tr><td><strong>Abonné</strong> : vous avez créé, commenté, fermé ou rouvert la tension, ou cliqué sur <strong>S’abonner</strong></td><td>Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Mandat archivé ou désarchivé</td></tr>
    <tr><td><strong>Mentionné</strong> avec <code>@nom_utilisateur</code></td><td>Le message qui vous mentionne</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Rôle dans le cercle destinataire</th><td>[**Coordinateur**](circle.md#coordinator) du cercle qui reçoit la tension (s'il n'en a pas : du cercle parent le plus proche qui en a un)</td><td>Création, fermeture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Mandat archivé ou désarchivé, déplacement vers un autre cercle</td></tr>
    <tr><td>[**Propriétaire**](circle.md#owner) de l'organisation</td><td>Comme un coordinateur, pour les tensions envoyées au cercle racine, ou à un cercle sans coordinateur jusqu'à la racine</td><td>Comme un coordinateur</td></tr>
    <tr><td>[**Pair**](circle.md#peer) du cercle qui reçoit la tension</td><td>Création, mandat modifié</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="2" scope="rowgroup">Messages à toute l'organisation</th><td>Membre du cercle visé par une **Alerte**, ou d'un de ses sous-cercles ([invités](circle.md#guest) compris si c'est le cercle racine)</td><td>Création de l'alerte</td><td>-</td></tr>
    <tr><td>Vous <strong>suivez</strong> l'organisation : vous l'avez rejointe ou avez cliqué sur <strong>Suivre</strong></td><td>Création d'une <strong>Annonce</strong></td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" scope="rowgroup">Vos propres actions</th><td><strong>Auteur</strong> de l'action</td><td>Jamais</td><td>Jamais</td></tr>
    </tbody>
    </table>

=== "Qui votre action notifie"

    | Vous... | Notification + email | Notification seule |
    |---|---|---|
    | **Créez une tension** | Référent, assignés, abonnés, coordinateurs, pairs | - |
    | **Commentez** | Référent, assignés, abonnés | - |
    | **Fermez** la tension | Référent, assignés, abonnés, coordinateurs | - |
    | **Rouvrez** la tension | Référent, assignés, abonnés | - |
    | **Modifiez un mandat** | Référent, assignés, abonnés, coordinateurs, pairs | - |
    | **Archivez ou désarchivez un mandat** | - | Référent, assignés, abonnés, coordinateurs |
    | **Prenez ou quittez un rôle** | Référent, assignés, abonnés, coordinateurs | - |
    | **Déplacez** la tension vers un autre cercle | - | Référent, assignés, coordinateurs |
    | **Faites d'autres modifications** (titre, étiquettes, assignés, type...) | - | Référent, assignés |
    | **Mentionnez** `@nom_utilisateur` | Le membre mentionné, pour ce message | - |
    | **Créez une Alerte** | Tous ceux qui ont un rôle dans le cercle visé ou ses sous-cercles (invités compris si c'est le cercle racine), à la place des destinataires habituels | - |
    | **Créez une Annonce** | Tous ceux qui suivent l'organisation, à la place des destinataires habituels | - |

    Vous n'êtes jamais notifié de vos propres actions.

Ce qui n'est pas listé ne donne pas de notification. Par exemple, un coordinateur ne reçoit les commentaires que s'il est aussi abonné, assigné, référent ou mentionné ; cliquez sur **S’abonner** pour les recevoir.

## Les emails de notification

Répondez à un email de notification et votre réponse est publiée en commentaire sur la tension, sous votre nom. Envoyez-la depuis l'adresse de votre compte ; les pièces jointes sont ajoutées au commentaire.

Les emails sont rédigés en anglais. Chacun se termine par des liens :

- **View it on Fractale** ouvre la tension et marque la notification comme lue.
- **unsubscribe** arrête les notifications de cette tension, ou de toutes les annonces de l'organisation s'il s'agit d'une annonce.
- **leave this organisation**, sur une alerte, est le moyen de ne plus recevoir ses alertes.

### Ouvrir une tension par email { #email-to-circle }

Vous pouvez ouvrir une nouvelle tension **Opérationnel** dans n'importe quel cercle ou rôle actif (non archivé) en envoyant un email à son adresse Fractale.

- **Expéditeur** : envoyez depuis l'adresse email liée à votre compte Fractale. Vous devez avoir le droit de créer des tensions dans le cercle visé – être membre de l'organisation, ou [invité](circle.md#guest) lorsque **Les invités peuvent créer des tensions** est activé dans les [paramètres de l'organisation](settings.md#organisation).
- **Destinataire** : reprenez le chemin après `/o/` (ou `/t/`, `/p/`...) dans l'URL du cercle ou du rôle et ajoutez `@fractale.co` :

| Cible | Exemple d'URL | Adresse email |
|---|---|---|
| Cercle racine (organisation) | `fractale.co/o/my-org` | `my-org@fractale.co` |
| Sous-cercle | `fractale.co/o/my-org/design` | `my-org/design@fractale.co` |
| Rôle dans un sous-cercle | `fractale.co/o/my-org/design/ux` | `my-org/design/ux@fractale.co` |

Fractale crée une tension **Opérationnel** ouverte dans ce cercle ou ce rôle, avec l'objet de l'email comme titre, le corps comme message d'ouverture, et les pièces jointes (images intégrées comprises) jointes à ce message. Vous êtes automatiquement abonné et les notifications de création habituelles s'appliquent.

## Recevoir moins de notifications

- **Sur une tension** : cliquez sur **Se désabonner** dans l'encadré **Notifications** de la tension. Cliquez sur **S’abonner** pour la suivre à nouveau.
- **Sur une organisation** : cliquez sur **Ne plus suivre** dans l'en-tête de l'organisation pour ne plus recevoir ses annonces.
- **Par email** : désactivez **Activer les notifications par e-mail.** ; les notifications restent dans l'application.

En tant que référent, assigné ou coordinateur, vous êtes notifié tant que vous occupez cette place : demandez à être désassigné, ou [quittez le rôle](_shorts/help.md#quitter-un-role).

## Invitations et votes

Une invitation dans l'organisation ou sur un rôle, une demande d'adhésion, et un cercle ou un rôle déplacé entre deux cercles (lorsque vous n'avez pas les droits de coordinateur des deux côtés) attendent une réponse avant de s'appliquer. Chacun est un [contrat](tension.md#contracts), affiché sous un second badge de la cloche : **Vous avez des contrats en attente**.

- **À son ouverture et à chaque commentaire**, la personne invitée et les coordinateurs du cercle sont notifiés, avec un lien pour accepter ou décliner. Une personne invitée par email qui n'a pas de compte reçoit un email avec un lien pour s'inscrire. Voir [Invitations et adhésion](invitations.md).
- **Quand il est accepté**, le changement est notifié comme tout autre événement.
- **Quand il est décliné**, les personnes qui ont voté dessus sont notifiées dans l'application.
