<style>
g { color: #1ca64c }
b { color: #209cee }
o { color: #e67e22 }
r { color: #ff5338 }
pr { color: #375a7f }
</style>

# Tensions

## Definition

Twitter use tweets, Gmail use e-mails, Fractale use tensions. A tension is a general communication object that is akin to an email and can be sent to any circle in Fractale. They are particularly suit to share, track and keep record of tasks, issues, ideas or questions.
Philosophically, a tension is defined as the distance between where you are and where you want to be.
A tension belong to a certain type according to the problem to deal with. There are five different types:

* **<g>Operational</g>**: A general category of tension for everyday activities. it could be a task, an issue or whatever that needs to be share in an organisation.
* **<b>Governance</b>**: For topics related to governance, organisational structure, mandates, etc.
* **<o>Help</o>**: For help requests, questions or clarifications.
* **<r>Alert</r>**: For alert requests, internal communication.
* **<pr>Announcement</pr>**: For announcement, external communication.

Each tension type has a notification policy and an access policy which limit respectively who will be notified at tension creation and who can do it.

Furthermore, tensions can be closed when they are solved, or reopen if needed. Closed tensions are not visible in default view, yet they can be searched and displayed.

User-defined labels can be attached to it which gives visual hints and filtering capabilities. 

Users can be assigned to tensions if they are in charge of them.

## Notifications

You are notified in the app (the bell in the top bar) and by email. Emails are on by default; turn them off with **Enable email notifications.** in **Settings > Notifications**.

| You are | Notification + email | Notification only |
|---|---|---|
| **Role lead** (you play the role the tension is about) or **assignee** | Created, comment, closed, reopened, mandate updated, someone takes or leaves a role | Everything else (moved, title, labels, assignees, mandate archived...) |
| **Subscriber**: you created, commented, closed or reopened the tension, or clicked **Subscribe** | Created, comment, closed, reopened, mandate updated, someone takes or leaves a role | Mandate archived or unarchived |
| **Coordinator** of the circle that receives the tension (if it has none: of the closest parent circle that has one) | Created, closed, mandate updated, someone takes or leaves a role | Mandate archived or unarchived, moved to another circle |
| **Owner** of the organisation | Same as a Coordinator, for tensions sent to the root circle, or to a circle with no Coordinator up to the root | Same as a Coordinator |
| **Peer** of the circle that receives the tension | Created, mandate updated | - |
| **Mentioned** with `@username` | The message that mentions you | - |
| Member of the circle targeted by an **<r>Alert</r>**, or of one of its sub-circles (Guests included if it is the root circle) | Creation of the alert | - |
| **Watching** the organisation (**Watch**) | Creation of an **<pr>Announcement</pr>** | - |
| **Author** of the action | Never | Never |

Anything not listed: no notification. For example, Coordinators are not notified of comments.

To receive less:

- **Unsubscribe** from a tension.
- **Unwatch** the organisation to stop announcements.
- Turn off emails in **Settings > Notifications**.

You can reply to a notification email: your reply is posted as a comment.
