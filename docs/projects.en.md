---
title: Projects and kanban boards
description: "Projects and kanban boards in Fractale: columns, cards made of tensions or drafts, templates, collaborators, edit permissions and closing a project."
---

# Projects and kanban boards

Projects and kanban boards let a circle follow its work: a project is a board of columns whose cards are [tensions](glossary.md#tension) or drafts.

--8<-- "board.html"
A board: cards move from Todo to In Progress to Done, and a draft card turns into a tension.

For a step-by-step example, see [Run a project with a board](guides/project-board.md).

## Projects

A project belongs to the circle where it was created and is listed in that circle's **Projects** tab, under **Open** or **Closed**. The tab also lists the **Sub-circle projects**.

A project has a **Name** (100 characters at most), an optional **Description** (280 characters at most), a column layout, **Collaborators** and **Permissions**. Anyone who can see the circle can see its projects; collaborators can always see them.

Creating a project needs Coordinator rights on the circle, or to be an [Owner](circle.md#owner): in the **Projects** tab, click **New project**. From the project menu (**...**) in the list, the same people can **Edit** it, **Move** it to another circle, and **Close** or **Reopen** it.

## Columns

Columns are free text: each has a name, a description and a colour. On the board, the **Add column** box after the last column adds one, and the column menu (**...**) has **Edit**, **Add tensions here**, **Select all cards**, **Delete column** and **Remove items from this column**. Drag a column header to reorder the columns.

Tensions added with **Add tensions to project** land in a **Triage** column at the start of the board. This column has no menu, cannot be moved, and is hidden while it is empty.

## Cards

A card is one of two kinds:

- **A tension**: the card opens the tension, with its comments, labels and assignees. A tension can be on several projects.
- **A draft**: a title and an optional message, without a discussion thread. Create one with the **+** of a column header; the first line is the title. When it needs a thread, open its menu and choose **Convert draft to tension**, or **Delete draft**.

To add existing tensions, click **Add tensions to project** on the board, or **Add tensions here** in a column menu. From a tension page, the **Projects** section adds the tension to a project.

Drag a card to move it. Click a card to select it, **Ctrl**+click (**Cmd**+click on macOS) to select more, or use **Select all cards** in a column menu; dragging one selected card moves the whole selection. Adding a tension to a project and moving its card show up in the tension history.

## Templates

A new project starts with the **Simple Kanban** layout: **Todo**, **In Progress** and **Done**. The same menu lists the project templates available in the circle and **Create a new project template**.

Project templates are managed in the **Settings** tab, under **Project templates**. A template defined in a circle with the recursive option on is also available in its sub-circles. Creating and editing templates needs Coordinator rights on that circle.

## Who can edit a board

Editing the board means adding, moving and removing columns, cards and drafts. These people can do it:

| Who | When |
|---|---|
| Coordinators of the project's circle, and the Owners | Always |
| **Collaborators** | Always; add them in the project form or in **Project settings** |
| Members who hold a role | **Allow peers to edit** is on |
| [Guests](circle.md#guest) | **Allow guests to edit** is on; ticking it also ticks **Allow peers to edit** |

Both options are off by default. Change them in the project form, or in the **Permissions** section of **Project settings**, opened from the board toolbar.

!!! note
    Collaborators and the two options open the board only. Renaming, moving, closing the project and changing its settings still need Coordinator rights on its circle.
