---
title: Holacracy, sociocracy, cooperative and non-profit structures
description: Layouts and settings for holacracy, sociocracy, cooperative and non-profit structures in Fractale, plus companies, startups and open-source projects.
---

# Holacracy, sociocracy, cooperative and non-profit structures

This page gives a ready-made layout for holacracy, sociocracy, cooperative and non-profit structures, as well as classic companies, flat startups and open-source communities.

Each section has a tree of [circles](../glossary.md#circle) and [roles](../glossary.md#role) and a recipe: the governance mode, the visibility, who coordinates and which tension types to use. The settings themselves are explained in [Design your organisation layout](organisation-layout.md).

!!! note "Tension types used below"
    **Operational** for everyday work, **Help** for questions, **Governance** for structure and [mandates](../glossary.md#mandate). **Alert** notifies every member under the target circle and needs Coordinator rights on it. **Announcement** is sent from the root circle only, by a Coordinator, to everyone watching the organisation. See [Tensions](../tension.md).

## Classic hierarchical company

Northwind Logistics has a management team and departments, each with a head.

```mermaid
graph TD
  root(("Northwind")) --> mgmt(("Management"))
  root --> sales(("Sales"))
  root --> ops(("Operations"))
  root --> hr(("HR, Secret"))
  mgmt --> ceo["CEO (Coordinator)"]
  sales --> shead["Head of sales (Coordinator)"]
  sales --> rep["Sales rep (Peer)"]
  ops --> ohead["Head of operations (Coordinator)"]
  ops --> planner["Planner (Peer)"]
  hr --> hrm["HR manager (Coordinator)"]
```

| Setting | Value |
|---|---|
| Governance | **Coordinated** in every circle |
| Visibility | Organisation **Private**; **HR** **Secret** |
| Who coordinates | One head per department; the CEO in the root circle, who also handles invitations |
| Tension types | **Operational** for work, **Help** for questions to other departments, **Alert** for incidents |

## Flat startup

Pixel Forge is eight people who all build the product. The founders keep the root circle; the work circles are open to everyone in them.

```mermaid
graph TD
  root(("Pixel Forge")) --> founders["Founder (Coordinator)"]
  root --> build(("Build"))
  root --> grow(("Grow"))
  build --> dev["Developer (Peer)"]
  build --> designer["Designer (Peer)"]
  grow --> marketing["Marketing (Peer)"]
  grow --> sales["Sales (Peer)"]
```

| Setting | Value |
|---|---|
| Governance | **Agile** in **Build** and **Grow**, so every role holder can edit them |
| Visibility | Organisation **Private**; every circle **Private** |
| Who coordinates | The founders, in the root circle; they cover the sub-circles, which have no Coordinator role |
| Tension types | **Operational** for most things, **Governance** to reshape circles and roles |

!!! tip
    In an **Agile** circle, creating projects, labels and templates still needs a Coordinator role. See [What can I do?](../start/what-can-i-do.md)

## Association or non-profit

The Riverside Food Bank has a board of volunteers and teams around each activity.

```mermaid
graph TD
  root(("Riverside Food Bank")) --> board(("Board"))
  root --> collect(("Collection"))
  root --> dist(("Distribution"))
  root --> comms(("Communication"))
  board --> chair["Chair (Coordinator)"]
  board --> treasurer["Treasurer (Peer)"]
  board --> secretary["Secretary (Peer)"]
  collect --> ccoord["Team lead (Coordinator)"]
  collect --> volunteer["Volunteer (Peer)"]
  dist --> dcoord["Team lead (Coordinator)"]
  comms --> editor["Newsletter editor (Peer)"]
```

| Setting | Value |
|---|---|
| Governance | **Coordinated** for **Board**; **Agile** for the activity circles |
| Visibility | Organisation **Public**; **Board** **Private** |
| Who coordinates | The chair in the root circle; one team lead per activity |
| Tension types | **Announcement** for news to supporters who watch the organisation, **Alert** for urgent calls to volunteers, **Help** for questions |
| Organisation settings | **Users can join this organisation** on, so new volunteers can ask to join; **Guests can create tensions** on |

## Cooperative, sociocracy and holacracy { #cooperative-sociocracy-and-holacracy }

Les Communs is a worker cooperative run in nested circles: each circle decides on its own area, and a link role carries topics between a circle and its parent.

```mermaid
graph TD
  root(("Les Communs")) --> general(("General circle"))
  general --> facilitator["Facilitator (Coordinator)"]
  general --> prod(("Production"))
  general --> fin(("Finance"))
  general --> members(("Members"))
  prod --> plink["Lead link (Coordinator)"]
  prod --> rep["Rep link (Peer)"]
  prod --> worker["Worker (Peer)"]
  fin --> flink["Lead link (Coordinator)"]
  fin --> accountant["Accountant (Peer)"]
  members --> mlink["Lead link (Coordinator)"]
  members --> onboarding["Onboarding (Peer)"]
```

| Setting | Value |
|---|---|
| Governance | [Holacracy](../glossary.md#holacracy)-style: **Coordinated**, the lead link is the Coordinator. [Sociocracy](../glossary.md#sociocracy)-style: **Agile**, all roles of a circle have equal authority |
| Visibility | Organisation **Private**, or **Public** for a cooperative that publishes its structure |
| Who coordinates | One lead link per circle; the facilitator in the general circle |
| Tension types | **Governance** for roles and mandates, **Operational** for work, **Help** across circles |
| Roles | Rep links and facilitators as **Role templates**, reused in every circle |

!!! tip "Link roles"
    One person can hold roles in several circles. For a sociocratic double link, the same person holds a role in a circle and another in its parent circle.

## Open-source community

The Lumen project is an open-source library with maintainers and contributors.

```mermaid
graph TD
  root(("Lumen")) --> core(("Core"))
  root --> docs(("Docs"))
  root --> community(("Community"))
  root --> security(("Security, Secret"))
  root --> lead["Project lead (Coordinator)"]
  core --> maintainer["Maintainer (Coordinator)"]
  core --> reviewer["Reviewer (Peer)"]
  docs --> writer["Doc writer (Peer)"]
  community --> moderator["Moderator (Coordinator)"]
  security --> responder["Security responder (Coordinator)"]
```

| Setting | Value |
|---|---|
| Governance | **Coordinated** for **Core** and **Security**; **Agile** for **Docs** and **Community** |
| Visibility | Organisation **Public**; **Security** **Secret** for vulnerability reports |
| Who coordinates | The project lead in the root circle; maintainers in **Core** |
| Tension types | **Operational** for bugs and features, **Help** for user questions, **Announcement** for releases |
| Organisation settings | **Users can join this organisation** and **Guests can create tensions** on |
| Templates | **Tension templates** for bug reports and feature requests; **Only allow template-based tensions** if you want every report to follow them |

## First week, whatever the type

1. Day 1: pick the closest layout above and create the root and its first circles. See the [Quick start](../start/quickstart.md).
2. Day 2: set the governance mode and visibility of each circle.
3. Day 3: create the Coordinator roles, then invite their holders. See [Invitations and membership](../invitations.md).
4. Day 4: set the organisation settings and the labels.
5. Day 5: open the first tensions and let the structure evolve.

[Create your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
