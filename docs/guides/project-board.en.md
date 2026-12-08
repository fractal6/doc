---
title: Kanban board for team projects
description: Run team projects on a kanban board in Fractale. Create a project in a circle, pick columns, turn drafts into tensions, assign, label and review regularly.
---

# Kanban board for team projects

<div class="f6n-hero f6n-cyan">
--8<-- "g-project.html"
</div>

A Fractale project is your team's kanban board: columns of cards, where each card is a discussion thread, called a [tension](../glossary.md#tension), or a quick draft.

--8<-- "board.html"
“I take a card from Todo, drag it to In Progress, then to Done. The quick note I left as a draft becomes a tension the day it needs a discussion.”
{ .f6a-story }

## The scenario

A small web agency works in a **Web** circle that holds three roles: one [Coordinator](../glossary.md#coordinator) and two [Peers](../glossary.md#peer). A freelance copywriter works with them as a [Guest](../glossary.md#guest). The team runs the **Website redesign** project on one board, in four columns: **Todo**, **In Progress**, **Review** and **Done**.

```mermaid
graph LR
  web(("Web circle")) --> project["Website redesign"]
  project --> todo["Todo"]
  todo --> doing["In Progress"]
  doing --> review["Review"]
  review --> done["Done"]
```

## Run the project

1. **Create it in a circle.** In the **Overview** tab, click the **Web** circle, open the **Projects** tab and click **New project** (you must be a Coordinator of that circle, or the Owner). Give it a **Name** and a **Description**.
2. **Pick the columns.** Under **Column layout**, the default is **Simple Kanban** (**Todo**, **In Progress**, **Done**); the same menu lists your project templates. Rename, reorder or remove columns, add **Review** with **Add a column**, then click **Create**.
3. **Add tensions as cards.** On the board, click **Add tensions to project**, or **Add tensions here** in a column menu, and pick existing tensions.
4. **Capture drafts.** Click **+** in a column header, type a title and press **Enter**. A draft is a card without a thread; when it needs one, open its menu (**...**) and choose **Convert draft to tension**.
5. **Assign and label.** Click a card title to open it in a side panel, then set its **Assignees** and **Labels**, comment or **Subscribe**. To find cards, use the **Type to filter** bar.
6. **Move cards.** Drag a card to another column. To move several, select them with **Ctrl**+click (**Cmd**+click on macOS) or **Select all cards** in a column menu, then drag one of them. Columns can be dragged too.
7. **Close the project.** In the **Projects** tab, open the project menu (**...**) and click **Close**. **Reopen** it from the **Closed** list.

Details on columns, cards and templates are in [Projects and boards](../projects.md).

## Who can edit the board

| Who | How they get access |
|---|---|
| Coordinators of the project's circle, and the [Owner](../glossary.md#owner) | Always |
| **Collaborators** | Added by name in the project form or the **Project settings** |
| Members who hold a role | **Allow peers to edit** is ticked |
| [Guests](../glossary.md#guest) | **Allow guests to edit** is ticked |

Both boxes are off by default. Change them in the project form, or in **Project settings** from the board toolbar menu.

## Settings recipe

| Setting | Where | Value |
|---|---|---|
| Circle | **Overview** tab | **Web**, with one Coordinator role and two Peer roles |
| Column layout | **New project** form | **Simple Kanban** plus **Review** |
| Collaborators | **New project** form | The freelance copywriter |
| **Allow peers to edit** | **Permissions** | On, so the two Peers can move cards |
| **Allow guests to edit** | **Permissions** | Off; the copywriter is a collaborator already |
| Labels | **Settings** tab, **Labels** | `design`, `content`, `bug` |

!!! tip "A roadmap board"
    Columns take any name, so a second board with one column per quarter makes a roadmap. To get these columns back when you create another project, save them as a template in the **Settings** tab, **Project templates**.

## First steps

- **Step 1**: the Coordinator creates the project and the **Review** column, adds the copywriter as a collaborator and ticks **Allow peers to edit**.
- **Step 2**: the Coordinator creates the labels. See [Create and edit labels](../quick-help.md#org-label).
- **Step 3**: everyone dumps tasks as drafts in **Todo**.
- **Step 4**: the team converts the drafts worth discussing into tensions and assigns them.
- **Step 5**: then, at a regular rhythm, for example once a week, review the board:
    1. Filter by assignee and check that each person has one or two cards in **In Progress**.
    2. Move what is finished to **Done** and close those tensions. See [Close/Reopen tension](../quick-help.md#tension-close).
    3. Convert or delete the remaining drafts.
    4. Pick the next cards from **Todo**.

[Run your first project on fractale.co](https://fractale.co/signup){:target="_blank"}
