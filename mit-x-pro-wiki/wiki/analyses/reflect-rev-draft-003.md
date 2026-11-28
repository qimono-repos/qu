---
title: "Reflect & Review: draft 003 — investment and industrial translation"
type: analysis
status: brainstorm
created: 2026-11-28
assignment: "[[sources/week-4-08-reflect-and-review]]"
previous: "[[analyses/reflect-rev-draft-002]]"
---

# Reflect & Review draft 003 — Question 3

This is a working continuation of [[analyses/reflect-rev-draft-002]], not the final 150–300-word submission. Questions 1 and 2 and the visualization remain in draft 002 and [[analyses/trapped-ion-technology-evolution]]; no change to Grok's visualization work.

> Imagine that you are responsible for investing the money of a company or a funding agency interested in the further development of quantum computation. Would you invest your money in your chosen paper's project? Why or why not?

## 1. Personal commitment and investment thesis

**[Founder position]** Yes. I have made a career decision to move from conventional software engineering and machine-learning consulting into quantum-classical software and industrial adoption. My chosen paper, [Zhang et al. (2017)](https://doi.org/10.1038/nature24654), demonstrates the capability to study correlated quantum systems using 53 trapped ions. I would support further development of this research direction, and participate from the application side: identify valuable industrial problems, establish classical baselines, and communicate the hardware requirements that would make quantum solutions viable.

The proposed feedback loop is scientific research → improved hardware → industrial applications → economic value → further R&D investment. Qimono aims to stimulate this loop through customer discovery, benchmarking and implementation consultancy. This is indirect participation in hardware development, not a claim to manufacture trapped-ion processors. Practical advantage on an industrially meaningful task is distinct from quantum supremacy on a benchmark.

## 2. Chemistry and food production

The canonical course example is [[concepts/quantum-chemistry]] and [Simulation of chemistry problems](../sources/week-4-04-simulation-of-chemistry-problems.md): Haber–Bosch uses high temperature and pressure to produce ammonia, whereas nitrogenase operates under mild conditions with ATP-dependent electron transfer. Ammonia is the feedstock for mineral nitrogen fertilizers. The [IEA roadmap](https://www.iea.org/reports/ammonia-technology-roadmap/executive-summary) estimates that 70% of ammonia goes to fertilizer, with global average energy intensity of 41 GJ/t versus 28 GJ/t for best available natural-gas technology (2021 report, not current plant-specific measurements).

$$
N_2+3H_2\rightarrow 2NH_3
$$

Biological nitrogen fixation:

$$
N_2+8H^++8e^-\rightarrow 2NH_3+H_2
$$

At least 16 ATP are hydrolyzed per N2 in the canonical Mo-nitrogenase stoichiometry. Mild conditions do not mean zero energy cost. [Nitrogenase mechanism review](https://pubmed.ncbi.nlm.nih.gov/19489731/).

A useful parallel timeline: [Reiher et al. (2017)](https://doi.org/10.1073/pnas.1619152114) proposed fault-tolerant quantum computation for nitrogenase reaction mechanisms in the same year as Zhang's experimental many-body simulation. [Zhai et al. (2026)](https://doi.org/10.1126/sciadv.aeg7106) later showed that high-order coupled cluster and DMRG, with extrapolation, could estimate the resting-state FeMoco model energy with uncertainty on the order of chemical accuracy. These are complementary research lines, not direct descendants of Zhang's Ising experiment.

### What chemical accuracy means in an applied project

One kcal/mol is about 0.0434 eV per molecule. In a reaction pathway, differences in intermediate and transition-state free energies help determine favored mechanisms and reaction rates. Accurate ground-state electronic energy for one model is necessary for some calculations but does not establish the full catalytic cycle, kinetics, selectivity, or industrial viability.

The published FeMoco benchmark uses 113 electrons in 76 spatial orbitals (152 spin orbitals before encoding reductions). Its authors report about 2.77 million CPU core-hours for the extrapolated UDMRG workflow. Their projected quantum runtime assumes future fault-tolerant hardware and favorable state overlap; it is not a measured quantum result. See [full journal article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13685976/) and [[analyses/femoco-classical-benchmark-2026]].

Proposed implementation with a computational chemist:

| Stage | Chemistry deliverable | Computational method / gate |
|---|---|---|
| 1 | Identify a specific N2-binding, proton/electron transfer or catalyst-fragment question with industrial R&D | Literature, experimental reference, define relevant states and observables |
| 2 | Build consistent geometries, active spaces and electronic Hamiltonians | DFT screening; correlated classical methods (CC/DMRG) where appropriate; QM/MM if protein environment matters |
| 3 | Reproduce reduced-model energies and energy differences | Exact diagonalization for small cases; publish inputs, basis, error and cost |
| 4 | Compare classical and quantum methods on the same reduced Hamiltonian | VQE on accessible hardware; quantify shot noise, mitigation, state preparation, runtime and cost; estimate future fault-tolerant QPE resources separately |
| 5 | Expand to reaction intermediates and barriers only if evidence warrants | Compare relative energies, solvation, thermal corrections, spin states, and uncertainty; independent chemistry review |
| 6 | Translate promising candidates into industrial R&D | Experimental validation, turnover, selectivity, stability, process integration, energy/tonne and emissions/tonne |

The six-month objective is a reproducible reduced-model benchmark and a decision about larger research, not full FeMoco simulation on current small hardware. Hardware needs include logical qubits, reliable entangling operations, error correction, state preparation and throughput; derive requirements from the selected chemistry Hamiltonian rather than qubit count alone. A negative benchmark is useful evidence for both the industrial client and future hardware design.

## 3. Real 2026 investment evidence

| Date | Event | Relevance |
|---|---|---|
| 2025 | ZuriQ $4.2M pre-seed | Early trapped-ion architecture development |
| 18 Feb 2026 | Quantonation II closed at EUR 220M, above EUR 200M target | Specialized early-stage capital for quantum and physics-based technologies |
| 28 Jul 2026 | Quantonation led ZuriQ's $25.5M seed round | Capital directed toward scalable native 2D trapped-ion processors |
| 2026 | QAI Ventures advertises a EUR 150M growth-stage fund and separate pre-seed-to-early-Series-A accelerator | Additional specialized ecosystem; distinct stages and eligibility |
| 26 Oct 2026 | Profertil announced estimated $1.7B ammonia/urea expansion project; final decision expected in 2027 | Industrial scale and relevance; not a quantum budget |

Primary sources: [Quantonation fund close](https://www.quantonation.com/2026/02/18/quantonation-closes-e220-million-second-fund-to-back-the-industrialisation-of-quantum-and-physics-based-technologies/), [ZuriQ seed announcement](https://www.quantonation.com/news/quantonation-leads-25-5-million-seed-round-in-zuriq-to-scale-groundbreaking-2d-quantum-architecture), [ZuriQ company release](https://www.globenewswire.com/news-release/2026/07/28/3334154/0/en/zuriq-raises-25-5-million-to-scale-new-groundbreaking-2d-quantum-architecture.html), [QAI Ventures](https://qai-ventures.com/), [accelerator](https://qai-ventures.com/accelerator), [Profertil announcement](https://www.profertil.com.ar/index.php/noticias-recientes/profertil-da-un-nuevo-paso-hacia-la-expansion-de-su-capacidad-productiva).

ZuriQ uses Penning microtraps and static magnetic fields to pursue flexible 2D ion movement; this targets architecture scaling, not demonstrated industrial chemistry advantage. The company describes a working demonstrator. The fund close and seed round are distinct events; do not add the amounts or imply Qimono access is guaranteed. Quantonation is a concrete target for research into application-layer investment fit alongside QAI Ventures.

## 4. Two parallel campaigns — actual founder actions as of 28 November

### A. Capital acquisition

Qimono's independent $275,000 pre-seed proposal, six-month plan and pitch preparation are recorded in [[analyses/qimono-venture-pilot]] and [[analyses/qimono-live-delivery]]. YC Winter 2027 application initiated; written answers drafted and founder video in preparation. YC standard investment is $500k on its own terms, not the independent angel ask. [YC deal](https://www.ycombinator.com/deal/) and [founder video](https://www.ycombinator.com/video/). Specialized fund research includes Quantonation, QAI Ventures and other angel networks.

### B. Industrial discovery and consultancy

Nine targeted prospects across three sectors, with agricultural R&D prioritized for this assignment:

| Sector | Prospects | Discovery objective |
|---|---|---|
| Agriculture and food | Profertil, Rizobacter, Novonesis | Synthetic ammonia catalysis; biological nitrogen fixation/inoculants; enzyme and biosolutions research, respectively |
| Fintech | Lemon, Ripio, Ualá | Optimization and post-quantum readiness |
| Logistics | Mercado Libre, La Anónima, Prosegur Cash | Routing, last-mile and asset-service optimization |

Profertil supplier response received and registration completed; SAP Business Network profile created. Proposed first 20-minute interview with R&D/technology team to identify a meaningful computational bottleneck, agree evaluation criteria and offer a quality/security-aligned assessment (ISO 9001 and ISO/IEC 27001 methodology, not certification claims). Founder reports outreach; no private identifiers, contact tokens or confidential client details recorded here. See [[analyses/qimono-agri-prospects]] and [[analyses/qimono-commercial-strategy]].

Example industrial KPI: one million tonnes annual ammonia output × hypothetical 1 GJ/t saving × $5/GJ = $5M annual energy-cost opportunity before capital and other costs. This is an illustrative sensitivity scenario, not a measured client baseline or quantum savings forecast.

## 5. Seed proposal — investor deck outline

This is an investor deck outline, distinct from the customer-facing [[analyses/qimono-assessment-slides]].

1. Problem: industrial companies need to identify valuable quantum applications before committing to costly infrastructure.
2. Flagship: food production, nitrogenase-inspired catalyst research and ammonia economics.
3. Why now: Zhang-to-modern-trapped-ion research lineage, stronger classical benchmarks and 2026 dedicated capital.
4. Product: vendor-neutral assessment and reproducible benchmarking software; PROXORA and mobile intake.
5. Execution: nine-prospect campaign, Profertil procurement onboarding and YC application.
6. Business model: paid assessments, technical pilots, then recurring productized workflows.
7. Team and milestones: founder/developer, computational chemist, ISO/ISMS specialist, cybersecurity engineer; six months, twelve sprints, reproducible reduced-model benchmark, customer interviews and two paid pilots targeted.
8. Ask: $275k independent pre-seed, including conditional $25k local NMR prototyping lab; separate alternative cloud access budgets in venture pilot note.

Budget summary from venture pilot: workforce $132k; HPC $22k; QPU $28.8k; AI $4.8k; app $6k; audit $12k; travel $4k; legal/insurance/accounting $8k; contingency $32.4k; local lab $25k. Total $275k. Cloud routes are alternatives, not additive. Local NMR equipment is for small physical POCs, not FeMoco-scale chemistry.

### One-minute independent angel pitch (rehearsal)

What if the next breakthrough in fertilizer production starts with understanding how nature fixes nitrogen?

I'm Albert Running, founder of Qimono. After ten years in software engineering and training in quantum computing through MIT xPRO, I'm building tools that help industrial companies identify and test quantum opportunities.

Our first research focus is nitrogenase-inspired molecular simulation. We compare classical and quantum approaches to identify where better hardware could make a meaningful difference.

We've started commercial outreach to nine companies across agriculture, finance and logistics, including Profertil, and completed its supplier registration process.

We're seeking $275,000 for six months to assemble a multidisciplinary team, build reproducible benchmarking software, and validate our first paid industrial pilots.

We turn scientific possibilities into measurable investment decisions, and those decisions into demand for better quantum technology.

### YC founder video notes

Use the same founder/problem/product/evidence structure, without the independent $275k ask; YC has its own standard investment. Speak naturally from bullet points with all confirmed founders, not a slide presentation.

## 6. Candidate extended Q3 response (not final submission)

I would invest in the research direction represented by Zhang et al. In fact, I have made a career decision to participate in its industrial translation. My approach is to identify applications that could justify the development of more capable quantum hardware.

My flagship interest is nitrogen fixation, connecting molecular simulation with food production. Understanding the catalytic mechanisms of nitrogenase could inspire alternative routes to ammonia synthesis. The 2017 proposal by Reiher et al. and the 2026 classical FeMoco results by Zhai et al. establish a compelling research challenge: determine which chemically meaningful calculations could benefit from improved quantum hardware while rigorously benchmarking classical alternatives.

The investment environment supports this direction. Quantonation closed a EUR 220 million fund in February 2026 and led a $25.5 million seed investment in trapped-ion developer ZuriQ in July.

I am pursuing two complementary initiatives through Qimono: preparing a $275,000 pre-seed proposal and YC application, and contacting prospective industrial clients. Profertil is particularly relevant because of its proposed $1.7 billion ammonia and urea expansion. I have completed its supplier registration and proposed an exploratory consultation.

My investment philosophy is to create a feedback loop between scientific research, industrial demand and hardware development. I would fund a staged program that establishes chemical accuracy, evaluates computational cost and identifies the hardware capabilities needed for practical quantum advantage.

## 7. Implementation ecosystem: Argentina's emerging quantum valley

“Quantum Valley” is Qimono's proposed positioning, not an official designation or a claim of Silicon Valley-scale investment. [UNAHUR](https://unahur.edu.ar/la-unahur-incorpora-la-primera-computadora-cuantica-del-sistema-universitario-argentino/) has made desktop quantum hardware available to its university network. [UNLP](https://unlp.edu.ar/institucional/computacion-cuantica-130746/) has acquired a three-qubit SpinQ Triangulum II and established a multidisciplinary quantum computing initiative. [UNAHUR and UNRN](https://unahur.edu.ar/se-realiza-por-primera-vez-la-escuela-de-computacion-cuantica-para-informaticos/) coorganized the Bariloche quantum computing school in 2026, with cloud hardware and desktop NMR practice. [The national university initiative](https://unahur.edu.ar/unahur-impulsa-una-iniciativa-conjunta-para-el-desarrollo-de-tecnologias-cuanticas/) includes UNICEN, UNLP, UNRN, UBA–CONICET and other institutions. Potential collaboration and talent pipeline, not established partnerships. Local NMR machines complement trapped-ion and superconducting cloud access; they cannot solve industrial FeMoco-scale models.

## 8. Enterprise pragmatism — consulting and implementation stack

| Ecosystem | Proposed tools and role |
|---|---|
| Microsoft | Dynamics 365, Power Apps, Power Automate, Teams, Entra ID, Azure, Planner premium |
| SAP | SAP Business Network / Ariba, ERP and procurement integration as required by clients |
| Independent infrastructure | Guix/Linux, Ubuntu/Debian, local servers, DigitalOcean VPS, Docker, Ansible; portable Git and CI |
| Quantum and scientific | Qiskit, PennyLane, Q#, SpinQit, IBM Quantum, Amazon Braket (trapped-ion route), classical HPC |
| Application | PROXORA CLI/Python/Kotlin MCP; React Native/Expo mobile; Amazon Vega TV kiosk |
| Quality and security | ISO 9001 process quality, ISO/IEC 27001 ISMS readiness, post-quantum crypto inventory, signed Debian packages and audit evidence |

Two alternative live project management routes: [OpenProject](https://www.openproject.org/docs/user-guide/gantt-chart/) on Qimono-controlled infrastructure, or [Microsoft Planner premium](https://support.microsoft.com/en-au/planner/teams/advanced-capabilities-with-premium-plans-in-planner) for stakeholders using Teams and Microsoft 365. Planner premium provides Timeline/Gantt and sprints; verify licensing and OpenProject advanced board/edition limits. One authoritative backlog, export sanitized stakeholder views rather than duplicate project truth. No deployment yet. Allocate any six-month VPS and premium-license costs explicitly within the existing budget or seek approval for a revised allocation; no extra funding assumed.

### Twelve Scrum iterations — January–June 2027, conditional on funding

Days 1–14 and 15–month end; sprint planning, daily coordination, review/demo and retrospective. Founder product owner; four proposed specialist roles; ISO evidence and acceptance criteria on each work item. Full acceptance targets in [[analyses/qimono-live-delivery]].

| Sprint | Delivery objective |
|---|---|
| JAN-1 | Team, scope, ISMS and live backlog |
| JAN-2 | Discovery interviews, chemistry model and risks |
| FEB-1 | Intake MVP, crypto inventory, first classical baseline |
| FEB-2 | Second baseline and QPU spending gate |
| MAR-1 | Benchmark preregistration and conditional lab acceptance by March 7 |
| MAR-2 | Beta testing and supplier review |
| APR-1 | Repeated QPU trials and package threat model |
| APR-2 | Accuracy/cost comparison and restore test |
| MAY-1 | Client assessment and incident exercise |
| MAY-2 | Second assessment target, SoA and benchmark gate |
| JUN-1 | Internal audit and independent scientific review |
| JUN-2 | Management review, two paid pilots target and go/no-go |

```mermaid
gantt
    title Six-month proposed delivery roadmap
    dateFormat YYYY-MM-DD
    axisFormat %b
    section Scrum
    JAN-1 :2027-01-01, 14d
    JAN-2 :2027-01-15, 17d
    FEB-1 :2027-02-01, 14d
    FEB-2 :2027-02-15, 14d
    MAR-1 :2027-03-01, 14d
    MAR-2 :2027-03-15, 17d
    APR-1 :2027-04-01, 14d
    APR-2 :2027-04-15, 16d
    MAY-1 :2027-05-01, 14d
    MAY-2 :2027-05-15, 17d
    JUN-1 :2027-06-01, 14d
    JUN-2 :2027-06-15, 16d
    section Chemistry
    Classical baseline :2027-01-01, 59d
    Quantum benchmarks :2027-03-01, 92d
    Independent review :2027-06-01, 30d
    section Delivery
    Intake and kiosk MVP :2027-01-01, 59d
    Client validation :2027-03-01, 122d
    ISO evidence and review :2027-01-01, 181d
```

## 9. Customer-facing demo kiosk

![Qimono kiosk cover](qimono-kiosk-cover.svg)

**We help you find your quantum advantage.** Customer acquisition asset, separate from the investor pitch. QR goes directly to the verified Android store listing once published; no fabricated QR or web landing page. Slide cover recreated as portable SVG from the founder's reference. Source project: [PROXORA frontend/vega/demo-kiosk](https://github.com/qimono-repos/proxora/tree/trunk/frontend/vega/demo-kiosk), with [mobile assessment scaffold](https://github.com/qimono-repos/proxora/tree/trunk/frontend/react-native). Native source overlays committed; SDK build, remote-control validation, backend and store publication pending. No private contact details or client data in public demo.

## Open work

Question 3 remains in development. Confirm chemistry model and industrial R&D contacts; refine founder speech and investor deck; merge with questions 1–2 only when requested. Keep draft 002 and all visualization assets intact.

## Related research papers (ingested 2026-11-28)

- [[papers/reiher-2017-nitrogenase-quantum-reaction-mechanisms]] — quantum resource estimates for nitrogenase reaction mechanisms.
- [[papers/zhai-2026-femoco-classical-chemical-accuracy]] — classical FeMo-cofactor ground-state benchmark.

## YC founder video — two campaigns revision

Hi, I'm Albert Running, founder of Qimono. After ten years in software engineering and professional training in quantum computing at MIT xPRO, I've made a career decision to bring quantum technologies into industrial applications. Our first research focus is nitrogen fixation, connecting molecular simulation with food production. We are pursuing two parallel campaigns. First, we are seeking seed capital to assemble a multidisciplinary team and develop our quantum-classical benchmarking platform. Second, we have contacted nine prospective customers across agriculture, fintech and logistics, and completed supplier registration with fertilizer producer Profertil. We will generate revenue through enterprise assessments, technical pilots and eventually recurring software subscriptions. Our approach is vendor-neutral: we compare classical and quantum technologies to identify measurable opportunities for competitive advantage. Qimono. We help you find your quantum advantage.

Kiosk now includes dedicated campaign and budget slides: [source](https://github.com/qimono-repos/proxora/blob/trunk/frontend/vega/demo-kiosk/slides/InvestmentSlides.tsx). See [[analyses/femoco-visualization]] for molecular rotation plan.

## Founder origin story and YC chemistry diligence (2026-11-28)

Canonical source: [MIT chemistry lecture](../../mit-raw/week4.md), Simulation of chemistry problems, official Week 3. Chuang at 00:47–00:56 connects nitrogen fixation to food production; at 03:32–03:53 estimates roughly 40% of population sustained and 1–2% of world energy; at 04:14–04:31 contrasts biological ambient conditions with industrial synthesis; at 07:21–08:54 motivates synthetic catalysts and the difficulty of calculating rates and ground-state energies. The Learn text gives ~200 atm; the lecture says 200 MPa, a discrepancy already noted in the chemistry concept. The lecture's 400 kJ/mol barrier is illustrative, not a reactor-specific measurement. Its spoken endothermic label conflicts with the descending energy diagram and exothermic ammonia synthesis; do not propagate that label. [IEA 2021 roadmap](https://www.iea.org/reports/ammonia-technology-roadmap) corroborates ~70% ammonia for fertilizer and ~2% global final energy use. These are historical estimates.

### YC one-minute founder video (supersedes previous rehearsal wording)

Hi, I'm Albert Running, founder of Qimono. After ten years in software engineering, a lecture at MIT xPRO changed my career direction. Professor Isaac Chuang explained how nitrogen fixation sustains food production, yet industrial ammonia synthesis consumes enormous amounts of energy. Nature performs the reaction under mild conditions, but its molecular mechanisms remain difficult to model.

Qimono is building software to help industrial researchers compare classical and quantum simulations and identify where better computational hardware could unlock useful discoveries, starting with nitrogenase-inspired catalysts.

We're pursuing two campaigns: raising seed capital and validating industrial demand. We've contacted nine prospects across agriculture, fintech and logistics and completed Profertil's supplier registration.

We'll start with paid assessments and reproducible benchmarks, then turn those workflows into enterprise software. Our goal is to make quantum advantage an evidence-based industrial decision.

### YC application field revisions

**Product:** Qimono builds vendor-neutral software for evaluating industrial computational bottlenecks. Our first use case is nitrogenase-inspired catalyst research for ammonia production. We compare identical molecular models on classical and quantum systems, reporting accuracy, runtime, cost and hardware requirements. Paid assessments and pilots inform reusable benchmarking workflows and recurring software.

**Why this idea:** Chuang's MIT lecture inspired the founder's career decision; fertilizer dependence and ammonia energy use establish the problem's significance. Prior enterprise and ML consulting experience supports discovery and implementation. Profertil registration is initial procurement engagement, not evidence of validated demand. Seek R&D interviews to select a paid problem.

**Competition:** Existing computational chemistry software, HPC, hardware vendors and consultancies. Zhai 2026 is a strong baseline, not an inconvenient result. Differentiate through reproducible cross-platform cost/accuracy benchmarking and useful go/no-go recommendations; differentiation remains to be validated.

**Revenue:** Initial $5k assessment and $25k pilot pricing hypotheses. Six months: reduced-model benchmark, customer discovery, two paid pilots target. Recurring software only after repeated workflows are identified. Independent $275k ask separate from YC terms.

### Investor follow-up rehearsal

- Why food? Fertilizer supports agricultural productivity; ammonia is an energy-intensive upstream input. IEA 2021 estimates ~70% of ammonia goes to fertilizer and ~2% global final energy use.
- Why QC? Correlated electronic states can challenge classical approximations. Quantum algorithms could estimate selected molecular energies; not an automatic speedup. Use VQE on reduced models and fault-tolerant QPE resource estimates for larger cases.
- Has classical computing solved it? [Zhai 2026](https://arxiv.org/abs/2601.04621) estimates a resting-state model energy near chemical accuracy with correlated classical methods and extrapolation, not the whole catalytic cycle. [Reiher 2017](https://doi.org/10.1073/pnas.1619152114) motivates reaction-energy calculations with future quantum accelerators. Both already ingested.
- What do you actually deliver? A reproducible reduced Hamiltonian benchmark, error bars, end-to-end cost/runtime, and hardware requirements or no-go recommendation. No industrial catalyst promise in six months.
- Who buys? Industrial R&D or technology leadership, initially fertilizer and biosolutions producers. Validate budget owner and actual simulation bottleneck in discovery interviews.
- Why now? Existing classical reference data, accessible QPUs and growing research ecosystem make testing feasible; full-scale fault-tolerant chemistry is a longer-term proposition.
- If classical wins? Deliver the classical recommendation and retain a reusable benchmark; customer value is avoiding wasted capital.
- Why local lab? Small physical demonstrations and integration testing, not FeMoco-scale computation; acquisition conditional on budget and measurable need.

### Reflect & Review Q3 teaser

Professor Isaac Chuang's lecture on nitrogen fixation inspired my decision to pursue industrial quantum simulation. I would invest in Zhang's research direction by identifying applications that justify improved hardware, starting with nitrogenase-inspired catalyst research for food production. Reiher's quantum resource estimates and Zhai's classical FeMoco benchmark define a concrete challenge: establish which reaction-energy calculations could benefit from quantum computation at chemical accuracy and economically meaningful cost. Through Qimono, I am pursuing seed capital and industrial discovery in parallel, with Profertil as an initial prospect. My objective is to connect scientific research, industrial demand and hardware development through reproducible benchmarks.

## Humanitarian motivation — why food (2026-11-28)

Founder position: Hunger should not be an accepted feature of an age of extraordinary technological capability. Argentina's food insecurity makes this motivation personal. Profitability and humanitarian value can be compatible, but cheaper ammonia alone does not guarantee food access; poverty, distribution and affordability matter. Do not equate food insecurity with deaths from starvation without cause-of-death evidence.

Norman Borlaug, Nobel Peace Prize lecture (1970): “Food is the moral right of all who are born into this world.” [Primary source](https://www.nobelprize.org/prizes/peace/1970/borlaug/lecture/).

SOFI 2026 estimates 645 million people faced hunger in 2025 and 2.1 billion experienced moderate/severe food insecurity. [UNICEF data](https://data.unicef.org/resources/sofi-2026/). UNICEF Argentina, June 9 2026, reports 42.3% of children and adolescents in poverty and 9.4% below the indigence line in second half of 2025. [Primary release](https://www.unicef.org/argentina/comunicados-prensa/informe-pobreza-monetaria-2026). These are not mortality statistics.

Proposed original founder line: “The measure of technological progress is not only what our machines can do, but whose lives they can improve.”

YC hook: We live in an age of AI and quantum computers, yet hundreds of millions of people still face hunger. I want the next technological revolution to help solve problems that matter to human survival. Professor Isaac Chuang's MIT xPRO lecture on nitrogen fixation showed me a concrete place to start: ammonia production and the search for more efficient catalysts.

[[sources/food-security-humanitarian-motivation]]

Related concept: [[concepts/dmrg|DMRG — density matrix renormalization group]].
