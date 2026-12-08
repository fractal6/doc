---
title: Personal kanban and mind map for ideas and projects
description: Use Fractale alone as a personal kanban and mind map for ideas and projects. One board, drafts as an idea inbox, then branches as circles when it grows.
---

# A personal kanban and mind map for ideas and projects

<div class="f6n-hero f6n-pink">
--8<-- "g-solo.html"
</div>

Use Fractale on your own as a personal kanban and mind map for ideas and projects: a private organisation with one board as your to-do list and, when it grows, branches as your map.

--8<-- "mindmap.html"
“I start with one board and fill it with cards. When it gets crowded, I add branches as circles, and each subject goes to its branch.”
{ .f6a-story }

## The scenario

You work alone, say as a freelance designer: you juggle clients, ideas for side projects and paperwork. You create a private organisation and start with a single board. The branches come later, once the board gets crowded.

```mermaid
graph LR
  inbox["Inbox"] --> exploring["Exploring"]
  exploring --> doing["Doing"]
  doing --> done["Done"]
```

## The personal kanban

A board, called a project, holds cards in columns. The board, **Personal kanban**, has four columns: **Inbox**, **Exploring**, **Doing** and **Done**. Cards land in **Inbox** and move right as work goes on. See [Projects and boards](../projects.md).

## The idea inbox

Put a thought on the board first, as a one-line draft. When an idea is worth tracking, convert the draft into a discussion thread, called a [tension](../glossary.md#tension), and tag it with a label: `idea` for things to try, `someday` for things to keep. Keep your notes on it as comments and close it when it is done.

## When it grows: the mind map { #mind-map }

When one board mixes clients, ideas and paperwork, add [branches](../glossary.md#branch), each one a space called a [circle](../glossary.md#circle): **Clients**, **Ideas** and **Admin**. Then add sub-branches, which are sub-circles: one per client, one per kind of idea. The organisation map becomes your mind map.

```mermaid
graph TD
  root(("Your organisation")) --> clients(("Clients"))
  root --> ideas(("Ideas"))
  root --> admin(("Admin"))
  clients --> clienta(("Client A"))
  clients --> clientb(("Client B"))
  ideas --> writing(("Writing"))
  ideas --> side(("Side projects"))
  root -.-> board["Board: Personal kanban"]
```

Open new tensions in the right branch, and send the older ones there with **Move** on the tension page. A branch can have its own board too.

!!! note
    The map draws circles inside one another, not nodes joined by lines. You add branches with forms, not by drawing.

!!! tip "Not too early"
    Each branch is one more place to look, and labels are often enough at first. See [Do you need circles yet?](organisation-layout.md#when-to-add-circles)

## The second brain

Each circle has a [mandate](../glossary.md#mandate), a short document with a **Purpose**, **Accountabilities**, **Domains** and **Policies**. Use it as the notes page of each branch: what the client wants, what the idea is about, which rules you follow for invoices.

Each mandate keeps its **Revisions**, and the **Activity** panel of the **Overview** tab shows what changed recently.

## Settings recipe

| Setting | Where | Value |
|---|---|---|
| Organisation visibility | **New Organisation** form | **Private** |
| Board columns | **Projects** tab, **New project**, **Column layout** | Start from **Simple Kanban**, rename and **Add a column** |
| Labels | **Settings** tab, **Labels**, **+ Label** | `idea`, `someday` |
| Branches, later | **Overview** tab, **+** button, **Circle** tab | Clients, Ideas, Admin, then sub-circles |

## First steps

- **Step 1**: sign up, then create a **Private** organisation, with the name of your choice, from **New Organisation** in the menu under your username. See the [Quick start](../start/quickstart.md).
- **Step 2**: in the **Projects** tab, click **New project** and name it **Personal kanban**. Keep the **Simple Kanban** layout, rename **Todo** to **Inbox** and **In Progress** to **Doing**, add **Exploring** after **Inbox** with **Add a column**, then click **Create**.
- **Step 3**: in **Settings**, **Labels**, create `idea` and `someday`. See [Create and edit labels](../quick-help.md#org-label).
- **Step 4**: capture each idea as a draft with the **+** button of the **Inbox** column; type a title and press **Enter**.
- **Step 5**: at a regular rhythm, for example once a week, sort the drafts: open the menu (**...**) of each draft and choose **Convert draft to tension** or **Delete draft**. Drag the rest across columns.
- **Step 6**: when the board gets crowded, add the three circles, then one sub-circle per active client, and write the **Purpose** of each; one line is enough. See [Create circle](../quick-help.md#circle-create).

## Later: invite a collaborator

When a client or a partner joins in, invite them from the **Members** tab with **Invite people**. They join as a [Guest](../glossary.md#guest), with no role. To let them work on your board, add them to the project **Collaborators**, or tick **Allow guests to edit** in the **Project settings**. See [Invitations and membership](../invitations.md).

[Create your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
