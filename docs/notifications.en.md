---
title: Email notification settings and in-app notifications
description: Email notification settings in Fractale. Why you got a notification, which events send an email, replying by email, and how to get fewer notifications.
---

# Email notification settings and in-app notifications

Email notification settings decide whether the in-app notifications you get, in the bell at the top of the page, also reach your inbox; who is notified depends on how you relate to each [tension](glossary.md#tension).

--8<-- "notify.html"
An event on a tension reaches its assignee, its subscribers and the circle's coordinators, in the app and by email; the author of the event gets nothing.

## Why did I get this?

Each change on a tension, such as a new comment or a close, is an event. You are notified of it for the first reason in this table that applies to you:

| You are | You are notified of |
|---|---|
| Mentioned with `@username` in the tension or a comment | The event that mentions you |
| The holder of the role the tension describes | Every event |
| Assigned to the tension | Every event |
| Subscribed to the tension | Creation, comments, close, reopen, mandate changes, archiving, and people joining, leaving or taking a role |
| A [Coordinator](circle.md#coordinator) of the receiving circle[^coordo] | Creation, close, mandate changes, archiving, people joining, leaving or taking a role, and moves to another circle. Not comments or reopens |
| A [Peer](circle.md#peer) of the receiving circle | Creation and mandate changes only |
| The person who made the change | Nothing |

[^coordo]: If the circle has no Coordinator, the Coordinators of the closest parent circle that has one. See [Scope of authority](circle.md#authority).

Two tension types reach more people, at creation only; after that, the table above applies:

- **Alert**: everyone who holds a role in the receiving circle or its sub-circles. An Alert sent to the root circle reaches every member of the organisation, [Guests](glossary.md#guest) included.
- **Announcement**: everyone who watches the organisation. You start watching an organisation when you join it.

You are subscribed to a tension when you create it, comment on it, close it or reopen it. A mention only counts for members of the organisation.

## Email

Email is off or on for your whole account:

1. Open your username menu at the top right and click **Settings**.
2. Open **Notifications**.
3. Turn **Enable email notifications.** on or off. It is on by default.

Emails go to the address of your account, which you confirmed when you signed up.

When email is on, you get an email for an in-app notification about one of these events: creation, comment, close, reopen, mandate change, and people joining, leaving or taking a role. Changes to labels, assignees or the title, archiving, and moves never send an email. Two exceptions narrow it down:

- As a Peer of the circle, you get an email only for creation and mandate changes.
- As a Coordinator of the circle, you get no email for a comment alone.

### Reply by email

Reply to a notification email and your reply is posted as a comment on the tension, under your name. It must come from the address of your account, and you need the right to comment on that tension. The quoted original message is removed, and attachments are added to the comment.

### The email footer

Each email ends with the reason you got it and a **View it on Fractale** link, which also marks the notification as read. Depending on the reason, it adds:

| Reason | Link in the footer |
|---|---|
| You are subscribed to the tension | **unsubscribe** from this tension |
| You are watching the organisation (Announcement) | **unsubscribe** from all announcements of the organisation |
| You are a member under the circle (Alert) | **leave this organisation** to stop receiving its alerts |

## Get fewer notifications

- **On a tension**: in the **Notifications** box of the tension, click **Unsubscribe**. Click **Subscribe** to follow it again.
- **On an organisation**: click **Unwatch** in the organisation header to stop receiving its announcements, or **Watch** to receive them.
- **By email**: turn off **Enable email notifications.**; in-app notifications keep working.
- **In the app**: click the bell to open your notifications. **Inbox** lists them, with **Mark all as read** at the top; **Assigned** lists the tensions assigned to you.

Assignment, role holding and Coordinator rights cannot be muted on their own: ask to be unassigned, or [leave the role](_shorts/help.md#leave-role).

## Invitations and votes

Some changes wait for an answer before they apply: an invitation to the organisation, an invitation to a role, a request to join, or a tension moved between two circles that both Coordinators must approve. Each one is a contract, with its own notifications:

- **When it opens**, the invited person and the Coordinators of the circle are notified, with a link to accept or decline. The bell shows a second badge for it, titled **You have pending contracts**. Someone invited by email who has no account gets an email with a link to sign up. See [Invitations and membership](invitations.md).
- **On a comment**, the same people are notified. Replying to the email posts a comment on the contract.
- **When it is accepted**, the change is recorded on the tension and notified like any other event.
- **When it is declined**, the people who voted on it are notified in the app.

Invitation and vote emails also depend on **Enable email notifications.**, and their footer links to your email settings.
