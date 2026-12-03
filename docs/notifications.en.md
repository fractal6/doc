---
title: Email notification settings and in-app notifications
description: "Who gets notified in Fractale, in the app and by email: what you receive, replying or opening tensions by email, and getting fewer notifications."
---

# Email notification settings and in-app notifications

Fractale notifies you, in the app and by email, of what happens on the [tensions](glossary.md#tension) you are involved in and in the circles where you hold a role; never of your own actions.

--8<-- "notify.html"
“I close a tension. Its assignee, its subscribers and the circle's coordinators are told, in the app and by email. I get nothing: I already know.”
{ .f6a-story }

Click the bell at the top of the page to see your notifications: **Inbox** lists them, with **Mark all as read** at the top; **Assigned** lists the tensions assigned to you.

Emails are on by default and go to the address of your account. To turn them off, open your username menu at the top right, click **Settings**, open **Notifications** and turn off **Enable email notifications.**

## Who gets notified

=== "What you receive"

    <table>
    <thead>
    <tr><th colspan="2">You are</th><th>Notification + email</th><th>Notification only</th></tr>
    </thead>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Involved in the tension</th><td><strong>Lead link</strong> of the role the tension is about, or <strong>assignee</strong></td><td>Created, comment, closed, reopened, mandate updated, someone takes or leaves a role</td><td>Everything else (moved, title, labels, assignees, mandate archived...)</td></tr>
    <tr><td><strong>Subscriber</strong>: you created, commented, closed or reopened the tension, or clicked <strong>Subscribe</strong></td><td>Created, comment, closed, reopened, mandate updated, someone takes or leaves a role</td><td>Mandate archived or unarchived</td></tr>
    <tr><td><strong>Mentioned</strong> with <code>@username</code></td><td>The message that mentions you</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="3" scope="rowgroup">Role in the receiving circle</th><td>[**Coordinator**](circle.md#coordinator) of the circle that receives the tension (if it has none: of the closest parent circle that has one)</td><td>Created, closed, mandate updated, someone takes or leaves a role</td><td>Mandate archived or unarchived, moved to another circle</td></tr>
    <tr><td>[**Owner**](circle.md#owner) of the organisation</td><td>Same as a Coordinator, for tensions sent to the root circle, or to a circle with no Coordinator up to the root</td><td>Same as a Coordinator</td></tr>
    <tr><td>[**Peer**](circle.md#peer) of the circle that receives the tension</td><td>Created, mandate updated</td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" rowspan="2" scope="rowgroup">Organisation-wide messages</th><td>Member of the circle targeted by an **Alert**, or of one of its sub-circles ([Guests](circle.md#guest) included if it is the root circle)</td><td>Creation of the Alert</td><td>-</td></tr>
    <tr><td><strong>Watching</strong> the organisation: you joined it or clicked <strong>Watch</strong></td><td>Creation of an <strong>Announcement</strong></td><td>-</td></tr>
    </tbody>
    <tbody>
    <tr><th class="notif-group" scope="rowgroup">Your own actions</th><td><strong>Author</strong> of the action</td><td>Never</td><td>Never</td></tr>
    </tbody>
    </table>

=== "Who your action notifies"

    | You... | Notification + email | Notification only |
    |---|---|---|
    | **Create a tension** | Lead link, assignees, subscribers, Coordinators, Peers | - |
    | **Comment** | Lead link, assignees, subscribers | - |
    | **Close** the tension | Lead link, assignees, subscribers, Coordinators | - |
    | **Reopen** the tension | Lead link, assignees, subscribers | - |
    | **Update a mandate** | Lead link, assignees, subscribers, Coordinators, Peers | - |
    | **Archive or unarchive a mandate** | - | Lead link, assignees, subscribers, Coordinators |
    | **Take or leave a role** | Lead link, assignees, subscribers, Coordinators | - |
    | **Move** the tension to another circle | - | Lead link, assignees, Coordinators |
    | **Make other changes** (title, labels, assignees, type...) | - | Lead link, assignees |
    | **Mention** `@username` | The mentioned member, for that message | - |
    | **Create an Alert** | Everyone with a role in the target circle or its sub-circles (Guests included if it is the root circle), instead of the usual recipients | - |
    | **Create an Announcement** | Everyone watching the organisation, instead of the usual recipients | - |

    You are never notified of your own action.

Anything not listed: no notification. For example, a Coordinator gets comments only if they are also subscribed, assigned, lead link or mentioned; click **Subscribe** to get them.

## Notification emails

Reply to a notification email and your reply is posted as a comment on the tension, under your name. Send it from the address of your account; attachments are added to the comment.

Each email ends with links:

- **View it on Fractale** opens the tension and marks the notification as read.
- **unsubscribe** stops notifications for this tension, or for all announcements of the organisation if it is an Announcement.
- **leave this organisation**, on an Alert, is the way to stop receiving its alerts.

### Open a tension by email { #email-to-circle }

You can open a new **Operational** tension in any active (non-archived) circle or role by sending an email to its Fractale address.

- **From**: send from the email address linked to your Fractale account. You must have permission to create tensions in the target circle – a member of the organisation, or a [Guest](circle.md#guest) when **Guests can create tensions** is enabled in [Organisation settings](settings.md#organisation).
- **To**: take the path after `/o/` (or `/t/`, `/p/`...) in the circle or role's URL and add `@fractale.co`:

| Target | Example URL | Email address |
|---|---|---|
| Root circle (organisation) | `fractale.co/o/my-org` | `my-org@fractale.co` |
| Sub-circle | `fractale.co/o/my-org/design` | `my-org/design@fractale.co` |
| Role in a sub-circle | `fractale.co/o/my-org/design/ux` | `my-org/design/ux@fractale.co` |

Fractale creates an open **Operational** tension in that circle or role, using the email subject as the title, the body as the opening message, and any email attachments (including inline images) as attachments on that message. You are automatically subscribed, and normal creation notifications apply.

## Get fewer notifications

- **On a tension**: click **Unsubscribe** in the **Notifications** box of the tension. Click **Subscribe** to follow it again.
- **On an organisation**: click **Unwatch** in the organisation header to stop its announcements.
- **By email**: turn off **Enable email notifications.**; notifications stay in the app.

As a lead link, assignee or Coordinator, you are notified as long as you hold that place: ask to be unassigned, or [leave the role](_shorts/help.md#leave-role).

## Invitations and votes

An invitation to the organisation or to a role, a request to join, and a circle or role moved between two circles (when you do not have Coordinator rights on both sides) wait for an answer before they apply. Each one is a [contract](tension.md#contracts), shown under a second badge on the bell: **You have pending contracts**.

- **When it opens and on each comment**, the invited person and the Coordinators of the circle are notified, with a link to accept or decline. Someone invited by email who has no account gets an email with a link to sign up. See [Invitations and membership](invitations.md).
- **When it is accepted**, the change is notified like any other event.
- **When it is declined**, the people who voted on it are notified in the app.
