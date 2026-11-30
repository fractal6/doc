---
title: Circles, roles and permissions
description: Circles, roles and permissions in Fractale. Who sees a circle, what Peers, Coordinators, Guests, Members and Owners can do, and how governance modes work.
---

# Circles, roles and permissions

Circles, roles and permissions decide who sees what and who can change what: a [circle](glossary.md#circle) groups roles around a purpose, and each [role](glossary.md#role) has an authority, Peer or Coordinator.

```mermaid
graph TD
  root(("Organisation (root circle)")) --> ops(("Operations circle"))
  root --> owner["Owner"]
  ops --> coordo["Coordinator role"]
  ops --> peer1["Peer role"]
  ops --> peer2["Peer role"]
  root --> guest["Guest, no role"]
```

## Circles { #circles }

A circle is a space that organises roles, policies and sub-circles around a common purpose.

Its visibility sets who can access its content:

* **Public**: anyone.
* **Private**: members of the organisation only, [Guests](#guest) included.
* **Secret**: only the people who hold a role in that circle.

The visibility of a circle also applies to the roles directly inside it.

## Roles { #roles }

A ***role*** is a responsibility a person holds on behalf of the organisation, as defined by [Holacracy](https://github.com/holacracyone){:target="_blank"}. Whoever holds a role is its ***lead link***.

A role is described by its [mandate](glossary.md#mandate): a name and one or more of the following:

1. a ***purpose***: what the role is for.
2. ***domains***: things the role alone controls, such as assets or processes.
3. ***accountabilities***: ongoing activities the role takes care of, for other roles or for its purpose.

A role may also hold ***policies***: rules, or grants and limits of authority, that apply within that role.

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

A Peer role can create tensions and comments, edit, close and reopen its own or assigned tensions, and propose changes to mandates.

#### Coordinator { #coordinator }

A Coordinator role has the rights of a Peer and manages its circle:

* any tension sent to the circle: edit, label, assign, move, close and reopen it.
* roles and sub-circles: create them, edit their mandate, authority, visibility and governance mode, and publish mandate changes.
* invitations to the roles of the circle.
* projects, labels and templates.

Inviting someone into the organisation itself needs Coordinator rights on the root circle, or to be an Owner. See [Invitations and membership](invitations.md).

### Rights matrix

What each person can do in one circle, in the default **Coordinated** mode:

| Action | Guest | Peer | Coordinator | Owner |
|---|---|---|---|---|
| Create a tension | If allowed[^guest] | Yes | Yes | Yes |
| Comment on a tension | Yes | Yes | Yes | Yes |
| Edit, close or reopen own or assigned tensions | Yes | Yes | Yes | Yes |
| Edit, label, close or reopen any tension of the circle | No | No | Yes | Yes |
| Assign people to a tension | No | No | Yes | Yes |
| Send an **Alert** to the circle | No | No | Yes | Yes |
| Create and edit roles and sub-circles | No | No | Yes | Yes |
| Publish mandate changes | No | No | Yes | Yes |
| Invite someone to a role | No | No | Yes | Yes |
| Create projects, labels and templates | No | No | Yes | Yes |

[^guest]: When the organisation setting **Guests can create tensions** is on, which is the default.

See [What can I do?](start/what-can-i-do.md) for the same rights across the whole organisation.

## Scope of authority

- If a circle has Coordinator roles, only their lead links and the Owners have Coordinator rights on it.
- If it has none, the Coordinators of the closest parent circle that has one do.

## Governance { #governance }

Each circle has a governance mode, set at creation and changeable later:

- **Coordinated**, the default: Peer and Coordinator roles have the rights described above.
- **Agile**: every role of the circle has Coordinator rights in that circle, except creating projects, labels and templates. Use it to give a team more rights without making its members Coordinators.
