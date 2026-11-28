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

| Vous êtes | Notification + email | Notification seule |
|---|---|---|
| **Titulaire du rôle** (vous jouez le rôle dont parle la tension) ou **assigné** | Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle | Tout le reste (déplacement, titre, étiquettes, assignés, mandat archivé...) |
| **Abonné** : vous avez créé, commenté, fermé ou rouvert la tension, ou cliqué sur **S’abonner** | Création, commentaire, fermeture, réouverture, mandat modifié, quelqu'un prend ou quitte un rôle | Mandat archivé ou désarchivé |
| **Coordinateur** du cercle qui reçoit la tension (s'il n'en a pas : du cercle parent le plus proche qui en a un) | Création, fermeture, mandat modifié, quelqu'un prend ou quitte un rôle | Mandat archivé ou désarchivé, déplacement vers un autre cercle |
| **Owner** de l'organisation | Comme un coordinateur, pour les tensions envoyées au cercle racine, ou à un cercle sans coordinateur jusqu'à la racine | Comme un coordinateur |
| **Pair** du cercle qui reçoit la tension | Création, mandat modifié | - |
| **Mentionné** avec `@pseudo` | Le message qui vous mentionne | - |
| Membre du cercle visé par une **<r>Alert</r>**, ou d'un de ses sous-cercles (Guests compris si c'est le cercle racine) | Création de l'alerte | - |
| Vous **suivez** l'organisation (**Suivre**) | Création d'une **<pr>Annonce</pr>** | - |
| **Auteur** de l'action | Jamais | Jamais |

Ce qui n'est pas listé ne donne pas de notification. Par exemple, les coordinateurs ne sont pas notifiés des commentaires.

Pour en recevoir moins :

- **Se désabonner** d'une tension.
- **Ne plus suivre** l'organisation pour ne plus recevoir ses annonces.
- Couper les emails dans **Paramètres > Notifications**.

Vous pouvez répondre à un email de notification : votre réponse est publiée en commentaire.
