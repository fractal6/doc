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

=== "What you receive"

    <table>
    <thead>
    <tr><th colspan="2">You are</th><th>Notification + email</th><th>Notification only</th></tr>
    </thead>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Involved in the tension</th><td><strong>Role lead</strong> (you play the role the tension is about) or <strong>assignee</strong></td><td>Created, comment, closed, reopened, mandate updated, someone takes or leaves a role</td><td>Everything else (moved, title, labels, assignees, mandate archived...)</td></tr>
    <tr><td><strong>Subscriber</strong>: you created, commented, closed or reopened the tension, or clicked <strong>Subscribe</strong></td><td>Created, comment, closed, reopened, mandate updated, someone takes or leaves a role</td><td>Mandate archived or unarchived</td></tr>
    <tr><td><strong>Mentioned</strong> with <code>@username</code></td><td>The message that mentions you</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Role in the receiving circle</th><td><strong>Coordinator</strong> of the circle that receives the tension (if it has none: of the closest parent circle that has one)</td><td>Created, closed, mandate updated, someone takes or leaves a role</td><td>Mandate archived or unarchived, moved to another circle</td></tr>
    <tr><td><strong>Owner</strong> of the organisation</td><td>Same as a Coordinator, for tensions sent to the root circle, or to a circle with no Coordinator up to the root</td><td>Same as a Coordinator</td></tr>
    <tr><td><strong>Peer</strong> of the circle that receives the tension</td><td>Created, mandate updated</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="2" scope="rowgroup">Organisation-wide messages</th><td>Member of the circle targeted by an <strong><r>Alert</r></strong>, or of one of its sub-circles (Guests included if it is the root circle)</td><td>Creation of the alert</td><td>-</td></tr>
    <tr><td><strong>Watching</strong> the organisation (<strong>Watch</strong>)</td><td>Creation of an <strong><pr>Announcement</pr></strong></td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" scope="rowgroup">Your own actions</th><td><strong>Author</strong> of the action</td><td>Never</td><td>Never</td></tr>
    </tbody>
    </table>

=== "Who your action notifies"

    | You... | Notification + email | Notification only |
    |---|---|---|
    | **Create a tension** | Role lead, assignees, subscribers, coordinators, peers | - |
    | **Comment** | Role lead, assignees, subscribers | - |
    | **Close** the tension | Role lead, assignees, subscribers, coordinators | - |
    | **Reopen** the tension | Role lead, assignees, subscribers | - |
    | **Update a mandate** | Role lead, assignees, subscribers, coordinators, peers | - |
    | **Archive or unarchive a mandate** | - | Role lead, assignees, subscribers, coordinators |
    | **Take or leave a role** | Role lead, assignees, subscribers, coordinators | - |
    | **Move** the tension to another circle | - | Role lead, assignees, coordinators |
    | **Make other changes** (title, labels, assignees, type...) | - | Role lead, assignees |
    | **Mention** `@username` | The mentioned member, for that message | - |
    | **Create an <r>Alert</r>** | Everyone with a role in the target circle or its sub-circles (Guests included if it is the root circle), instead of the usual recipients | - |
    | **Create an <pr>Announcement</pr>** | Everyone watching the organisation (**Watch**), instead of the usual recipients | - |

    You are never notified of your own action.

Anything not listed: no notification. For example, a Coordinator gets comments only if they are also subscribed, assigned, role lead or mentioned; click **Subscribe** to get them.

To receive less:

- **Unsubscribe** from a tension.
- **Unwatch** the organisation to stop announcements.
- Turn off emails in **Settings > Notifications**.

You can reply to a notification email: your reply is posted as a comment.
