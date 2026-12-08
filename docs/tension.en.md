---
title: "Tensions: discussions, tasks and governance"
description: "Discuss, track tasks and run governance in Fractale tensions: types, Markdown, @mentions, labels, assignees, subscriptions, search and export."
---

<style>
g { color: #1ca64c }
b { color: #209cee }
o { color: #e67e22 }
r { color: #ff5338 }
pr { color: #375a7f }
</style>

# Tensions: discussions, tasks and governance

A discussion thread sent to a [circle](glossary.md#circle) or a [role](glossary.md#role), called a [tension](glossary.md#tension), carries your tasks, issues, questions and announcements, and the [mandates](glossary.md#mandate) of circles and roles too.

--8<-- "tension-life.html"
“Something is blocking me, so I open a tension and send it to the circle in charge. Two colleagues reply, we agree on a fix, and the tension is closed.”
{ .f6a-story }

!!! tip "The word “tension”"
    A tension is the gap between where you are and where you want to be: something to improve. If the word does not suit your team, an [Owner](circle.md#owner) can rename it across the organisation (*Ticket*, *Topic*, *Proposal*…): see [Terminology](settings.md#terminology).

    The word comes from [Holacracy](glossary.md#holacracy), whose [constitution](https://www.holacracy.org/constitution/5-0/){:target="_blank"} calls each gap between a role's current reality and its potential a “Tension”. Fractale took up the word for its physical meaning: a force between two points that sets things in motion. The image fits a task as well as a question or an announcement, so Fractale uses it for all its discussion threads, with no other affiliation to Holacracy.

To open a tension, click the **+** button on the **Overview** map, click **+ Tension** in the **Tensions** tab, or open any circle or role and send it a tension. You can also open a tension by sending an email to a circle or role – see [Open a tension by email](notifications.md#email-to-circle). To save time on recurring topics, [Coordinators](circle.md#coordinator) can pre-fill the form with reusable **Tension templates** in **Settings** → **Tension templates** (and [share them with sub-circles](settings.md#templates)).

## The five types { #types }

Every tension has one of five types, which sets who can send it and who is notified when it opens:

| Type | Use it for | Who can send it | Who it notifies on creation |
|---|---|---|---|
| **<g>Operational</g>** | Everyday tasks, issues, ideas and updates | Anyone who can create tensions in the circle | Lead link (if sent to a role), assignees, subscribers, Coordinators and Peers of the receiving circle |
| **<b>Governance</b>** | Organisational structure, circles, roles and mandates | Anyone who can create tensions in the circle | Same as Operational |
| **<o>Question & help</o>** | Questions, help requests and clarifications | Anyone who can create tensions in the circle | Same as Operational |
| **<r>Alert</r>** | Urgent internal messages for a whole [branch](glossary.md#branch) | [Coordinators](circle.md#coordinator) of the receiving circle (and Owners) | Every member with a role in the receiving circle and its sub-circles (Guests included if sent to the root circle) |
| **<pr>Announcement</pr>** | Organisation-wide or public news | Coordinators of the root circle (and Owners) | Everyone watching the organisation |

The author, assignees or [Coordinators](circle.md#coordinator) can change a tension's type later by clicking its type badge. See [Notifications and email](notifications.md) for the full notification rules.

## Writing and formatting { #writing }

Tension descriptions and comments support Markdown. Switch between the **Write** and **Preview** tabs as you compose, or use the formatting toolbar for headings, bold, italic, strikethrough, quotes, links, lists, checklists, **Collapsible section**, user mentions, tension references and Markdown help.

- **Checklists**: write `- [ ]` and `- [x]` items; the author can tick or untick boxes while reading, without opening the editor.
- **Files and images**: click **Attach** to upload files, or paste an image straight into the editor.

Shortcuts open inline pickers and turn references into clickable links:

| Type | What it does |
|---|---|
| `@username` | Opens a member picker, links to their profile and notifies them |
| `0x...` | Opens a tension picker (search by title or ID) and turns a tension ID (e.g. `0x1a2b`) into a clickable link |
| `:word` | Opens an emoji picker |
| `https://...` | Turns URLs into clickable links (external links open in a new tab) |

In comments, you can react with emojis or open the **...** menu to **Copy text**, **Copy link**, **Edit** or **Delete** a comment (**Ctrl**+double-click your own comment to edit it in place). You can also reply by email from any notification – see [Notifications and email](notifications.md).

### Link attributes and HTML tags { #formatting-extras }

You can attach attributes to a Markdown link by adding braces right after it: `[label](url){target="_blank" title="..."}`. Supported attributes are `target`, `title` and `class`. External links open in a new tab by default, so you need `target="_blank"` for internal links only.

You can also use these HTML tags: `<details>` and `<summary>` (collapsible sections), `<u>` (underline), `<span>`, `<div>`, `<a href="...">` and `<i class="...">`. For example:

```markdown
<details>
<summary>More details</summary>

Hidden notes stay folded until someone clicks the summary.
</details>
```

## Organising a tension { #organising }

### Labels { #labels }

Labels are coloured tags used to categorise and filter tensions. Apply or remove them in the **Labels** box on the right (or when creating a tension); the author, assignees and Coordinators can edit a tension's labels.

Coordinators and [Owners](circle.md#owner) create, edit and delete labels in **Settings** → **Labels**, setting a name, optional description and colour. Labels defined on a circle are available in that circle and all of its sub-circles, with the receiving circle's own labels listed first.

### Assignees { #assignees }

Assignees are the people in charge of following up on a tension. Set them in the **Assignees** box on the right (or at creation). Assigning requires Coordinator rights on the receiving circle (or Owner), and any member of the organisation can be assigned.

Being assigned to a tension:

- Gives you rights to edit its title, type and labels, and to close or reopen it.
- Notifies you of comments and changes (see [Notifications and email](notifications.md)).
- Lists the tension under the bell icon → **Assigned**.

### Subscriptions { #subscriptions }

Fractale subscribes you to a tension when you create, comment on, close or reopen it. Click **Subscribe** or **Unsubscribe** at any time in the **Notifications** box on the right, or click **unsubscribe** at the bottom of a notification email.

Notifications tied to a role – as lead link, assignee or Coordinator – follow that role rather than your subscription. See [Notifications and email](notifications.md) for how to tune them.

### Status, pinning, moving and projects { #lifecycle }

- **Close / Reopen**: the author, assignees and Coordinators can **Close** a tension once resolved and **Reopen** it later. Closed tensions are hidden by default, but remain searchable and visible with the **Status** filter.
- **Pin / Unpin**: Coordinators can **Pin** key tensions to keep them at the top of the circle's list, and **Unpin** them later.
- **Move**: open **Move** in the right-hand pane to transfer a tension to another circle or role.
- **Projects**: use the **Projects** box in the right-hand pane to add the tension as a card on one or more kanban boards. See [Projects and kanban boards](projects.md).

## Searching, filtering and exporting { #search-and-export }

In the **Tensions** tab, switch between **List**, **By circles**, **By labels** and **By assignees**, change the order with **Sort by** (**Newest**, **Oldest**, **Activity**), and narrow down the list with filters:

- **Type** – includes **More filters** for **Open roles**, **Roles**, **Circles**, **Archived roles** and **Archived circles**
- **Status** – open, closed or all
- **Label**, **Author** and **Depth** (current circle and direct children, or all sub-circles)

### Search and exact quotes { #search }

The search bar looks through tension titles, opening messages and labels.

- **Unquoted words** match tensions containing *any* of the words you typed.
- **Quoted text** (`"..."` or `'...'`) requires *all* of the words inside the quotes to appear in the same tension.

Use quotes for email addresses or multi-word phrases: searching `"name@example.com"` only returns tensions that contain that full address, whereas unquoted `name@example.com` also matches tensions mentioning `name` or `example.com` on their own. You can combine both in one query, such as `"name@example.com" invoice`.

### Exporting tensions { #export }

On desktop, click the export icon next to **+ Tension** in the **Tensions** tab to download the filtered tensions as an Excel spreadsheet (`.xlsx`).

The file includes all matching tensions across every page (up to 10,000 rows), with ID, title, receiver, status, type, creation date, author, labels, assignees, projects, comment count and opening message – plus published mandate columns whenever governance tensions are included.

## Governance tensions and contracts { #governance-tensions }

--8<-- "governance.html"
“I edit a role's mandate in its governance tension to propose a change. We check the diff together, a coordinator clicks Publish, and the role updates on the map.”
{ .f6a-story }

Each circle and each role in Fractale has its own **Governance** tension: one thread holds its mandate, revisions, discussions and history.

Open one from the **Overview** map (circle or role menu **...** → **Edit** or **Revisions**), or from the **Tensions** tab (**Type** → **Governance**, or **More filters** → **Roles** / **Circles**).

Alongside **Conversation**, a governance tension carries extra tabs:

- **Document**: the circle or role's name, description and mandate.
- **Revisions**: the history of every edit, with side-by-side diffs.
- **Contracts**: shown when a change needs agreement from two sides (see below).

When a Coordinator creates a circle or a role, Fractale publishes it right away and closes its governance tension; you can reopen or revise it at any time.

- **Propose a change**: any member can edit **Document** to save an unpublished revision, discuss it in **Conversation** and compare diffs in **Revisions**.
- **Publish it**: a Coordinator (or an assignee or Owner) clicks **Publish** to apply the revision live.

### Contracts: when two sides must agree { #contracts }

When an action requires consent from two sides, Fractale opens a **[contract](glossary.md#contract)** on the tension and applies the change once both agree:

- Inviting someone to the organisation or to a role (Coordinator and invitee – see [Invitations and membership](invitations.md)).
- Requesting to join an organisation (applicant and Coordinator).
- Moving a circle or role to another circle when you do not hold Coordinator rights on both sides (source Coordinator and destination Coordinator).

Pending contracts appear under the bell icon (**You have pending contracts**) and in the tension's **Contracts** tab, where both sides can discuss in the thread and click **Accept** or **Decline**.
