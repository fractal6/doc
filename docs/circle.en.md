---
title: Circles, roles and permissions
description: "Circles, roles and permissions in Fractale set who sees what and who changes what: visibility, mandates, Peers, Coordinators, governance modes."
---

# Circles, roles and permissions

Circles, roles and permissions decide who sees what and who can change what: a [circle](glossary.md#circle) groups roles around a purpose, and each [role](glossary.md#role) has an authority, Peer or Coordinator.

--8<-- "org-tree.html"
“We start with one circle for the whole organisation. We add a circle for each team, then the roles inside, and each of us takes a role.”
{ .f6a-story }

## Circles { #circles }

A circle is a space that organises roles, policies and sub-circles around a common purpose.

A circle and all its sub-circles form a [branch](glossary.md#branch). Some things apply to a whole branch: an [**Alert**](tension.md#types), [archiving](#archiving), and the [labels and templates](settings.md#templates) shared with sub-circles.

Its visibility sets who can access its content:

* **Public**: anyone.
* **Private**: members of the organisation only, [Guests](#guest) included.
* **Secret**: only the people who hold a role in that circle.

The visibility of a circle also applies to the roles directly inside it, but not to its sub-circles: each circle has its own visibility.

## Roles { #roles }

A ***role*** is a responsibility a person holds on behalf of the organisation, as defined by [Holacracy](https://github.com/holacracyone){:target="_blank"}. Whoever holds a role is its [lead link](glossary.md#lead-link).

A role is described by its [mandate](glossary.md#mandate): a name and up to five sections (a circle uses the same sections):

1. **Purpose**: what the role is for.
2. **Domains**: things the role alone controls, such as assets, resources or processes.
3. **Accountabilities**: ongoing activities the role takes care of, for other roles or for its purpose.
4. **Policies**: principles and guidelines that govern the role, including grants and limits of authority on its domains.
5. **Rules**: concrete conditions that translate policies into what is allowed, forbidden or required, adjustable without changing the policy itself.

### Open roles { #open-roles }

A role with no [lead link](glossary.md#lead-link) is an **Open role**. Find open roles in the **Tensions** tab via **Type** → **More filters** → **Open roles**, or on the **Overview** map.

To fill an open role, a [Coordinator](#coordinator) (or [Owner](#owner)) opens its **...** menu and clicks **Lead link** to invite someone or link themselves directly.

### Role templates { #role-templates }

[Coordinators](#coordinator) and [Owners](#owner) can define reusable roles in **Settings** → **Role templates** (name, colour, short description, authority and mandate).

Templates defined in a circle are available in that circle and all of its sub-circles when you create a role. See [Organisation settings](settings.md#templates).

## Membership

Your membership sets what you can access in an organisation. It is one of the following.

#### Guest { #guest }

A person who joined the organisation but holds no role. A Guest can read the public and private circles, comment on tensions and, if the organisation allows it, create tensions. See [Invitations and membership](invitations.md).

#### Member { #member }

A person who holds at least one role. Their rights come from the [authority](#authority) of the roles they hold. Leaving the last role turns a Member back into a Guest.

#### Owner { #owner }

The person who created the organisation is its Owner. An Owner has Coordinator rights in every circle, whatever the roles they hold, but is [notified](notifications.md) like a Coordinator of the root circle only. An organisation can have several Owners, and it always keeps at least one.

## Authority { #authority }

Each role has an authority, Peer or Coordinator, that sets what its lead link can do in the role's circle.

#### Peer { #peer }

A Peer role can create tensions and comments, edit, close and reopen its own or assigned tensions, and [propose changes to mandates](tension.md#governance-tensions).

#### Coordinator { #coordinator }

A Coordinator role has the rights of a Peer and manages its circle:

* any tension sent to the circle: edit, label, assign, move, close and reopen it.
* roles and sub-circles: create them, edit their mandate, authority, visibility and governance mode, and publish mandate changes.
* invitations to the roles of the circle.
* projects, labels and templates.

Inviting someone into the organisation itself needs Coordinator rights on the root circle, or to be an Owner. See [Invitations and membership](invitations.md).

### Rights matrix { #rights-matrix }

What each person can do, in the default **Coordinated** mode. A Visitor is not part of the organisation, and the Peer column is a [Member](#member) who holds Peer roles only.

| Action | Visitor | Guest | Peer | Coordinator | Owner |
|---|---|---|---|---|---|
| See public circles and their tensions | Yes | Yes | Yes | Yes | Yes |
| See private circles | No | Yes | Yes | Yes | Yes |
| Create a tension | No | If allowed[^guest] | Yes | Yes | Yes |
| Comment on a tension | No | Yes | Yes | Yes | Yes |
| Edit, label, close or reopen a tension | No | Own or assigned | Own or assigned | In their circle | Yes |
| Assign people to a tension | No | No | No | In their circle | Yes |
| Send an **Alert** | No | No | No | In their circle | Yes |
| Send an **Announcement** | No | No | No | Of the root circle | Yes |
| Create and edit roles and sub-circles | No | No | No | In their circle | Yes |
| Publish mandate changes | No | No | No | In their circle | Yes |
| Invite someone to a role | No | No | No | In their circle | Yes |
| Invite someone to the organisation | No | No | No | Of the root circle | Yes |
| Create projects, labels and templates | No | No | No | In their circle | Yes |
| Edit a project board | No | If allowed[^project] | If allowed[^project] | In linked circles[^linked] | Yes |
| Ask to join | If allowed[^join] | - | - | - | - |

[^guest]: When the organisation setting **Guests can create tensions** is on, which is the default.
[^project]: Project collaborators always can; otherwise the project settings decide. See [Projects and boards](projects.md).
[^linked]: The circles the project is linked to: a project can be shared between several circles.
[^join]: In public organisations with **Users can join this organisation** on; a Coordinator approves the request. See [Invitations and membership](invitations.md).

///Footnotes Go Here///

"In their circle" reaches as far as the [scope of authority](#scope) below, and the [Agile](#governance) mode widens it. For a summary by status, see [Who can do what](start/what-can-i-do.md).

## Scope of authority { #scope }

- If a circle has Coordinator roles, only their lead links and the Owners have Coordinator rights on it.
- If it has none, the Coordinators of the closest parent circle that has one do.

## Governance { #governance }

Each circle has a governance mode, set at creation and changeable later:

- **Coordinated**, the default: Peer and Coordinator roles have the rights described above.
- **Agile**: every role of the circle has Coordinator rights in that circle, except creating projects, labels and templates. Use it to give a team more rights without making its members Coordinators.

## Archiving { #archiving }

You archive circles, roles and organisations instead of deleting them; Fractale records each lifecycle change on the circle or role's [governance tension](tension.md#governance-tensions).

- **Roles and circles**: open the **...** menu on the **Overview** map (or click **Document** on the governance tension) and choose **Archive** or **Unarchive**. Archiving a circle also archives its sub-circles and roles (and unlinks their lead links), which requires Coordinator rights on the circle and every active sub-circle inside it, or to be an Owner. By default, a checkbox lets you also close all open tensions attached to the archived circle or role (and its sub-circles). Archived items remain accessible via **Tensions** → **Type** → **More filters** (**Archived roles** / **Archived circles**) and can be unarchived later, as long as their parent circle is active.
- **Organisations**: archiving the root organisation hides it from active listings and **Explore** without deleting or archiving its inner circles, roles, lead links or tensions. It appears under the **Archived** tab of your profile and can be unarchived at any time.
