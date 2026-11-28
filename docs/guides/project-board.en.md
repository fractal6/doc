---
title: Kanban board for team projects
description: Run team projects on a kanban board in Fractale. Create a project in a circle, pick columns, turn drafts into tensions, assign, label and review weekly.
---

# Kanban board for team projects

A project in Fractale is a kanban board for team projects: columns of cards, where each card is a discussion thread, called a [tension](../glossary.md#tension), or a quick draft.

--8<-- "board.html"
A board: cards move from Todo to In Progress to Done, and a draft card turns into a tension.

## The scenario

Atelier Nova is a small web agency. Its **Web** circle holds three roles: Sam is the [Coordinator](../glossary.md#coordinator), Inès and Tom are [Peers](../glossary.md#peer). A freelance copywriter, Jo, is a [Guest](../glossary.md#guest). They run the **Website redesign** project on one board, with a **Review** column added to the default layout.

```mermaid
graph LR
  web(("Web circle")) --> project["Website redesign"]
  project --> todo["Todo"]
  todo --> doing["In Progress"]
  doing --> review["Review"]
  review --> done["Done"]
```

## Run the project

1. **Create it in a circle.** Click the **Web** circle on the map, open the **Projects** tab and click **New project**. Creating a project needs Coordinator rights on that circle, or to be the Owner. Give it a **Name** and a **Description**.
2. **Pick the columns.** Under **Column layout**, the default is **Simple Kanban** (**Todo**, **In Progress**, **Done**). The same menu lists the project templates of the circle and of its parent circles, and **Create a new project template**. Rename, reorder or remove columns, add **Review** with **Add a column**, then click **Create**.
3. **Add tensions as cards.** On the board, click **Add tensions to project**, or use **Add tensions here** in a column menu, and pick existing tensions.
4. **Capture drafts.** Click **+** in a column header and type: the first line is the title, **Shift+Enter** starts the message, **Enter** saves. A draft is a card without a thread. When it needs one, open its menu (**...**) and choose **Convert draft to tension**.
5. **Assign and label.** Click a card title to open it in a side panel, then set its **Assignees** and **Labels**, comment or **Subscribe**. To find cards, use the **Type to filter** bar and its label and assignee filters.
6. **Select several cards and drag.** Click a card to select it, **Ctrl**+click (**Cmd**+click on macOS) to add more, or use **Select all cards** in a column menu. Dragging one selected card moves the whole selection. Columns can be dragged too.
7. **Close the project.** In the **Projects** tab, open the project menu (**...**) and click **Close**. Closed projects are listed under **Closed**, where **Reopen** brings them back.

Details on columns, cards and templates are in [Projects and boards](../projects.md).

## Who can edit the board

These people can change the board:

| Who | How they get access |
|---|---|
| Coordinators of the linked circles, and the [Owner](../glossary.md#owner) | Always |
| **Collaborators** | Added by name in the project form or the **Project settings** |
| Members who hold a role | **Allow peers to edit** is ticked |
| [Guests](../glossary.md#guest) | **Allow guests to edit** is ticked; this also ticks **Allow peers to edit** |

Both boxes are off by default. Change them in the project form, or in **Project settings** from the menu icon of the board toolbar.

## Settings recipe

| Setting | Where | Value |
|---|---|---|
| Circle | **Overview** tab | **Web**, governance **Coordinated** |
| Column layout | **New project** form | **Simple Kanban** plus **Review** |
| Collaborators | **New project** form | Jo, the copywriter |
| **Allow peers to edit** | **Permissions** | On, so Inès and Tom can move cards |
| **Allow guests to edit** | **Permissions** | Off; Jo is a collaborator already |
| Labels | **Settings** tab, **Labels** | `design`, `content`, `bug` |

!!! tip "A roadmap board"
    Columns are free text, so a second board with one column per quarter makes a simple roadmap. Save the layout in **Settings**, **Project templates** to reuse it in the sub-circles.

## First week

1. Day 1: Sam creates the project and the **Review** column, adds Jo as a collaborator and ticks **Allow peers to edit**.
2. Day 1: Sam creates the labels. See [Create and edit labels](../_shorts/help.md#create-and-edit-labels).
3. Day 2: everyone dumps tasks as drafts in **Todo**.
4. Day 3: the team converts the drafts worth discussing into tensions and assigns them.
5. Every Monday, 15 minutes, the weekly review:
    1. Filter by assignee and check that each person has one or two cards in **In Progress**.
    2. Move what is finished to **Done** and close those tensions. See [Close/Reopen tension](../_shorts/help.md#closereopen-tension).
    3. Convert or delete the remaining drafts.
    4. Pick the next cards from **Todo**.

[Run your first project on fractale.co](https://fractale.co/signup){:target="_blank"}
