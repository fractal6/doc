---
title: Org chart with circles and roles
description: Build a living org chart with circles and roles in Fractale. When to make a circle, a role or a project, who sees what, and mistakes to avoid.
---

# Org chart with circles and roles

<div class="f6n-hero f6n-violet">
--8<-- "g-layout.html"
</div>

A Fractale organisation is a living org chart with circles and roles: teams are [circles](../glossary.md#circle), responsibilities are [roles](../glossary.md#role), and you change both as the organisation learns.

--8<-- "org-tree.html"
“We start with one circle for the whole organisation. We add a circle for each team, then the roles inside, and each of us takes a role.”
{ .f6a-story }

## Do you need circles yet? { #when-to-add-circles }

An organisation works from the start with a single circle, the root: it already has tensions, boards, labels and members. Circles add hierarchy, and hierarchy adds complexity: you send each tension to the right circle, you give rights circle by circle, and people have to find their way on the map. This holds for a team as much as for someone working alone.

Add a circle when one of these signs shows up:

| Sign | What to do |
|---|---|
| The tension list mixes unrelated subjects | Labels and the **By labels** view first; a circle if that is not enough |
| An area of work has its own people in charge | A circle with its own [Coordinator](../glossary.md#coordinator) |
| Some discussions are not for everyone | A **Private** or **Secret** circle; see [Who sees what](#who-sees-what) |
| A piece of work has an end | A board, not a circle; see [Run a project with a board](project-board.md) |

Nothing is locked in: a tension, a project, a role or a circle can go to another circle later with **Move**.

Need examples? [Compare organisation models and their starter kits](organisation-types.md#eight-shapes).

## The scenario

Take a 30-person organisation that builds a mobile app. It maps itself with three circles under the root: **Product**, **Community** and **Operations**, plus a secret **HR** circle inside **Operations**.

--8<-- "s-layout.html"

Gold dots are Coordinator roles, white dots are Peer roles, and dashed borders mark Secret circles.

## Rules of thumb

- **A circle is a lasting purpose.** Make one for an area of work that will still exist next year: Product, Sales, Finance.
- **A role is a responsibility one person holds.** It answers "who does what". One person can hold several roles, in several circles.
- **A mandate is the team handbook entry.** Each circle and role has a [mandate](../glossary.md#mandate) with a **Purpose**, **Accountabilities**, **Domains** and **Policies**. Write what someone new needs to know.
- **A time-boxed project is a board, not a circle.** A launch or a redesign goes on a project board inside the circle that owns it. See [Run a project with a board](project-board.md).
- **Start small.** A small team can begin with the root alone; a larger one with two to four circles. Add sub-circles when a circle gets too busy.

## Who sees what { #who-sees-what }

Each circle has a visibility:

| Visibility | Who can see it |
|---|---|
| **Public** | The entire world. |
| **Private** | Only members of the organisation. |
| **Secret** | Only roles inside this circle. |

You choose it when you create a circle. To change it later, right-click the circle on the map and choose **Visibility**; its sub-circles keep their own.

One organisation setting changes it for you: turning **Users can join this organisation** on makes the root circle **Public**. See [Invitations and membership](../invitations.md).

In the scenario, the organisation stays **Private** and **HR** is **Secret**, so salary discussions stay with the people who hold a role in it.

## Who can change what

Each circle has a [governance](../glossary.md#governance) mode. You set it in the circle form and change it later with **Governance** in the same menu:

- **Coordinated**, the default: only Coordinator roles can edit the circle.
- **Agile**: every role in the circle can edit it.

A circle with no Coordinator role is handled by the Coordinators of its parent circles. See [Circles, roles and permissions](../circle.md#authority) for the full rules.

!!! tip "Repeated roles"
    If several circles need the same role, such as a facilitator, define it once in **Settings**, **Role templates**; sub-circles can use it too. See [Create and edit template roles](../_shorts/help.md#create-and-edit-template-roles).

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

- **One circle per person.** A circle is a team area; give people roles, not a circle.
- **Deep nesting.** Past three levels, people get lost on the map. Prefer more circles side by side.
- **Circles for projects.** A project that ends leaves an empty circle behind. Use a board.
- **Empty mandates.** A role with no purpose tells nobody what to expect. One sentence is enough.

## First steps

- **Step 1**: create the organisation and write its **Purpose**. See [Create organisation](../_shorts/help.md#create-organisation).
- **Step 2**: add the first two to four circles. See [Create circle](../_shorts/help.md#create-circle).
- **Step 3**: add one Coordinator role per circle, then the Peer roles. See [Create role](../_shorts/help.md#create-role).
- **Step 4**: invite people to their roles. See [Invitations and membership](../invitations.md).
- **Step 5**: set the visibility of sensitive circles, such as **Secret** for HR.
- **Step 6**: ask each role holder to write the **Purpose** and **Accountabilities** of their role.

You keep changing the layout through tensions of type **Governance**; see [governance tensions](../tension.md#governance-tensions).

[Map your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
