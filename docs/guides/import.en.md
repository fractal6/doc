---
title: Import an organisation from HolaSpirit
description: Import your circles, roles, mandates and policies from a HolaSpirit spreadsheet (.xlsx or .csv) into Fractale, then invite your team.
---

# Import an organisation from HolaSpirit

<div class="f6n-hero f6n-orange">
--8<-- "g-import.html"
</div>

Bring an existing HolaSpirit structure into Fractale in one step by uploading its spreadsheet export: your [circles](../glossary.md#circle), [roles](../glossary.md#role), [mandates](../glossary.md#mandate) and policies are recreated automatically.

## Before you start { #before-you-start }

Export your organisation's governance from HolaSpirit as a spreadsheet. Fractale accepts `.xlsx` and `.csv` files up to **10 MB** and **10,000 rows** per sheet.

| Format | What it carries | Notes |
|---|---|---|
| `.xlsx` (recommended) | `Circles & Roles` and `Policies` sheets in one file | Imports circles, roles, mandates and policies together |
| `.csv` | One sheet, named after the file | Keep the filename `Circles & Roles.csv`; policies are not included in a single CSV |

## Step by step { #step-by-step }

1. Open the menu under your username, top right, and click **New Organisation**.
2. Under **Organisation visibility**, pick **Public** or **Private**. Every imported circle and role receives this visibility.
3. Above the creation form, click **Import an organisation** and choose **Import from HolaSpirit (spreadsheet)**.
4. Fill in the organisation **Name**. **About** is optional: if you fill it in, it replaces the root circle's purpose from the file; leave it blank to keep the exported purpose.
5. Click or drop your `.xlsx` or `.csv` file onto **Click or drop a file here**, then click **Import**.
6. Wait a few seconds while Fractale builds the map. Once done, your new organisation opens in the **Overview** tab, with you as its [Owner](../glossary.md#owner).

## What is imported { #what-is-imported }

| In HolaSpirit | In Fractale |
|---|---|
| Circles and nested sub-circles | Nested circles in **Coordinated** [governance](../glossary.md#governance) mode, with the chosen visibility |
| Roles | Open roles inside their circle |
| Purpose, Domains, Accountabilities, Strategy, Rules | The circle or role mandate (HTML formatting is converted to Markdown; Strategy is appended to Purpose) |
| `Policies` sheet (`.xlsx`) | Policies added to the matching circle or role mandate |
| Lead Link, Coordinator or Facilitator roles | **Coordinator** [authority](../circle.md#coordinator) (when the role name contains *lead*, *leader*, *1er lien*, *premier lien*, *facilitateur* / *facilitatrice*, or is *coordinateur* / *coordinatrice*); all other roles become **Peer** |
| Roles marked `Template = TRUE` or repeated identically across circles | Organisation-level **Role templates**, linked to those roles |

What is **not** imported:

- **Members and role assignments**: only your account is added, as Owner. All imported roles start open so you can invite your team at your own pace.
- **Tensions, meetings and projects**: only the governance structure (circles, roles, mandates and policies) is imported.

## Using another tool { #other-formats }

Moving from another platform or a custom file? Open the **Import an organisation** menu on the creation page and click **I have another format**. This opens a pre-filled request to the Fractale team so we can help you bring your structure over.

## Next steps after import { #next-steps }

1. **Review the map**: browse your circles and mandates in the **Overview** tab and adjust any circle's visibility or governance mode. See [Circles, roles and permissions](../circle.md).
2. **Invite your team**: invite people to the organisation and assign them to their open roles. See [Invitations and membership](../invitations.md).
3. **Adjust vocabulary (optional)**: if your team uses words other than *Tension* or *Mandate*, rename them in **Settings**. See [Terminology](../settings.md#terminology).
