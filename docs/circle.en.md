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

Changing the visibility of a circle also changes it for the roles directly inside it.

## Roles { #roles }

Following the [Holacracy](https://github.com/holacracyone){:target="_blank"} definition, a ***role*** is an organisational construct that a person can fill and then energise on behalf of the organisation. Whoever fills a role is its ***lead link***.

A role definition, its [mandate](glossary.md#mandate), has a descriptive name and one or more of the following:

1. a ***purpose***: a capacity, potential or goal that the role pursues or expresses.
2. one or more ***domains***: assets, processes or other things the role may exclusively control and regulate as its property, for its purpose.
3. one or more ***accountabilities***: ongoing activities the role manages and enacts in service of other roles or to support its purpose.

A role may also hold ***policies***: grants or constraints of authority, or special rules that apply within that role.

## Membership

Your membership in an organisation sets your access rights and the resources you can reach. It is one of the following.

#### Guest { #guest }

A person who joined the organisation, through an invitation or a join request, but holds no role. A Guest can read the public and private circles, comment on tensions and, if the organisation allows it, create tensions. See [Invitations and membership](invitations.md).

#### Member { #member }

A person who holds at least one role. Their rights come from the [authority](#authority) of the roles they hold. Leaving the last role turns a Member back into a Guest.

#### Owner { #owner }

The person who created the organisation is its Owner. An Owner has Coordinator rights in every circle, whatever the roles they hold. An organisation can have several Owners, and it always keeps at least one.

## Authority { #authority }

Besides membership, a person can hold one or several roles. Each role has an authority level that sets what its lead link can do in the circle where the role is defined.

#### Peer { #peer }

A Peer role has the following rights in its circle:

* create tensions and comments.
* edit, close and reopen its own tensions, or the ones it is assigned to.
* propose changes to mandates.

#### Coordinator { #coordinator }

A Coordinator role has the rights of a Peer, plus the following rights in its circle:

* invite people to the roles of the circle.
* edit, label, close and reopen any tension sent to the circle.
* assign people to tensions and move tensions.
* create roles and sub-circles.
* edit circle and role properties: mandate, authority, visibility and governance mode.
* publish mandate changes.
* create projects, labels and templates.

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

The authority given by a role applies within the circles, as follows:

- If a circle has one or more Coordinator roles, only their lead links, and the Owners, have Coordinator rights on that circle.
- If a circle has no Coordinator role, the Coordinators of the closest parent circle that has one have authority on it.

## Governance { #governance }

Each circle has a governance mode:

- **Coordinated**: Coordinator roles have the governance authority.
- **Agile**: all roles have equal governance authority.

**Coordinated** is the default when creating a circle; it can be changed at creation or later. It applies the difference between **Peer** and **Coordinator** described above.

**Agile** gives every role of the circle the Coordinator rights in that circle. This is useful to give extended rights to the members of a circle without making them Coordinators of the organisation. Creating projects, labels and templates still needs a Coordinator role.
