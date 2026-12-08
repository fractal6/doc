---
title: Holacracy, sociocracy, cooperatives and nonprofits
description: "Eight organisation structures to build in Fractale: the problem each solves, its cost, and a starter kit of circles, roles and templates."
---

# Organisation structures in Fractale: holacracy, sociocracy, cooperative, nonprofit

<div class="f6n-hero f6n-green">
--8<-- "g-types.html"
</div>

Fractale is an operating system for organisations. You build the structure yours needs with [circles](../glossary.md#circle), [roles](../glossary.md#role) and [tensions](../glossary.md#tension), and you adjust it as the work evolves, step by step. Below are eight structures other organisations use: the problem each one solves, what it costs, and how to build it.

--8<-- "s-typologies.html"

Eight shapes you can build from the same circles, roles and links — click any shape to jump to it. Your legal form does not lock your shape: a cooperative keeps its assembly and elected board at the root and can run self-managing teams or sociocracy-style circles underneath.

Already know how you want to work? [Map it in Fractale](organisation-layout.md#when-to-add-circles).

## Eight shapes at a glance { #eight-shapes }

Each shape is an arrangement of circles, roles and authority. They are ordered from the simplest and most centralised to the most distributed.

| Shape | How it works | Solves | It fits |
|---|---|---|---|
| [Flat organisation](#flat) | One circle, no management layer; work lives on project boards | Approvals that slow a small team | Small team, studio, early startup |
| [Hierarchy (pyramid)](#pyramid) | Specialist departments under leadership, one manager per department | Doubt about who decides | Stable operations with clear managers |
| [Association & cooperative](#assembly-and-board) | Members elect a board that steers; activity circles run daily work | More member-owners than people to run things | Nonprofits, clubs, cooperatives |
| [Squads & chapters](#squads-and-chapters) | Multidisciplinary product circles crossed by shared craft circles | Product teams that wait on specialist departments | Software and product organisations |
| [Self-managing teams](#self-managing-teams) | Autonomous frontline teams supported on request by a lean service centre | Decisions taken at head office, far from the people served | Many similar local units |
| [Holacracy-style](#holacracy) | Nested circles of written roles updated in governance meetings | Authority tied to people instead of written roles | Teams that put each responsibility in writing |
| [Sociocracy-style](#sociocracy) | Equal-authority circles deciding by consent and sharing members | Decisions imposed on the people who carry them out | Cooperatives, collectives, schools |
| [Open community](#open-community) | Guests join in the open and earn roles inside topic groups | Outsiders who want to contribute without being hired | Open-source projects, volunteer networks |

Start with the simplest shape that matches how you work today. [Mix and change](#mix-and-change) covers the moves from one to another, and [Other structures](#other-structures) lists four more.

## What you build with { #how-to-read }

| Block | What it is |
|---|---|
| [Circle](../glossary.md#circle) | A team or a topic. A circle can hold other circles. |
| [Role](../glossary.md#role) | A job with a written [mandate](../glossary.md#mandate) and an [authority](../circle.md#authority), Peer or Coordinator. |
| [Governance mode](../circle.md#governance) | Set circle by circle. **Coordinated**: Coordinators change the circle. **Agile**: every role in the circle can. |
| [Tension](../glossary.md#tension) | Anything you raise: a task, a question, a proposal to change a role or a circle. |
| [Project board](../projects.md) | Kanban columns for work that has an end. |
| [Templates](../settings.md#templates) | Roles, tension forms and boards you define once and reuse in every circle. |

The structure stays yours to change:

- **Mix**: you set the governance mode circle by circle, so a **Coordinated** department can sit next to an **Agile** team.
- **Rearrange**: from a circle's **...** menu on the **Overview** map you edit its mode and mandate or archive it, and **Move** sends a role or a circle to another parent. See [Governance](../circle.md#governance) and [Archiving](../circle.md#archiving).
- **Keep the history**: each circle and each role has its own [governance tension](../tension.md#governance-tensions). Any member proposes a change there, and a Coordinator clicks **Publish**.

<div class="f6s-legend" aria-label="Diagram legend">
  <span><i class="f6s-dot f6s-dot-circle"></i> Circle</span>
  <span><i class="f6s-dot f6s-dot-coord"></i> Coordinator role</span>
  <span><i class="f6s-dot f6s-dot-peer"></i> Peer role</span>
  <span><i class="f6s-line"></i> Circles that work together, both ways</span>
</div>

!!! note "Visibility is a second, separate choice"
    A structure sets how your circles decide. Who can see each circle is another setting: you can build any structure below in a public or a private organisation, and hide a single circle for sensitive topics. The **Users can join this organisation** switch applies to public organisations. See [Who sees what](organisation-layout.md#who-sees-what).

## The eight shapes { #shapes }

Each shape below shows its circle map, how it works, the problem it solves, what it costs and how it maps to Fractale. It ends with a **starter kit**: the settings, circles, roles, labels and templates to create. [Build a starter kit by hand](#first-steps) lists the steps. In the kits, a template marked *shared* is [shared with sub-circles](../settings.md#templates).

### Flat organisation { #flat }

One circle and no management layer: you pitch work, join a board, and leave it once the work ships.

--8<-- "s-flat.html"

**How it works**: everyone sits at the same level; people join the projects that make sense and disband when the work ships. Temporary work lives on kanban boards rather than permanent circles (see [Do you need circles yet?](organisation-layout.md#when-to-add-circles)). Reference: [Valve Handbook for New Employees](https://cdn.akamai.steamstatic.com/apps/valve/Valve_NewEmployeeHandbook.pdf).

- **Solves**: approvals that slow a small team. Each person picks the projects they judge most useful.
- **Costs**: the handbook cited above lists the weak points of this structure, including "Helping new people find their way" and "Making predictions longer than a few months out".
- **Change it when**: a board never empties, or a group needs roles of its own. Give that work a circle: [Do you need circles yet?](organisation-layout.md#when-to-add-circles).

**In Fractale**: one **Coordinated** circle. The founder holds a Coordinator role and creates the boards; the others hold a Peer role. Your team agrees on two points outside Fractale: the number of volunteers a pitch needs, and the way peers review each other.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Project pitch** (`Operational`, shared) | Sections: *Goal · Why now · Who wants to join · Rough scope* · Label: `Pitch` |
    | **Tension template** | **Peer feedback** (`Question & help`, shared) | Sections: *Context · What worked well · What to adjust* |
    | **Project template** | **Project flow** (shared) | Columns: `Pitch` → `Active` → `Shipped` (check **Allow peers to edit** on each board) |

### Hierarchy (pyramid) { #pyramid }

Departments under one leadership circle, with one manager per department.

--8<-- "s-pyramid.html"

**How it works**: each department groups the people of one speciality (operations, sales, finance, HR) and has one head who links it to leadership and approves decisions inside the unit. References: [Organizational structure](https://en.wikipedia.org/wiki/Organizational_structure) · [Fayolism](https://en.wikipedia.org/wiki/Fayolism) · [Fayol, 1917 (in French)](https://fr.wikisource.org/wiki/Administration_industrielle_et_g%C3%A9n%C3%A9rale).

- **Solves**: doubt about who decides. Each department has one head, and each request follows one path up.
- **Costs**: the first reference above names the typical problem: communication "can be rather rigid, making the organization slow and inflexible".
- **Change it when**: the requests of one team queue at its manager. Switch that circle to **Agile** and leave the others alone: [Self-managing teams](#self-managing-teams).

**In Fractale**: each circle is **Coordinated**, with the department head as its Coordinator role and the specialists as Peers. Fractale knows the Coordinators of a circle and has no personal reporting line; reporting lines and budgets stay outside.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Decision / Escalation** (`Governance`, shared) | Sections: *Context · Options considered · Recommendation · Approval needed* · Label: `Approval` |
    | **Tension template** | **Cross-department request** (`Question & help`, shared) | Sections: *Requesting department · Deliverable · Needed by · Priority* · Label: `Cross-team` |
    | **Tension template** | **Incident report** (`Alert`, shared) | Sections: *Impact · Owner · Immediate mitigation · Root cause* · Label: `Incident` |
    | **Project template** | **Department workflow** (shared) | Columns: `Inbox` → `Approved` → `In Progress` → `Review` → `Done` |

### Association & cooperative { #assembly-and-board }

Members elect a board that steers the organisation, and activity circles run the daily work: a shape that fits associations, nonprofits and cooperatives.

--8<-- "s-assembly.html"

**How it works**: all members meet in a general assembly (one member, one vote) to approve accounts, bylaws and the elected board; the board handles ongoing decisions and coordinates activity teams. References: [Cooperative Identity](https://ica.coop/en/cooperatives/cooperative-identity) · [Annual general meeting](https://en.wikipedia.org/wiki/Annual_general_meeting).

- **Solves**: an organisation owned by more members than can run it. They elect a board and vote on the main choices in assembly.
- **Costs**: between two assemblies the board decides for all members, who depend on its reports to follow.
- **Change it when**: an activity grows into several teams that wait on the board. Let them run as [Self-managing teams](#self-managing-teams).

**In Fractale**: the organisation's members form the assembly; the Board is a **Coordinated** circle, and each activity is an **Agile** circle with a Team lead. Hold the vote, the quorum check and the terms of office outside Fractale, then record each adopted motion in a tension on the root circle.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Assembly motion** (`Governance`, shared) | Sections: *Motion · Rationale · Quorum · Vote tally (For / Against / Abstain) · Outcome* · Label: `Assembly` |
    | **Tension template** | **Board meeting** (`Operational`, on Board) | Sections: *Agenda · Budget & activity review · Decisions · Next meeting* |
    | **Tension template** | **Volunteer call** (`Alert`, shared) | Sections: *Activity · Roles needed · Date & place · How to join* · Label: `Volunteers` |
    | **Tension template** | **Organisation news** (`Announcement`, on root) | Sections: *Summary · Details · How to take part* |
    | **Project template** | **Event & activity** (shared) | Columns: `Ideas` → `Planned` → `Volunteers needed` → `Done` |
    | **Project template** | **Board decisions** (on Board) | Columns: `To discuss` → `Voted` → `In action` → `Closed` |

### Squads & chapters { #squads-and-chapters }

Product squads ship on their own, and craft chapters keep standards shared across squads: the structure known as the Spotify model.

--8<-- "s-squads.html"

**How it works**: each **Squad** is a small multidisciplinary team owning a product area (its Product owner orders priorities; the squad decides how to build). Each **Chapter** groups people of the same craft across squads to share practices, tooling and mentoring. References: [Scaling Agile @ Spotify](https://blog.crisp.se/2012/11/14/henrikkniberg/scaling-agile-at-spotify) · [The Scrum Guide](https://scrumguides.org/scrum-guide.html) · [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) · [Scaled autonomy at Spotify](https://doi.org/10.1016/j.jss.2023.111649).

- **Solves**: product teams that wait on specialist departments. Each squad holds the skills it needs to ship.
- **Costs**: each person sits in two groups and follows two leads: the product owner for what to build, the chapter lead for how.
- **Change it when**: squads share one backlog and block each other. See *Team of teams* in [Other structures](#other-structures).

**In Fractale**: squads are **Agile** circles with a Product owner as Coordinator, and chapters are **Coordinated** circles next to them. A circle has one parent, so each person holds two roles, one in a squad and one in a chapter. For a function-and-project matrix, use circles for the functions and one board with **Collaborators** per project.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Feature story** (`Operational`, shared) | Sections: *User goal · Acceptance criteria · Dependencies · Links* · Label: `Feature` |
    | **Tension template** | **Cross-squad blocker** (`Alert`, shared) | Sections: *Blocked squad · Blocking squad · Impact · Proposed unblock* · Label: `Blocker` |
    | **Tension template** | **Chapter RFC** (`Governance`, on Chapters) | Sections: *Context · Proposal · Trade-offs · Rollout plan* · Label: `RFC` |
    | **Tension template** | **Retrospective** (`Operational`, shared) | Sections: *Keep · Stop · Try · Actions* |
    | **Project template** | **Squad sprint** (shared) | Columns: `Backlog` → `Ready` → `In Progress` → `In Review` → `Done` |
    | **Project template** | **Chapter roadmap** (on Chapters) | Columns: `Proposed` → `Trial` → `Adopted` |

### Self-managing teams { #self-managing-teams }

Frontline teams run their own work, and a small service centre supports them on request (the "peach" model).

--8<-- "s-teams.html"

**How it works**: the periphery leads and the centre serves. Each local team runs its own planning, hiring and operations without a manager, asks a lean service centre for shared admin, and calls on a coach who advises without authority. References: [Buurtzorg – Our story](https://www.buurtzorg.com/our-story) · [Peach Organization (S3)](https://patterns.sociocracy30.org/peach-organization.html) · [Buurtzorg case study](https://doi.org/10.1007/s41469-024-00184-y).

- **Solves**: decisions taken at head office, far from the people the teams serve. Each team plans, hires and organises its own work.
- **Costs**: the teams need to look alike and to share a few rules. A member who collects the admin duties turns into a manager nobody chose.
- **Change it when**: team members step on each other's work and need written roles: [Circles of roles](#holacracy).

**In Fractale**: the team circles run in **Agile**, with no Coordinator role; the service centre is a **Coordinated** circle. The coach holds a Peer role in a separate Coaching circle, with no rights inside the teams. Owners keep their rights on every circle, so agree that they stay out of team decisions.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Team decision** (`Governance`, shared) | Sections: *Situation · Proposal · Peer input & objections · Agreed decision* · Label: `Team decision` |
    | **Tension template** | **Support request** (`Question & help`, shared) | Sections: *Team · What we need from Service centre · Urgency · Context* · Label: `Support` |
    | **Tension template** | **Team retrospective** (`Operational`, shared) | Sections: *What worked · Friction · Adjustments to try* |
    | **Project template** | **Team operations** (shared) | Columns: `New` → `Owned` → `In Progress` → `Done` |
    | **Project template** | **Service desk** (on Service centre) | Columns: `Requested` → `In Progress` → `Waiting` → `Resolved` |

### Circles of roles, holacracy-style { #holacracy }

Authority sits in written roles inside nested circles, and the team updates those roles in governance meetings.

--8<-- "s-holacracy.html"

**How it works**: every role has a written purpose, domains (exclusive control) and accountabilities (ongoing work); the holder decides within that mandate, and a Circle lead assigns roles and priorities. References: [Holacracy Constitution v5.0](https://www.holacracy.org/constitution/5-0/) · [How Holacracy works](https://www.holacracy.org/how-it-works/).

- **Solves**: authority that depends on the person. The written mandate states what each role decides, and its holder decides it without asking.
- **Costs**: a written rulebook to learn, and a governance meeting each time a role changes.
- **Change it when**: the Circle lead slows each change of role. Switch the circle to **Agile**: [Circles by consent](#sociocracy).

**In Fractale**: nested **Coordinated** circles. The Circle lead is the Coordinator role; Facilitator and Secretary are Peer roles you define once as **Role templates**. Fractale has no rep or linking role yet: members of a sub-circle send tensions to the parent circle, or hold a Peer role there. Run elections and objection rounds in the tension, then the Circle lead clicks **Publish**.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Governance proposal** (`Governance`, shared) | Sections: *Tension · Proposal (role or policy change) · Clarifying questions · Reactions · Objections & integration* · Label: `Governance` |
    | **Tension template** | **Tactical meeting** (`Operational`, shared) | Sections: *Check-in · Checklists · Metrics · Project updates · Agenda & next actions · Closing* · Label: `Tactical` |
    | **Tension template** | **Role request** (`Operational`, shared) | Sections: *Requested role · Next action or project needed · Context* |
    | **Project template** | **Tactical projects** (shared) | Columns: `Waiting` → `Next action` → `In Progress` → `Done` |
    | **Project template** | **Governance backlog** (shared) | Columns: `Tensions` → `Proposal` → `In review` → `Adopted` |

### Circles by consent, sociocracy-style { #sociocracy }

Circles with equal authority decide by consent and share members to keep feedback moving.

--8<-- "s-sociocracy.html"

**How it works**: every circle has a clear aim and domain and decides by consent (no reasoned objection). In sociocracy, circles also share members with their parent circle to keep feedback flowing both ways. References: [Sociocracy basics](https://www.sociocracyforall.org/sociocracy/) · [Circle structure](https://www.sociocracyforall.org/organizational-circle-structure-in-sociocracy/) · [Consent decision-making](https://www.sociocracyforall.org/consent-decision-making/).

- **Solves**: decisions imposed on the people who carry them out. A proposal passes once no member of the circle holds a reasoned objection.
- **Costs**: each policy decision takes a round with the whole circle, and each round needs a facilitator.
- **Change it when**: a circle needs one person to settle daily priorities. Give one role Coordinator authority and switch the circle to **Coordinated**.

**In Fractale**: each circle runs in **Agile** and each role is a Peer. Fractale has no linking or delegate role yet: to link two circles, give one member a Peer role in both. In an **Agile** circle every role can publish, so agree to click **Publish** after the consent round.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Consent proposal** (`Governance`, shared) | Sections: *Proposal · Clarifying questions · Quick reactions · Consent round & objections · Decision & review date* · Label: `Consent` |
    | **Tension template** | **Circle meeting** (`Operational`, shared) | Sections: *Opening round · Admin & minutes · Agenda consent · Topics · Backlog · Closing round* |
    | **Tension template** | **Role selection** (`Governance`, shared) | Sections: *Role & term · Criteria · Nominations & reasons · Change round · Consent* · Label: `Selection` |
    | **Project template** | **Circle backlog** (shared) | Columns: `Backlog` → `Proposal` → `Consent round` → `Active` → `Evaluated` |

### Open community { #open-community }

Outside contributors come in as guests and earn roles in topic groups led by a core of maintainers: a shape that fits open-source projects and volunteer networks.

--8<-- "s-community.html"

**How it works**: work happens in the open. Anyone can join as a Guest to report issues or ask questions; contributors earn Reviewer and Maintainer roles inside topic working groups, most choices pass by lazy consensus (`+1` / `0` / `-1`), and only deadlocks escalate to the steering committee. References: [How the ASF works](https://www.apache.org/foundation/how-it-works/) · [Kubernetes governance](https://github.com/kubernetes/community/blob/main/governance.md).

- **Solves**: people who want to contribute without being hired. They enter as [Guests](../glossary.md#guest), then earn a Reviewer or a Maintainer role in a topic group.
- **Costs**: a proposal waits for objections before it passes, and work across groups "implies a certain amount of overhead", in the words of the second reference above.
- **Change it when**: the maintainers of a group cannot follow each contribution. Create a second group circle and move part of the tensions there.

**In Fractale**: steering members hold Coordinator roles in the root circle; each topic group is a **Coordinated** circle with a Maintainer as Coordinator and Reviewers as Peers. The organisation is public, with **Users can join this organisation** on: a visitor clicks **Join this organisation** and comes in as a Guest once a Coordinator accepts. A Coordinator invites an active Guest onto a role, since Fractale promotes nobody on its own. Run a working group across several groups as a board in the root circle with **Collaborators**.

??? abstract "Starter kit: settings, circles and templates"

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
    | **Tension template** | **Bug report** (`Operational`, shared) | Sections: *Steps to reproduce · Expected · Actual · Environment / version* · Label: `Bug` |
    | **Tension template** | **Enhancement / RFC** (`Operational`, shared) | Sections: *Problem · Proposal · Alternatives · Migration impact* · Label: `RFC` |
    | **Tension template** | **Lazy consensus vote** (`Governance`, shared) | Sections: *Proposal · Voting (+1 / 0 / -1 with rationale) · Closing date* · Label: `Vote` |
    | **Tension template** | **Release notes** (`Announcement`, on root) | Sections: *Highlights · Breaking changes · Contributors* · Label: `Release` |
    | **Project template** | **Issue triage** (shared) | Columns: `Triage` → `Accepted` → `In Progress` → `In Review` → `Released` |
    | **Project template** | **Roadmap** (on root) | Columns: `RFC` → `Planned` → `In Progress` → `Shipped` |

## Mix and change { #mix-and-change }

Each circle carries its own governance mode, so one organisation can hold several structures:

- A pyramid with one self-managing team: the departments stay **Coordinated** and one team circle runs in **Agile**.
- A cooperative that ships a product: the elected board sits at the root, with squads and chapters below it.

--8<-- "s-evolve.html"

At first, work passes between the separate Design and Engineering circles. The organisation borrows one idea from another model: it tries a Product A circle with both skills alongside the specialist circles. It then switches to two product circles, A and B, each with both skills. The Finance circle stays shared throughout.

Typical moves, one circle at a time:

| You notice | You change | Details |
|---|---|---|
| A circle waits on its Coordinator for each edit | Switch that circle to **Agile** | [Governance](../circle.md#governance) |
| A team needs one person to settle priorities | Switch the circle to **Coordinated** and make sure one role in it has Coordinator authority | [Authority](../circle.md#authority) |
| A board never empties | Create a circle for that work and move its tensions there | [Do you need circles yet?](organisation-layout.md#when-to-add-circles) |
| A circle holds two teams | Create a second circle and **Move** part of the roles into it | [Contracts](../tension.md#contracts) |
| People of one craft sit in several teams | Add a circle for the craft and give each person a second role there | [Squads & chapters](#squads-and-chapters) |
| Several circles need the same role | Define it once as a **Role template** | [Role templates](../circle.md#role-templates) |
| A circle has no work left | **Archive** it; its history stays readable | [Archiving](../circle.md#archiving) |

## Other structures { #other-structures }

Four more structures you may hear about, with the closest structure above for each.

| Structure | In one sentence | Closest mapping in Fractale | Reference |
|---|---|---|---|
| Matrix | Each person answers to two managers, usually a functional head and a project lead | [Squads & chapters](#squads-and-chapters): circles for functions, one board with **Collaborators** per project | [Matrix management](https://en.wikipedia.org/wiki/Matrix_management) |
| Team of teams | Several small teams build one product with one product owner and one shared backlog | [Squads & chapters](#squads-and-chapters): one product circle holding **Agile** team circles and one shared backlog board | [LeSS](https://less.works/less/framework) |
| Team Topologies | Delivery teams supported by platform, enabling and specialist teams with fixed interaction modes | [Self-managing teams](#self-managing-teams): the delivery teams are the team circles, the platform team is the service centre and the enabling team is the Coaching circle; a specialist team gets a circle of its own | [Team Topologies](https://teamtopologies.com/key-concepts) |
| Federation | Independent organisations send delegates to a shared body with limited scope | [Sociocracy-style](#sociocracy): one circle per member organisation plus a delegate circle | [Delegate Circle](https://patterns.sociocracy30.org/delegate-circle.html) · [Fractal Organization](https://patterns.sociocracy30.org/fractal-organization.html) |

## Build a starter kit by hand { #first-steps }

- **Step 1**: pick the closest structure above and create your organisation, public or private. See the [Quick start](../start/quickstart.md).
- **Step 2**: in **Settings** → **Organisation**, set the access switches and optional **Terminology**.
- **Step 3**: in **Settings**, create the kit's **Labels**, **Role templates**, **Tension templates** and **Project templates** on the root circle (check **Share with sub-circles** on tension and project templates).
- **Step 4**: create the starter circles with their governance mode, then add roles from your **Role templates** and invite people. See [Invitations and membership](../invitations.md).
- **Step 5**: open your first board from a **Project template** and your first tensions from the **Tension templates**. Adjust the structure later, step by step: [Mix and change](#mix-and-change).

[Create your organisation on fractale.co](https://fractale.co/signup){:target="_blank"}
