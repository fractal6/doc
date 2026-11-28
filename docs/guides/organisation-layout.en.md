---
title: Org chart with circles and roles
description: Build a living org chart with circles and roles in Fractale. When to make a circle, a role or a project, who sees what, and mistakes to avoid.
---

# Org chart with circles and roles

A Fractale organisation is an org chart with circles and roles that stays alive: teams are [circles](../glossary.md#circle), responsibilities are [roles](../glossary.md#role), and both change as the organisation learns.

--8<-- "org-tree.html"
An organisation map: the root circle appears, then its sub-circles, then roles, and members land on their roles.

## The scenario

Brightside is a 30-person company that makes a mobile app. It maps itself with three circles under the root: **Product**, **Community** and **Operations**, plus a secret **HR** circle inside **Operations**.

```mermaid
graph TD
  root(("Brightside")) --> product(("Product"))
  root --> community(("Community"))
  root --> ops(("Operations"))
  root --> ceo["CEO (Coordinator)"]
  product --> plead["Product lead (Coordinator)"]
  product --> dev["Developer (Peer)"]
  product --> design["Designer (Peer)"]
  community --> clead["Community lead (Coordinator)"]
  community --> support["Support (Peer)"]
  ops --> finance["Finance (Coordinator)"]
  ops --> hr(("HR, Secret"))
  hr --> people["People partner (Coordinator)"]
```

## Rules of thumb

- **A circle is a lasting purpose.** Make one for an area of work that will still exist next year: Product, Sales, Finance.
- **A role is a responsibility one person holds.** It answers "who does what". One person can hold several roles, in several circles.
- **A mandate is the team handbook entry.** Each circle and role has a [mandate](../glossary.md#mandate) with a **Purpose**, **Accountabilities**, **Domains** and **Policies**. Write what someone new needs to know.
- **A time-boxed project is a board, not a circle.** A launch or a redesign goes on a project board inside the circle that owns it. See [Run a project with a board](project-board.md).
- **Start small.** The root and two to four circles are enough on day one. Add sub-circles when a circle gets too busy.

## Who sees what

Each circle has a visibility:

| Visibility | Who can see it |
|---|---|
| **Public** | The entire world. |
| **Private** | Only members of the organisation. |
| **Secret** | Only roles inside this circle. |

You choose it when you create a circle. To change it later, right-click the circle on the map, or use the menu button of its tooltip, and choose **Visibility**. The change applies to the circle and its roles, not to its sub-circles. The root circle cannot be **Secret**.

Brightside keeps the organisation **Private** and makes **HR** **Secret**, so salary discussions stay with the people who hold a role in it.

## Who can change what

Each circle has a [governance](../glossary.md#governance) mode, chosen in the circle form under **Governance** and changed later with **Governance** in the same menu:

- **Coordinated**, the default: only roles with Coordinator authority have editing rights in their circle.
- **Agile**: all roles in the circle have editing rights, without distinction.

A circle with no Coordinator role is covered by the Coordinators of its parent circles. See [Circles, roles and permissions](../circle.md#authority) for the full rules.

!!! tip "Repeated roles"
    If several circles need the same role, such as a facilitator, define it once in **Settings**, **Role templates**. Sub-circles can use the templates of their parent circles. See [Create and edit template roles](../_shorts/help.md#create-and-edit-template-roles).

## Settings recipe

| Setting | Where | Value |
|---|---|---|
| Organisation visibility | **New Organisation** form | **Private** |
| Circles | **Overview** tab, **+** button, **Circle** tab | Product, Community, Operations; HR inside Operations |
| Governance | Circle form, **Governance** | **Coordinated** everywhere; **Agile** for Community |
| Visibility of HR | Circle form, or **Visibility** in its menu | **Secret** |
| Roles | **Overview** tab, **+** button, **Role** tab | One Coordinator per circle, Peers for the rest |
| Shared roles | **Settings**, **Role templates** | Facilitator |

## Anti-patterns

- **One circle per person.** A circle is a team area. A person is someone holding roles; give them roles, not a circle.
- **Deep nesting.** Past three levels, people get lost on the map. Prefer more circles side by side.
- **Circles for projects.** A project that ends leaves an empty circle behind. Use a board.
- **Empty mandates.** A role with no purpose tells nobody what to expect. One sentence is enough.

## First week

1. Day 1: create the organisation and write its **Purpose**. See [Create organisation](../_shorts/help.md#create-organisation).
2. Day 1: add the first two to four circles. See [Create circle](../_shorts/help.md#create-circle).
3. Day 2: add one Coordinator role per circle, then the Peer roles. See [Create role](../_shorts/help.md#create-role).
4. Day 3: invite people to their roles. See [Invitations and membership](../invitations.md).
5. Day 4: set the visibility of sensitive circles, such as **Secret** for HR.
6. Day 5: ask each role holder to write the **Purpose** and **Accountabilities** of their role.

The structure keeps changing through tensions of type **Governance**; see the [tension types](../tension.md).

[Map your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
