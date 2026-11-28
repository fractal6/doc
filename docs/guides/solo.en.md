---
title: Mind map and personal kanban for ideas and projects
description: Use Fractale alone as a mind map and personal kanban for ideas and projects. Branches as circles, notes in mandates, drafts as an idea inbox.
---

# A mind map and personal kanban for ideas and projects

Fractale works alone too, as a mind map and personal kanban for ideas and projects: a private organisation is your map, and a board is your to-do list.

--8<-- "mindmap.html"
Ideas branch out from a centre as nested circles, and one of them becomes a card on a board.

## The scenario

Léa is a freelance designer. She juggles clients, ideas for side projects and paperwork. She creates a private organisation, **Lea Studio**, that only she can see, and uses it as her second brain.

```mermaid
graph TD
  root(("Lea Studio")) --> clients(("Clients"))
  root --> ideas(("Ideas"))
  root --> admin(("Admin"))
  clients --> acme(("Acme"))
  clients --> bakery(("Bakery"))
  ideas --> writing(("Writing"))
  ideas --> side(("Side projects"))
  root -.-> board["Board: Personal kanban"]
```

## The mind map

The organisation map is the mind map. Each branch is a team space, called a [circle](../glossary.md#circle): **Clients**, **Ideas** and **Admin**. Each sub-branch is a sub-circle: one per client, one per kind of idea.

!!! note
    The map is made of nested circles, drawn inside one another. It is not a node-and-line mind map editor: you add and arrange branches with forms, not by drawing links.

## The second brain

Each circle has a [mandate](../glossary.md#mandate), a short document with a **Purpose**, **Accountabilities**, **Domains** and **Policies**. Léa uses it as the notes page of each branch: what the client wants, what the idea is about, which rules she follows for invoices.

The history stays with it: each mandate keeps its **Revisions**, and the **Activity** panel of the **Overview** tab shows the recent activity of the focused circle.

## The idea inbox

A thought goes to the board first, as a draft: one line, no form. When an idea is worth tracking, Léa converts the draft into a discussion thread, called a [tension](../glossary.md#tension), and tags it with a label: `idea` for things to try, `someday` for things to keep.

## The personal kanban

A board, called a project, holds cards in columns. Léa's board is **Personal kanban**, with four columns: **Inbox**, **Exploring**, **Doing** and **Done**. Drafts land in **Inbox**, then move right as work goes on. See [Projects and boards](../projects.md).

## Settings recipe

| Setting | Where | Value |
|---|---|---|
| Organisation visibility | **New Organisation** form | **Private** |
| Branches | **Overview** tab, **+** button, **Circle** tab | Clients, Ideas, Admin, then sub-circles |
| Labels | **Settings** tab, **Labels**, **+ Label** | `idea`, `someday` |
| Board columns | **Projects** tab, **New project**, **Column layout** | Start from **Simple Kanban**, rename and **Add a column** |

## First week

1. Day 1: sign up, then create **Lea Studio** as a **Private** organisation from **New Organisation** in the menu under your username. See the [Quick start](../start/quickstart.md).
2. Day 1: add the three circles, then one sub-circle per active client. See [Create circle](../_shorts/help.md#create-circle).
3. Day 2: write the **Purpose** of each circle; it can stay one line.
4. Day 2: in **Settings**, **Labels**, create `idea` and `someday`. See [Create and edit labels](../_shorts/help.md#create-and-edit-labels).
5. Day 3: in the **Projects** tab of the root circle, click **New project**, name it **Personal kanban**, keep the **Simple Kanban** layout, rename **Todo** to **Inbox**, **In Progress** to **Doing**, add **Exploring** with **Add a column**, move it after **Inbox**, then click **Create**.
6. All week: capture each idea as a draft with the **+** button of the **Inbox** column. The first line is the title and **Shift+Enter** starts the message; **Enter** saves and **Esc** cancels.
7. End of week: open the menu (**...**) of each draft and choose **Convert draft to tension** or **Delete draft**. Drag the rest across columns.

## Later: invite a collaborator

When a client or a partner joins in, invite them from the **Members** tab with **Invite people**. They join as a [Guest](../glossary.md#guest), a member with no role.

To let them work on your board, add them to the project **Collaborators**, or tick **Allow guests to edit** in the **Project settings**. See [Invitations and membership](../invitations.md).

[Create your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
