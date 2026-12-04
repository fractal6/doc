---
title: "What you can do in Fractale: by goal and by status"
description: What can I do in a Fractale organisation? Find where to start for each goal, and what a visitor, guest, member, coordinator or owner is allowed to do.
---

# What you can do in an organisation

Find where to start for your goal, then check what your status in the organisation allows.

## By goal

| I want to… | Where and how | Read more |
|---|---|---|
| Track a task, an issue or a question | **+** button: open a [tension](../glossary.md#tension) | [Tensions](../tension.md) |
| Run a project on a kanban board | **Projects** tab | [Run a project with a board](../guides/project-board.md) |
| Organise my own ideas and projects | A private organisation | [Solo, ideas and projects](../guides/solo.md) |
| Bring people in | **Members** tab, **Invite people** | [Invitations and membership](../invitations.md) |
| Get fewer notifications | Unsubscribe from a tension, unwatch an organisation | [Notifications and email](../notifications.md) |
| Map my teams and who does what | **Overview** tab, **+** button | [Design your organisation layout](../guides/organisation-layout.md) |
| Decide who sees a circle | Circle visibility | [Circles, roles and permissions](../circle.md) |
| Decide who can change a circle | Role authority and circle governance mode | [Authority](../circle.md#authority) |
| Customise terminology or organisation settings | **Settings** tab | [Organisation settings](../settings.md) |
| Migrate an existing organisation from HolaSpirit | **New Organisation**, **Import an organisation** | [Import an organisation](../guides/import.md) |

## By status

- **Visitor**: not part of the organisation.
- **[Guest](../glossary.md#guest)**: invited, with no role.
- **[Member](../glossary.md#member)**: holds at least one role; the table assumes a [Peer](../glossary.md#peer) role.
- **[Coordinator](../glossary.md#coordinator)**: holds a Coordinator role in a circle.
- **[Owner](../glossary.md#owner)**: created the organisation or was made Owner.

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

[^guest]: If the organisation setting **Guests can create tensions** is on (the default).
[^project]: Project collaborators always can; otherwise the project settings decide.
[^join]: In public organisations with **Users can join this organisation** on; a coordinator approves the request. See [Invitations and membership](../invitations.md).

!!! note "Scope of a Coordinator"
    "In their circle" also covers sub-circles that have no Coordinator role of their own. A secret circle is visible only to people who hold a role in it.

!!! tip "Agile circles"
    In an **Agile** circle, every role holder there has Coordinator rights, except for projects, labels and templates. See [Circles, roles and permissions](../circle.md).
