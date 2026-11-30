<style>
g { color: #1ca64c }
b { color: #209cee }
o { color: #e67e22 }
r { color: #ff5338 }
pr { color: #375a7f }
</style>

# Tensions

## Définition

Twitter utilise des tweets, Gmail utilise des e-mails, Fractale utilise des tensions. Une tension est un objet de communication général qui s'apparente à un email et peut être envoyé à n'importe quel cercle dans Fractale. Elle sont particulièrement adaptées pour partager, suivre et garder une trace des tâches, problèmes, idées ou questions.
Philosophiquement, une tension est définie comme la distance entre l'endroit où vous êtes et celui où vous voulez être.
Une tension appartient à un certain type en fonction du problème à traiter. Il existe cinq types différents :

* **<g>Opérationnel</g>** : Une catégorie générale de tension pour les activités quotidiennes. Cela peut être une tâche, un problème ou tout ce qui doit être partagé dans une organisation.
* **<b>Gouvernance</b>** : Pour les sujets relatifs à la gouvernance, la structure de l'organisation, les mandats, etc.
* **<o>Help</o>** : Pour les demandes d'aide, les questions ou les clarifications.
* **<r>Alert</r>** : Pour les alertes, communication interne.
* **<pr>Annonce</pr>** : Pour les annonces, communication externe.

Chaque type de tension a une politique de notification et une politique d'accès limitant respectivement  qui sera notifié lors de la création de la tension et qui peut le faire.

En outre, les tensions peuvent être fermées lorsqu'elles sont résolues, ou rouvertes si nécessaire. Les tensions fermées ne sont pas visibles dans la vue par défaut, mais elles peuvent être recherchées et affichées.

Des étiquettes définies par l'utilisateur peuvent y être attachées, ce qui donne des indications visuelles et des capacités de filtrage.

Les utilisateurs peuvent être affectés à des tensions s'ils en ont la charge.

## Notifications

Vous êtes notifié dans l'application (la cloche en haut de l'écran) et par email. Les emails sont activés par défaut ; pour les couper, décochez **Activer les notifications par e-mail.** dans **Paramètres > Notifications**.

=== "Ce que vous recevez"

    <table>
    <thead>
    <tr><th colspan="2">Vous êtes</th><th>Notification + email</th><th>Notification seule</th></tr>
    </thead>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Impliqué dans la tension</th><td><strong>Titulaire du rôle</strong> (vous jouez le rôle dont parle la tension) ou <strong>assigné</strong></td><td>Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Tout le reste (déplacement, titre, étiquettes, assignés, mandat archivé...)</td></tr>
    <tr><td><strong>Abonné</strong> : vous avez créé, commenté, fermé ou rouvert la tension, ou cliqué sur <strong>S’abonner</strong></td><td>Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Mandat archivé ou désarchivé</td></tr>
    <tr><td><strong>Mentionné</strong> avec <code>@pseudo</code></td><td>Le message qui vous mentionne</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Rôle dans le cercle destinataire</th><td><strong>Coordinateur</strong> du cercle qui reçoit la tension (s'il n'en a pas : du cercle parent le plus proche qui en a un)</td><td>Création, fermeture, mandat modifié, quelqu'un prend ou quitte un rôle</td><td>Mandat archivé ou désarchivé, déplacement vers un autre cercle</td></tr>
    <tr><td><strong>Owner</strong> de l'organisation</td><td>Comme un coordinateur, pour les tensions envoyées au cercle racine, ou à un cercle sans coordinateur jusqu'à la racine</td><td>Comme un coordinateur</td></tr>
    <tr><td><strong>Pair</strong> du cercle qui reçoit la tension</td><td>Création, mandat modifié</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="2" scope="rowgroup">Messages à toute l'organisation</th><td>Membre du cercle visé par une <strong><r>Alert</r></strong>, ou d'un de ses sous-cercles (Guests compris si c'est le cercle racine)</td><td>Création de l'alerte</td><td>-</td></tr>
    <tr><td>Vous <strong>suivez</strong> l'organisation (<strong>Suivre</strong>)</td><td>Création d'une <strong><pr>Annonce</pr></strong></td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" scope="rowgroup">Vos propres actions</th><td><strong>Auteur</strong> de l'action</td><td>Jamais</td><td>Jamais</td></tr>
    </tbody>
    </table>

=== "Qui votre action notifie"

    | Vous... | Notification + email | Notification seule |
    |---|---|---|
    | **Créez une tension** | Titulaire du rôle, assignés, abonnés, coordinateurs, pairs | - |
    | **Commentez** | Titulaire du rôle, assignés, abonnés | - |
    | **Fermez** la tension | Titulaire du rôle, assignés, abonnés, coordinateurs | - |
    | **Rouvrez** la tension | Titulaire du rôle, assignés, abonnés | - |
    | **Modifiez un mandat** | Titulaire du rôle, assignés, abonnés, coordinateurs, pairs | - |
    | **Archivez ou désarchivez un mandat** | - | Titulaire du rôle, assignés, abonnés, coordinateurs |
    | **Prenez ou quittez un rôle** | Titulaire du rôle, assignés, abonnés, coordinateurs | - |
    | **Déplacez** la tension vers un autre cercle | - | Titulaire du rôle, assignés, coordinateurs |
    | **Faites d'autres modifications** (titre, étiquettes, assignés, type...) | - | Titulaire du rôle, assignés |
    | **Mentionnez** `@pseudo` | Le membre mentionné, pour ce message | - |
    | **Créez une <r>Alert</r>** | Tous ceux qui ont un rôle dans le cercle visé ou ses sous-cercles (Guests compris si c'est le cercle racine), à la place des destinataires habituels | - |
    | **Créez une <pr>Annonce</pr>** | Tous ceux qui suivent l'organisation (**Suivre**), à la place des destinataires habituels | - |

    Vous n'êtes jamais notifié de vos propres actions.

Ce qui n'est pas listé ne donne pas de notification. Par exemple, un coordinateur ne reçoit les commentaires que s'il est aussi abonné, assigné, titulaire du rôle ou mentionné ; cliquez sur **S’abonner** pour les recevoir.

Pour en recevoir moins :

- **Se désabonner** d'une tension.
- **Ne plus suivre** l'organisation pour ne plus recevoir ses annonces.
- Couper les emails dans **Paramètres > Notifications**.

Vous pouvez répondre à un email de notification : votre réponse est publiée en commentaire.
