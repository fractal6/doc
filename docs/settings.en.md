---
title: Organisation settings and customisation
description: "Configure your Fractale organisation: avatar, access and tension switches, custom terminology, labels, and role, tension and project templates."
---

# Organisation settings and customisation

In the **Settings** tab of a [circle](glossary.md#circle), you set the organisation-wide options and custom vocabulary, and manage the labels and templates available in that circle.

Anyone signed in can open **Settings** on a circle to view its configuration; changing settings requires the following rights:

| Section | Who can change it | Scope |
|---|---|---|
| **Organisation** – avatar and switches | [Coordinators](circle.md#coordinator) of the root circle, and [Owners](circle.md#owner) | Whole organisation |
| **Organisation** – **Terminology** | Owners | Whole organisation |
| **Labels**, **Role templates**, **Tension templates**, **Project templates** | Coordinators of the circle, and Owners | Current circle (and sub-circles where inherited) |

## Organisation { #organisation }

The **Organisation** section (**Organisation settings**) holds the settings that apply to the whole organisation.

- **Edit the organisation / current circle**: the info box at the top links to **Edit the organisation (root circle)** – and **Edit the current circle** when you are on a sub-circle. Each link opens the [governance tension](tension.md#governance-tensions) where you edit the circle's name, description, [mandate](glossary.md#mandate), visibility and governance mode.
- **Avatar**: click **Change the avatar** to upload an image for the organisation, or **Remove** to go back to its initials.

Four switches control membership, [tensions](glossary.md#tension) and pinning across the organisation:

| Switch | Default | What it does |
|---|---|---|
| **Users can join this organisation** | Off (on if created public) | Adds a **Join this organisation** button so signed-in visitors can request to join as a [Guest](glossary.md#guest) in public organisations. See [Invitations and membership](invitations.md). |
| **Guests can create tensions** | On | Lets Guests open new tensions. When turned off, Guests can still read and comment. See [Invitations and membership](invitations.md). |
| **Only allow template-based tensions** | Off | Hides the **Blank tension** option whenever at least one template is available in the circle, so members pick a **Tension template** when opening a tension. |
| **Show pinned tensions from sub-circles** | Off | Displays tensions pinned in sub-circles inside the pinned tensions panel of parent circles too. |

## Terminology { #terminology }

In the **Terminology** block at the bottom of **Organisation settings**, an [Owner](circle.md#owner) can rename two core words across the organisation's interface:

- **Tension** – for example *Ticket*, *Issue*, *Task*, *Proposal* or *Topic*.
- **Mandate** – for example *Charter*, *Readme*, *Constitution* or *Guidelines*.

With custom terminology, a team that does not use [Holacracy](glossary.md#holacracy) vocabulary works in Fractale with the words it already knows; the features work the same. Tension spreadsheet exports use the renamed **Tension** word too.

Type a replacement word and click **Save**, then reload the page to apply it everywhere. To restore the default word, clear the field and click **Save**.

## Labels and templates { #templates }

In the other four tabs of **Settings**, you manage the labels and templates defined on the current circle. Each tab also lists items inherited from parent circles and items defined in sub-circles so Coordinators can see where they live.

| Tab | What it defines | Sub-circle inheritance | Reference |
|---|---|---|---|
| **Labels** | Coloured tags (name, colour, optional description) to categorise and filter tensions | Always inherited by sub-circles | [Tensions – Labels](tension.md#labels) |
| **Role templates** | Reusable [role](glossary.md#role) definitions (name, colour, description, authority and mandate) | Always inherited by sub-circles | [Circles, roles and permissions](circle.md) |
| **Tension templates** | Pre-filled tension forms (name, description, title, message, type, labels and assignees) | Shared with sub-circles when **Recursive** is checked | [Tensions](tension.md) |
| **Project templates** | Reusable kanban board column layouts (name, description and columns) | Shared with sub-circles when **Recursive** is checked | [Projects and kanban boards](projects.md) |
