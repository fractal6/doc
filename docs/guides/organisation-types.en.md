---
title: Holacracy, sociocracy, cooperatives and nonprofits
description: "Eight organisation templates for Fractale – from a flat team to holacracy and sociocracy – with starter circles, role, tension and project templates."
---

# Organisation structures in Fractale: holacracy, sociocracy, cooperative, nonprofit

<div class="f6n-hero f6n-green">
--8<-- "g-types.html"
</div>

When you start an organisation in Fractale, you do not need to invent your [circles](../glossary.md#circle), [roles](../glossary.md#role), workflows and boards from scratch. This page proposes a **typology of eight starter organisation templates** – from a flat team to [holacracy](../glossary.md#holacracy), [sociocracy](../glossary.md#sociocracy), a cooperative or an open community. Each template maps a real-world way of organising directly onto Fractale's building blocks: starter circles, settings, [custom terminology](../settings.md#terminology), **Role templates**, **Tension templates**, **Project templates** and **Labels**.

| Template | Governance | Included rituals & boards | Best for |
|---|---|---|---|
| [Flat team](#flat) | One **Coordinated** circle | Project pitches, peer feedback, simple pitch-to-ship board | Small team, studio or early startup |
| [Pyramid](#pyramid) | All circles **Coordinated**, one manager each | Escalation requests, cross-department requests, review workflow | Stable operations with clear managers |
| [Association & cooperative](#assembly-and-board) | **Coordinated** board, **Agile** activity circles | General assembly motions, volunteer calls, event & board kanbans | Nonprofits, clubs, cooperatives |
| [Self-managing teams](#self-managing-teams) | **Agile** teams around a **Coordinated** service centre | Team consent decisions, support requests, team & service-desk boards | Many autonomous local units |
| [Holacracy-style](#holacracy) | Nested **Coordinated** circles with written mandates | Governance proposals, tactical meetings, tactical & governance boards | Teams that put every accountability in writing |
| [Sociocracy-style](#sociocracy) | All **Agile** circles with equal authority | Consent proposals, circle meetings, role selections, consent backlog | Cooperatives, collectives, schools |
| [Squads & chapters](#squads-and-chapters) | **Agile** squads + **Coordinated** craft chapters | Feature stories, blockers, chapter RFCs, sprint & craft boards | Software and product organisations |
| [Open community](#open-community) | **Coordinated** steering circle and topic groups | Bug/RFC templates, lazy consensus votes, triage & roadmap boards | Open projects, volunteer networks |

Pick the simplest template that matches how you already work; you can reshape circles, roles and templates later through [governance tensions](../tension.md#governance-tensions). Seven other structures are summarised in [Other structures](#other-structures).

## How each template is built { #how-to-read }

Each template combines six Fractale building blocks configured in **Settings** (see [Organisation settings](../settings.md#templates)):

1. **Settings & terminology** – access switches (**Users can join this organisation**, **Guests can create tensions**, **Only allow template-based tensions**), and optional custom words for **Tension** and **Mandate**.
2. **Starter circles & roles** – the initial tree of circles (each with its governance mode) and starter roles.
3. **Labels** – coloured tags defined on the root circle and inherited by every sub-circle.
4. **Role templates** – reusable roles (name, [authority](../circle.md#authority) and written [mandate](../glossary.md#mandate)) inherited everywhere.
5. **Tension templates** – pre-filled forms (type, sections, default label, **Recursive** enabled) that turn each method's meetings, votes or requests into structured tensions.
6. **Project templates** – reusable kanban column layouts (**Recursive** enabled) matched to how that type of organisation tracks work.

<div class="f6s-legend" aria-label="Diagram legend">
  <span><i class="f6s-dot f6s-dot-circle"></i> Circle (solid)</span>
  <span><i class="f6s-dot f6s-dot-coord"></i> Coordinator role</span>
  <span><i class="f6s-dot f6s-dot-peer"></i> Peer role</span>
  <span><i class="f6s-line"></i> Circles that work together, both ways</span>
</div>

!!! note "Visibility is a separate choice"
    A template sets how circles decide, not who can see them. Every template works in a public or a private organisation, and any circle can be hidden from the rest for sensitive topics. See [Who sees what](organisation-layout.md#who-sees-what). The **Users can join this organisation** switch applies to public organisations.

!!! note "What Fractale does not automate"
    Fractale keeps governance lightweight: it has no built-in voting tally, election engine, consent timer or dedicated linking/rep role, and each circle has one parent. Templates handle those rituals through **Tension templates** and team conventions, and a Coordinator clicks **Publish** to apply a role or mandate change. In an **Agile** circle, every role can publish governance changes, while creating projects, labels and templates still requires a Coordinator or an [Owner](../glossary.md#owner).

## Flat team { #flat }

No management layers: one shared space where everyone pitches work and forms temporary teams on project boards.

--8<-- "s-flat.html"

**How it works**: everyone sits at the same level; people join the projects that make sense and disband when the work ships. Temporary work lives on kanban boards rather than permanent circles (see [Do you need circles yet?](organisation-layout.md#when-to-add-circles)). Reference: [Valve Handbook for New Employees](https://cdn.akamai.steamstatic.com/apps/valve/Valve_NewEmployeeHandbook.pdf).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | **Tension** → *Topic* · **Mandate** → *Guidelines* (optional) |
| **Starter circles** | **Organisation** (`Coordinated`): Founder (`Coordinator`), Team member (`Peer`) |
| **Labels** | `Pitch`, `Active`, `Blocked`, `Decision` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Team member** (`Peer`) | Purpose: pitch, join and ship work with peers. Accountabilities: update boards, share progress and blockers. |
| **Tension template** | **Project pitch** (`Operational`, recursive) | Sections: *Goal · Why now · Who wants to join · Rough scope* · Label: `Pitch` |
| **Tension template** | **Peer feedback** (`Question & help`, recursive) | Sections: *Context · What worked well · What to adjust* |
| **Project template** | **Project flow** (recursive) | Columns: `Pitch` → `Active` → `Shipped` (check **Allow peers to edit** on each board) |

**What stays a team convention**: how a pitch gets enough volunteers to start, and how peers review each other.

## Pyramid { #pyramid }

Classic functional hierarchy: departments stacked under leadership, one manager per unit, clear escalation.

--8<-- "s-pyramid.html"

**How it works**: people are grouped by speciality (operations, sales, finance, HR). Each department has one head who links it to leadership and approves decisions inside the unit. Reference: [Organizational structure](https://en.wikipedia.org/wiki/Organizational_structure) · [Fayolism](https://en.wikipedia.org/wiki/Fayolism).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | **Tension** → *Ticket* · **Mandate** → *Charter* (optional) |
| **Starter circles** | **Organisation** (`Coordinated`): General manager (`Coordinator`)<br>↳ **Department A** (`Coordinated`): Department head (`Coordinator`), Specialist (`Peer`)<br>↳ **Department B** (`Coordinated`): Department head (`Coordinator`), Specialist (`Peer`)<br>↳ **Department C** (`Coordinated`): Department head (`Coordinator`), Specialist (`Peer`) |
| **Labels** | `Approval`, `Cross-team`, `Incident`, `Blocked` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Department head** (`Coordinator`) | Purpose: plan, coordinate and deliver the department's objectives. Accountabilities: assign work, approve changes, escalate blockers. |
| **Role template** | **Specialist** (`Peer`) | Purpose: deliver work within the department's scope. Accountabilities: execute tasks, flag risks and dependencies. |
| **Tension template** | **Decision / Escalation** (`Governance`, recursive) | Sections: *Context · Options considered · Recommendation · Approval needed* · Label: `Approval` |
| **Tension template** | **Cross-department request** (`Question & help`, recursive) | Sections: *Requesting department · Deliverable · Needed by · Priority* · Label: `Cross-team` |
| **Tension template** | **Incident report** (`Alert`, recursive) | Sections: *Impact · Owner · Immediate mitigation · Root cause* · Label: `Incident` |
| **Project template** | **Department workflow** (recursive) | Columns: `Inbox` → `Approved` → `In Progress` → `Review` → `Done` |

**What stays a team convention**: reporting lines between people (Fractale models circle Coordinators, not personal bosses) and budgets.

## Association & cooperative { #assembly-and-board }

Members elect a board that steers the organisation; volunteer or activity circles run day-to-day work.

--8<-- "s-assembly.html"

**How it works**: all members meet in a general assembly (one member, one vote) to approve accounts, bylaws and the elected board; the board handles ongoing decisions and coordinates activity teams. References: [Cooperative Identity](https://ica.coop/en/cooperatives/cooperative-identity) · [Associations – governing bodies](https://www.service-public.gouv.fr/particuliers/vosdroits/F1121).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: On · **Guests can create tensions**: On |
| **Terminology** | **Tension** → *Topic* · **Mandate** → *Bylaws* (optional) |
| **Starter circles** | **Organisation** (`Coordinated`): Chair (`Coordinator`)<br>↳ **Board** (`Coordinated`): Treasurer (`Peer`), Secretary (`Peer`), Board member (`Peer`)<br>↳ **Activity A** (`Agile`): Team lead (`Coordinator`), Volunteer (`Peer`)<br>↳ **Activity B** (`Agile`): Team lead (`Coordinator`), Volunteer (`Peer`) |
| **Labels** | `Assembly`, `Budget`, `Volunteers`, `Event` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Board member** (`Peer`) | Purpose: steer the organisation between assemblies and represent members. Accountabilities: prepare budget, oversee activities. |
| **Role template** | **Team lead** (`Coordinator`) | Purpose: coordinate an activity circle and welcome volunteers. Accountabilities: organise tasks, keep the board updated. |
| **Role template** | **Volunteer** (`Peer`) | Purpose: contribute to the activity circle. Accountabilities: pick tasks, share updates. |
| **Tension template** | **Assembly motion** (`Governance`, recursive) | Sections: *Motion · Rationale · Quorum · Vote tally (For / Against / Abstain) · Outcome* · Label: `Assembly` |
| **Tension template** | **Board meeting** (`Operational`, on Board) | Sections: *Agenda · Budget & activity review · Decisions · Next meeting* |
| **Tension template** | **Volunteer call** (`Alert`, recursive) | Sections: *Activity · Roles needed · Date & place · How to join* · Label: `Volunteers` |
| **Tension template** | **Organisation news** (`Announcement`, on root) | Sections: *Summary · Details · How to take part* |
| **Project template** | **Event & activity** (recursive) | Columns: `Ideas` → `Planned` → `Volunteers needed` → `Done` |
| **Project template** | **Board decisions** (on Board) | Columns: `To discuss` → `Voted` → `In action` → `Closed` |

**What stays a team convention**: holding the general assembly vote, checking quorum and enforcing term limits; record the adopted motion in a tension on the root circle.

## Self-managing teams { #self-managing-teams }

Autonomous frontline teams own their work end to end; a small central service circle supports them on demand ("peach" model).

--8<-- "s-teams.html"

**How it works**: the periphery leads and the centre serves. Each local team runs its own planning, hiring and operations without a manager, asks a lean service centre for shared admin, and calls on a coach who advises without authority. References: [Buurtzorg – Our story](https://www.buurtzorg.com/our-story) · [Peach Organization (S3)](https://patterns.sociocracy30.org/peach-organization.html) · [Cell Structure Design](https://betacodex.org/the-betacodex/laws-and-concepts/cell-structure-design).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | Default (**Tension** / **Mandate**) |
| **Starter circles** | **Organisation** (`Coordinated`)<br>↳ **Team A** (`Agile`): Team member (`Peer`) ×3<br>↳ **Team B** (`Agile`): Team member (`Peer`) ×3<br>↳ **Service centre** (`Coordinated`): Service lead (`Coordinator`), Administration (`Peer`)<br>↳ **Coaching** (`Coordinated`): Coach (`Peer`) |
| **Labels** | `Advice`, `Support`, `Team decision`, `Split` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Team member** (`Peer`) | Purpose: serve local clients and co-manage the team. Accountabilities: share planning, rotate admin duties, participate in team decisions. |
| **Role template** | **Coach** (`Peer`) | Purpose: help teams solve conflicts and grow autonomy without deciding for them. Domains: coaching methods only (no operational authority). |
| **Tension template** | **Team decision** (`Governance`, recursive) | Sections: *Situation · Proposal · Peer input & objections · Agreed decision* · Label: `Team decision` |
| **Tension template** | **Support request** (`Question & help`, recursive) | Sections: *Team · What we need from Service centre · Urgency · Context* · Label: `Support` |
| **Tension template** | **Team retrospective** (`Operational`, recursive) | Sections: *What worked · Friction · Adjustments to try* |
| **Project template** | **Team operations** (recursive) | Columns: `New` → `Owned` → `In Progress` → `Done` |
| **Project template** | **Service desk** (on Service centre) | Columns: `Requested` → `In Progress` → `Waiting` → `Resolved` |

**What stays a team convention**: keeping admin duties rotated inside each team so no hidden boss appears, and keeping Owners from overriding teams.

## Circles of roles, holacracy-style { #holacracy }

Authority belongs to written roles inside nested circles, updated through structured governance and tactical meetings.

--8<-- "s-holacracy.html"

**How it works**: every role has a written purpose, domains (exclusive control) and accountabilities (ongoing work); the holder decides freely within that mandate, and a Circle lead assigns roles and priorities. References: [Holacracy Constitution v5.0](https://www.holacracy.org/constitution/5-0/) · [How Holacracy works](https://www.holacracy.org/how-it-works/).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | Default (**Tension** / **Mandate**) |
| **Starter circles** | **Organisation** (`Coordinated`): Circle lead (`Coordinator`), Facilitator (`Peer`), Secretary (`Peer`)<br>↳ **Circle A** (`Coordinated`): Circle lead (`Coordinator`), Facilitator (`Peer`), Secretary (`Peer`), Domain roles (`Peer`)<br>↳ **Circle B** (`Coordinated`): Circle lead (`Coordinator`), Facilitator (`Peer`), Secretary (`Peer`), Domain roles (`Peer`) |
| **Labels** | `Governance`, `Tactical`, `Policy`, `Metric` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Circle lead** (`Coordinator`) | Purpose: hold the circle's overall purpose. Accountabilities: assign people to roles, set priorities, allocate resources. |
| **Role template** | **Facilitator** (`Peer`) | Purpose: keep governance and tactical meetings aligned with the rules. Accountabilities: facilitate rounds, test objections. |
| **Role template** | **Secretary** (`Peer`) | Purpose: steward the circle's written records. Accountabilities: schedule meetings, capture outputs, interpret policies. |
| **Tension template** | **Governance proposal** (`Governance`, recursive) | Sections: *Tension · Proposal (role or policy change) · Clarifying questions · Reactions · Objections & integration* · Label: `Governance` |
| **Tension template** | **Tactical meeting** (`Operational`, recursive) | Sections: *Check-in · Checklists · Metrics · Project updates · Agenda & next actions · Closing* · Label: `Tactical` |
| **Tension template** | **Role request** (`Operational`, recursive) | Sections: *Requested role · Next action or project needed · Context* |
| **Project template** | **Tactical projects** (recursive) | Columns: `Waiting` → `Next action` → `In Progress` → `Done` |
| **Project template** | **Governance backlog** (recursive) | Columns: `Tensions` → `Proposal` → `In review` → `Adopted` |

**What stays a team convention**: Fractale has no built-in rep/linking role yet (members of a sub-circle send tensions to the parent circle, or hold a Peer role there); elections and objection rounds happen in the tension before the Circle lead clicks **Publish**.

## Circles by consent, sociocracy-style { #sociocracy }

Semi-autonomous circles with equal authority, deciding by consent and sharing feedback across levels.

--8<-- "s-sociocracy.html"

**How it works**: every circle has a clear aim and domain and decides by consent (no reasoned objection). In sociocracy, circles also share members with their parent circle to keep feedback flowing both ways. References: [Sociocracy basics](https://www.sociocracyforall.org/sociocracy/) · [Circle structure](https://www.sociocracyforall.org/organizational-circle-structure-in-sociocracy/) · [Consent decision-making](https://www.sociocracyforall.org/consent-decision-making/).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Agile** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | **Tension** → *Proposal* · **Mandate** → *Domain* (optional) |
| **Starter circles** | **General circle** (`Agile`): Circle member (`Peer`) ×3<br>↳ **Mission circle** (`Agile`): Circle member (`Peer`) ×2<br>↳ **Circle A** (`Agile`): Leader (`Peer`), Facilitator (`Peer`), Secretary (`Peer`), Circle member (`Peer`)<br>↳ **Circle B** (`Agile`): Leader (`Peer`), Facilitator (`Peer`), Secretary (`Peer`), Circle member (`Peer`) |
| **Labels** | `Consent`, `Selection`, `Review`, `Policy` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Leader** (`Peer`) | Purpose: coordinate operations within circle policies. Accountabilities: hold the operational overview, prepare meetings with the Facilitator. |
| **Role template** | **Facilitator** (`Peer`) | Purpose: hold space for rounds and consent. Accountabilities: guide rounds, test and integrate objections. |
| **Role template** | **Secretary** (`Peer`) | Purpose: keep circle memory accessible. Accountabilities: record decisions and review dates, maintain circle logbook. |
| **Role template** | **Circle member** (`Peer`) | Purpose: contribute to the circle's aim and take part in consent decisions. Accountabilities: join rounds, review proposals. |
| **Tension template** | **Consent proposal** (`Governance`, recursive) | Sections: *Proposal · Clarifying questions · Quick reactions · Consent round & objections · Decision & review date* · Label: `Consent` |
| **Tension template** | **Circle meeting** (`Operational`, recursive) | Sections: *Opening round · Admin & minutes · Agenda consent · Topics · Backlog · Closing round* |
| **Tension template** | **Role selection** (`Governance`, recursive) | Sections: *Role & term · Criteria · Nominations & reasons · Change round · Consent* · Label: `Selection` |
| **Project template** | **Circle backlog** (recursive) | Columns: `Backlog` → `Proposal` → `Consent round` → `Active` → `Evaluated` |

**What stays a team convention**: Fractale has no built-in linking/delegate role yet (to double-link two circles today, give a member a regular Peer role in both); agree not to click **Publish** until the consent round completes, since every role in an **Agile** circle can publish.

## Squads & chapters { #squads-and-chapters }

Cross-functional product squads ship independently while craft chapters share standards and coaching across squads.

--8<-- "s-squads.html"

**How it works**: each **Squad** is a small multidisciplinary team owning a product area (its Product owner orders priorities; the squad decides how to build). Each **Chapter** groups people of the same craft across squads to share practices, tooling and mentoring. References: [Scaling Agile @ Spotify](https://blog.crisp.se/wp-content/uploads/2012/11/SpotifyScaling.pdf) · [The Scrum Guide](https://scrumguides.org/scrum-guide.html) · [Matrix management](https://en.wikipedia.org/wiki/Matrix_management).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: Off · **Guests can create tensions**: On |
| **Terminology** | **Tension** → *Issue* · **Mandate** → *Charter* (optional) |
| **Starter circles** | **Organisation** (`Coordinated`)<br>↳ **Squad A** (`Agile`): Product owner (`Coordinator`), Squad member (`Peer`) ×3<br>↳ **Squad B** (`Agile`): Product owner (`Coordinator`), Squad member (`Peer`) ×3<br>↳ **Chapter A** (`Coordinated`): Chapter lead (`Coordinator`), Chapter member (`Peer`) ×2<br>↳ **Chapter B** (`Coordinated`): Chapter lead (`Coordinator`), Chapter member (`Peer`) ×2 |
| **Labels** | `Feature`, `Bug`, `Blocker`, `RFC`, `Tech debt` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Product owner** (`Coordinator`) | Purpose: maximise product value delivered by the squad. Accountabilities: maintain backlog, clarify priorities, align roadmap with other squads. |
| **Role template** | **Chapter lead** (`Coordinator`) | Purpose: grow craft quality and support people across squads. Accountabilities: facilitate standards, mentor chapter members. |
| **Role template** | **Squad member** (`Peer`) | Purpose: design, build, test and ship within the squad. Accountabilities: deliver stories, surface blockers. |
| **Role template** | **Chapter member** (`Peer`) | Purpose: contribute to shared craft standards across squads. Accountabilities: review RFCs, share learnings. |
| **Tension template** | **Feature story** (`Operational`, recursive) | Sections: *User goal · Acceptance criteria · Dependencies · Links* · Label: `Feature` |
| **Tension template** | **Cross-squad blocker** (`Alert`, recursive) | Sections: *Blocked squad · Blocking squad · Impact · Proposed unblock* · Label: `Blocker` |
| **Tension template** | **Chapter RFC** (`Governance`, on Chapters) | Sections: *Context · Proposal · Trade-offs · Rollout plan* · Label: `RFC` |
| **Tension template** | **Retrospective** (`Operational`, recursive) | Sections: *Keep · Stop · Try · Actions* |
| **Project template** | **Squad sprint** (recursive) | Columns: `Backlog` → `Ready` → `In Progress` → `In Review` → `Done` |
| **Project template** | **Chapter roadmap** (on Chapters) | Columns: `Proposed` → `Trial` → `Adopted` |

**What stays a team convention**: each person holds two roles (one in a Squad, one in a Chapter) because a circle has only one parent; for a classic function-vs-project matrix, use circles for functions and a project board with **Collaborators** for each project.

## Open community { #open-community }

Open to outside contributors: rights are earned by contributing, and topic groups own their area.

--8<-- "s-community.html"

**How it works**: work happens in the open. Anyone can join as a Guest to report issues or ask questions; contributors earn Reviewer and Maintainer roles inside topic working groups, most choices pass by lazy consensus (`+1` / `0` / `-1`), and only deadlocks escalate to the steering committee. References: [How the ASF works](https://www.apache.org/foundation/how-it-works/) · [Kubernetes governance](https://github.com/kubernetes/community/blob/master/governance.md).

**Settings & starter circles**

| Element | Configuration |
|---|---|
| **Root & access** | Root: **Coordinated** · **Users can join this organisation**: On · **Guests can create tensions**: On · **Only allow template-based tensions**: On |
| **Terminology** | **Tension** → *Issue* · **Mandate** → *Charter* (optional) |
| **Starter circles** | **Organisation** (`Coordinated`): Steering member (`Coordinator`) ×3<br>↳ **Group A** (`Coordinated`): Maintainer (`Coordinator`), Reviewer (`Peer`) ×2<br>↳ **Group B** (`Coordinated`): Maintainer (`Coordinator`), Reviewer (`Peer`) ×2 |
| **Labels** | `Bug`, `RFC`, `Good first issue`, `Vote`, `Release` |

**Templates included**

| Kind | Template | Details |
|---|---|---|
| **Role template** | **Steering member** (`Coordinator`) | Purpose: steward community health, assets and charter. Accountabilities: resolve escalations, oversee elections. |
| **Role template** | **Maintainer** (`Coordinator`) | Purpose: own a topic group's roadmap and quality. Accountabilities: triage issues, sponsor new reviewers, approve releases. |
| **Role template** | **Reviewer** (`Peer`) | Purpose: review contributions and help newcomers. Accountabilities: triage, give feedback, mentor contributors. |
| **Tension template** | **Bug report** (`Operational`, recursive) | Sections: *Steps to reproduce · Expected · Actual · Environment / version* · Label: `Bug` |
| **Tension template** | **Enhancement / RFC** (`Operational`, recursive) | Sections: *Problem · Proposal · Alternatives · Migration impact* · Label: `RFC` |
| **Tension template** | **Lazy consensus vote** (`Governance`, recursive) | Sections: *Proposal · Voting (+1 / 0 / -1 with rationale) · Closing date* · Label: `Vote` |
| **Tension template** | **Release notes** (`Announcement`, on root) | Sections: *Highlights · Breaking changes · Contributors* · Label: `Release` |
| **Project template** | **Issue triage** (recursive) | Columns: `Triage` → `Accepted` → `In Progress` → `In Review` → `Released` |
| **Project template** | **Roadmap** (on root) | Columns: `RFC` → `Planned` → `In Progress` → `Shipped` |

**What stays a team convention**: promoting contributors along the trust ladder (a Coordinator invites an active [Guest](../glossary.md#guest) onto a Reviewer or Maintainer role) and cross-group working groups (run them as a project board in the root circle with **Collaborators**).

## Other structures { #other-structures }

Seven other structures you may hear about, and how each maps to the templates above.

| Structure | In one sentence | Closest mapping in Fractale | Reference |
|---|---|---|---|
| Matrix | Each person answers to two managers, usually a functional head and a project lead | [Squads & chapters](#squads-and-chapters): circles for functions, one board with **Collaborators** per project | [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) |
| Team of teams | Several small teams build one product with one product owner and one shared backlog | [Squads & chapters](#squads-and-chapters): one product circle holding **Agile** team circles and one shared backlog board | [LeSS](https://less.works/less/framework) |
| Four team types | Delivery teams supported by platform, enabling and specialist teams with fixed interaction modes | One circle per team, with its team type written in its **Purpose** | [Team Topologies](https://teamtopologies.com/key-concepts) |
| Internal market | Very small units that keep their own accounts and buy and sell services to each other | [Self-managing teams](#self-managing-teams) with a Coordinator per unit; pricing and accounting stay outside Fractale | [Amoeba management](https://global.kyocera.com/inamori/about/manager/amoeba/) |
| Federation | Independent organisations send delegates to a shared body with limited scope | [Sociocracy-style](#sociocracy): one circle per member organisation plus a delegate circle | [Delegate Circle](https://patterns.sociocracy30.org/delegate-circle.html) |
| Viable system model | Every unit repeats five functions: operations, coordination, control, intelligence and policy | A checklist rather than a template: verify each circle covers the five functions in its roles | [Viable system model](https://en.wikipedia.org/wiki/Viable_system_model) |
| Teal organisations | A family built on self-management, wholeness and evolutionary purpose rather than a single chart | [Self-managing teams](#self-managing-teams) or [Holacracy-style](#holacracy) | [Reinventing Organizations](https://en.wikipedia.org/wiki/Reinventing_Organizations) |

## Set up a template today { #first-steps }

- **Step 1**: pick the closest template above and create your organisation, public or private. See the [Quick start](../start/quickstart.md).
- **Step 2**: in **Settings** → **Organisation**, set the access switches and optional **Terminology**.
- **Step 3**: in **Settings**, create the template's **Labels**, **Role templates**, **Tension templates** and **Project templates** on the root circle (check **Recursive** on tension and project templates).
- **Step 4**: create the starter circles with their governance mode, then add roles from your **Role templates** and invite people. See [Invitations and membership](../invitations.md).
- **Step 5**: open your first project board from a **Project template**, start opening tensions from your **Tension templates**, and adjust the structure over time with **Governance** tensions.

[Create your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
