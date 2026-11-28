---
title: "What can I do? Rights by goal and by status"
description: What can I do in a Fractale organisation? Find where to start for each goal, and what a visitor, guest, member, coordinator or owner is allowed to do.
---

# What can I do?

What can I do in an organisation? It depends on your goal and on your status; the two tables below answer both.

## By goal

| I want to… | Where and how | Read more |
|---|---|---|
| Map my teams and who does what | **Overview** tab, **+** button: add circles and roles | [Design your organisation layout](../guides/organisation-layout.md) |
| Track a task, an issue or a question | **+** button: open a [tension](../glossary.md#tension) | [Tensions](../tension.md) |
| Run a project on a kanban board | **Projects** tab | [Run a project with a board](../guides/project-board.md) |
| Bring people in | **Members** tab, **Invite people** | [Invitations and membership](../invitations.md) |
| Decide who sees a circle | Circle visibility: Public, Private or Secret | [Circles, roles and permissions](../circle.md) |
| Decide who can change a circle | Role authority (Peer or Coordinator) and circle governance mode | [Authority](../circle.md#authority) |
| Get fewer notifications | Unsubscribe from a tension, unwatch an organisation | [Notifications and email](../notifications.md) |
| Organise my own ideas and projects | A private organisation of your own | [Solo, ideas and projects](../guides/solo.md) |

## By status

Your status in an organisation is one of these; see the [glossary](../glossary.md) for each term.

- **Visitor**: not part of the organisation.
- **[Guest](../glossary.md#guest)**: invited, with no role.
- **[Member](../glossary.md#member)**: holds at least one role; the table assumes a [Peer](../glossary.md#peer) role.
- **[Coordinator](../glossary.md#coordinator)**: holds a Coordinator role in a circle.
- **[Owner](../glossary.md#owner)**: created the organisation or was made owner.

| Action | Visitor | Guest | Member | Coordinator | Owner |
|---|---|---|---|---|---|
| See public circles and their tensions | Yes | Yes | Yes | Yes | Yes |
| See private circles | No | Yes | Yes | Yes | Yes |
| Create a tension | No | If allowed[^guest] | Yes | Yes | Yes |
| Comment on a tension | No | Yes | Yes | Yes | Yes |
| Edit, label, close or reopen a tension | No | Own or assigned | Own or assigned | In their circle | Yes |
| Assign people to a tension | No | No | No | In their circle | Yes |
| Create and edit circles, roles and mandates | No | No | No | In their circle | Yes |
| Invite someone to the organisation | No | No | No | In the root circle | Yes |
| Invite someone to a role | No | No | No | In their circle | Yes |
| Create projects, labels and templates | No | No | No | In their circle | Yes |
| Edit a project board | No | If allowed[^project] | If allowed[^project] | In linked circles | Yes |
| Ask to join | If allowed[^join] | - | - | - | - |

[^guest]: When the organisation setting **Guests can create tensions** is on, which is the default.
[^project]: Project collaborators can always edit it. Otherwise the project settings decide whether members, and then guests, can edit it.
[^join]: Only in public organisations with **Users can join this organisation** on; a coordinator validates the request. See [Invitations and membership](../invitations.md).

!!! note "Scope of a Coordinator"
    "In their circle" also covers sub-circles that have no Coordinator role of their own. A secret circle is visible only to people who hold a role in it.

!!! tip "Agile circles"
    In a circle whose governance mode is **Agile**, every role holder of that circle has the Coordinator rights there, except for projects, labels and templates. See [Circles, roles and permissions](../circle.md).
