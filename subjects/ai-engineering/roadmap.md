# AI engineering with Claude: roadmap
> Baseline frozen 2026-12-09 (5 phases, 42 topics, one exam per phase), checked against all five official exam guides. The current path is the topic files.

Topic ids are `ai-engineering/<id>`. "Guide" = the exam guide's domain (weight), from
`reference/exam-guides/`. "Course" = the Partner Academy prep module. Hours are rough
estimates for Krzysztof starting from zero, practice included.

## Baseline (frozen 2026-12-09, do not edit)

### Phase 1: Claude power user + Python → Associate, Wed 27 Jan 2027
2026-12-10 → 2027-01-26 (7 weeks; 21 Dec – 3 Jan light). ~25 h Associate + ~15 h Python.
Course: *Claude Certified Associate – Foundations Prep Course* (8 lessons, ~6.5 h);
*AI Fluency: Framework & Foundations*.
The exam is about the claude.ai apps: chat, Projects, Artifacts, model and effort
selector, research, code-executed analysis, file uploads, Skills, connectors (Drive,
Gmail, Calendar), memory and incognito chats. It tests judgment, not published figures
(no pricing or context-window sizes).

| # | Topic id | What | Guide (CCAO-F) |
|---|---|---|---|
| 1 | `ai-fluency` | The 4Ds: Delegation, Description, Discernment, Diligence; they underpin every domain | all |
| 2 | `capabilities-and-models` | Which capability for which task (chat, Projects, Artifacts, research, code-executed analysis, Skills, connectors, memory); model tier and effort choice; context and memory across long or multi-session work | D3 Capability, Model and Context Selection (15%) |
| 3 | `prompting` | Prompt construction (role, context, task, format, missing context), decomposition and staged work, diagnosing a weak prompt; iterate vs restart | D1 Task Definition and Prompting (15%) |
| 4 | `output-evaluation` | Fitness for purpose; hallucinated citations and specifics, verification; review depth by stakes; adapting format (artifact, structured data, exact computation via code) | D2 Output Evaluation and Quality Control (20%) |
| 5 | `workflow-design` | End-to-end deliverables (research → analysis → plan); delegation by reversibility and stakes, over-delegation; repeatable workflows and handoff; explaining capability to non-experts | D4 Workflow Design and Integration (18%) |
| 6 | `configuration-knowledge` | Project config (instructions vs knowledge vs Skill), connectors vs uploads, persistent instructions, diagnosing degraded configs layer by layer | D5 Configuration and Knowledge Management (15%) |
| 7 | `responsible-use` | Use-case appropriateness and Usage Policy; data classification, redaction, de-identification, memory and incognito; policy gap vs training gap | D6 Responsible Use, Data Protection, Governance (17%) |
| 8 | `ccao-readiness` | Hands-on checklist (a Project with instructions, knowledge and a Skill; a connector; memory review); the guide's sample questions; mocks; weak spots | all |
| 9 | `python-for-java-devs` | Parallel track in Block B, ~30 min, from 2026-12-10: uv and venvs, syntax and idioms vs Java, typing, dataclasses, exceptions, async, httpx, pytest, JSON | prerequisite for Phase 2 |

### Phase 2: Building with Claude → Developer – Foundations, Wed 21 Apr 2027
2027-01-28 → 2027-04-20 (12 weeks). ~70 h.
Courses: *Claude Certified Developer – Foundations Prep Course* (5 modules, ~13 h);
*Building with the Claude API*; *Introduction to Model Context Protocol* (Python);
*Claude Code in Action*.

| # | Topic id | What | Guide (CCDV-F) |
|---|---|---|---|
| 10 | `messages-api` | Message structure, system vs user, streaming and terminal events, stop reasons, vision, extended thinking, Files API, realtime vs batch | D2 Applications and Integration (20%) |
| 11 | `models-cost-caching` | Tokens, context windows, sampling and non-determinism, adaptive thinking and effort; model tiers and release planning; prompt-cache breakpoints (single, layered, rolling), batch, token budgets, cost diagnosis | D5 Model Selection and Optimization (12%) |
| 12 | `prompt-context-engineering` | Long-session context (compaction, pruning, subagent isolation, fresh session); prompt revision driven by regression evals; few-shot; input sanitization; structured output and defensive parsing; grounding with citations and "not found"; full context vs retrieval | D6 Prompt and Context Engineering (15%) |
| 13 | `tool-use` | Tool schema and description, response shaping, error handling, execution side, approval patterns, assembling a tool set | D8 Tools and MCP (10%) |
| 14 | `mcp` | MCP servers and clients in Python: resources, tools, prompts, stdio vs HTTP transport, auth; choosing built-in tools vs custom tools vs Skills vs MCP | D8 Tools and MCP |
| 15 | `agent-sdk` | Workflow vs agent; orchestrator/subagent decomposition; self-hosted harness vs Managed Agents; Agent SDK definitions, custom loops, hooks for deterministic actions; diagnosing agent patterns (loop termination, isolation, memory, context) | D1 Agents and Workflows (17%) |
| 16 | `claude-code` | CLI/desktop/IDE/web; sessions; CLAUDE.md hierarchy and precedence; settings.json; permission modes; headless mode; Skills, plugins, Rules files, hooks, subagents, slash commands, packaging | D3 Claude Code (8%) |
| 17 | `evals-debugging` | Golden sets, regression tests, behavioral checks, LLM-as-judge calibrated against human labels, metrics; failure modes (hallucination, refusal, under-acting, context loss, format drift) and integration vs model origin | D4 Eval, Testing and Debugging (10%) |
| 18 | `security-safety` | Prompt injection and jailbreaks with untrusted content, layered mitigations; guardrails and hooks as deterministic enforcement, least privilege; API keys (server-side proxy, workspace vs admin keys, environments, rotation) | D7 Security and Safety (8%) |
| 19 | `integration-sdlc` | What crosses the app boundary; config artifacts (CLAUDE.md, settings.json, model pinning, prompt versioning, plugin deps, CI); retries and fallbacks by error class (rate limit, overloaded, invalid request, timeout); API vs cloud platforms | D2 Applications and Integration |
| 20 | `project-1-build` | Project 1 v1: a tool-using agent with custom tools or an MCP server, structured output, prompt caching, a golden-set eval, deterministic guardrails (the guide's build list) | capstone |
| 21 | `ccdv-f-readiness` | Sample questions, mocks, weak spots | all |

### Phase 3: Agent architecture → Architect – Foundations, Wed 26 May 2027
2027-04-22 → 2027-05-25 (5 weeks). ~30 h. Mostly Phase 2 material, seen as design.
Courses: *Building with the Claude API*, *Claude Code in Action*, *AI Fluency* (all
listed as prep). The exam draws 4 of 6 fixed scenarios: customer-support agent, code
generation with Claude Code, multi-agent research system, developer-productivity agent,
Claude Code in CI/CD, structured data extraction. Drills are built around these six.
Out of scope for this exam (per the guide): vision, streaming implementation, caching
details, token counting, rate limits and pricing, auth details, cloud-provider config,
computer use, embeddings/vector DBs.

| # | Topic id | What | Guide (CCAR-F) |
|---|---|---|---|
| 22 | `agentic-architecture` | Agent loop lifecycle (stop_reason), coordinator/subagent, context passing and spawning, enforcement and handoff, Agent SDK hooks, task decomposition, session state, resume, fork | D1 Agentic Architecture and Orchestration (27%) |
| 23 | `tool-and-mcp-design` | Tool interfaces and boundaries, structured MCP errors, distributing tools across agents, tool choice, MCP in Claude Code, built-in tools (Read, Write, Edit, Bash, Grep, Glob) | D2 Tool Design and MCP Integration (18%) |
| 24 | `claude-code-team` | CLAUDE.md hierarchy and modular organization, slash commands and Skills, path-specific rules, plan mode vs direct execution, iterative refinement, CI/CD integration | D3 Claude Code Configuration and Workflows (20%) |
| 25 | `structured-output-review` | Explicit criteria to cut false positives, few-shot, tool use + JSON schema output, validation/retry/feedback loops, batch strategies, multi-instance and multi-pass review | D4 Prompt Engineering and Structured Output (20%) |
| 26 | `context-reliability` | Preserving facts across long conversations, escalation and ambiguity, error propagation in multi-agent systems, large-codebase exploration, human review and confidence calibration, provenance in multi-source synthesis | D5 Context Management and Reliability (15%) |
| 27 | `ccar-f-exercises` | The guide's 4 exercises: multi-tool agent with escalation; Claude Code team workflow config; structured extraction pipeline; multi-agent research pipeline (design and debug) | all |
| 28 | `ccar-f-readiness` | Sample questions per scenario, mocks, weak spots | all |

### Phase 4: Running Claude in production → Developer – Professional, Wed 18 Aug 2027
2027-05-27 → 2027-08-17 (12 weeks, summer). ~60 h. Project 1 runs for real throughout.
Course: *Claude Certified Developer – Professional Prep Courses* (one module per domain).
The guide expects operating at least one tool-using agent in production with distributed
tracing and cost telemetry, SLIs and SLOs, a release-gating eval suite, layered
guardrails, and incident response with postmortems. Project 1 gets all of these.

| # | Topic id | What | Guide (CCDV-P) |
|---|---|---|---|
| 29 | `project-1-production` | Run Project 1 daily: tracing, cost telemetry, SLIs/SLOs, release-gating evals, postmortems | all (evidence) |
| 30 | `orchestration-durable` | Multi-agent orchestration, durable execution and state, architecture at scale, context and memory policies for long-running agents | D1 Advanced Agent Architecture and Orchestration (17%) |
| 31 | `reliability-retrieval` | Reliability engineering, fallbacks and backpressure, throughput, production MCP change management, retrieval and grounding at scale | D2 Production Integration, Reliability, Knowledge Grounding (20%) |
| 32 | `observability-incidents` | Telemetry, monitoring and alerting, trace analysis; diagnosing multi-agent and non-deterministic failures; incident response and learning loops | D3 Observability (12%) + D4 Debugging and Incident Response (10%) |
| 33 | `eval-engineering` | Eval system design, LLM-as-judge engineering and calibration, online quality measurement | D5 Evaluation Engineering and QA (12%) |
| 34 | `cost-latency-scale` | Fleet-level cost and latency modeling and optimization | D6 Cost and Latency at Scale (8%) |
| 35 | `runtime-guardrails` | Runtime guardrail systems, red-teaming tool-using agents, identity, secrets and audit at scale | D7 Runtime Guardrails and Production Security (11%) |
| 36 | `agent-fleet-ops` | Parallel coding agents, verification and AI code review, unattended and event-driven agents, org-wide coding-agent config | D8 Agent Fleet Operations for Software Delivery (10%) |
| 37 | `ccdv-p-readiness` | Sample questions, mocks, weak spots | all |

### Phase 5: Solution architecture → Architect – Professional, Wed 22 Sep 2027
2027-08-19 → 2027-09-21 (5 weeks). ~35 h.
Course: *Claude Certified Architect – Professional Prep Course* (5 modules, ~12 h).
Items present artifacts written by others (architecture diagrams, configs, logs, traces,
eval results, code) and expect reasoning from them: drills use `artifact review` cards.

| # | Topic id | What | Guide (CCAR-P) |
|---|---|---|---|
| 38 | `solution-design` | Delegating between Claude and humans, end-to-end architecture evaluation, pattern choice, orchestrator decomposition, value-based decisions, deployment surface and runtime; model tier, prompting technique, context economics, cache breakpoints, effort | D1 Solution Design (18%) + D2 Models, Prompting, Context (13%) |
| 39 | `enterprise-integration` | Least-privilege tools, authN/authZ posture, binding performance constraint, instrumentation gaps, retrieval architecture, connection mechanism, progressive discovery vs monolithic context, reliability controls; API vs Bedrock vs Vertex AI vs Foundry | D3 Integration (21%) |
| 40 | `evaluation-optimization` | Eval coverage gaps, evals from business processes, LLM-as-judge bias, experimental design, root cause from logs and traces, cost and latency, model version migration | D4 Evaluation, Testing, Optimization (17%) |
| 41 | `governance-stakeholders` | Guardrail placement, injection surface, risk ranking, human-in-the-loop gates, compliance controls, bias; unsupportable SLA commitments, ADRs, handoff completeness; packaging Claude Code workflows, accountability for AI-generated code | D5 Governance (16%) + D6 Stakeholders (7%) + D7 Enablement (8%) |
| 42 | `ccar-p-readiness` | Sample questions, artifact-review drills, mocks | all |

## Project 1 (decide the use case in Phase 2)
One real agent that Krzysztof uses every day, so it runs long enough to teach operations.
Candidate: an agent for this repo (notes reviewer and/or drill coach on top of `cu`),
close to the guide's "developer productivity" scenario.
- v1 (Phase 2): custom tools or an MCP server, structured output, prompt caching, a
  golden-set eval, deterministic guardrails.
- Production (Phase 4): distributed tracing, cost telemetry, SLIs/SLOs, release-gating
  evals, layered guardrails, incident and postmortem practice.

## How each phase runs
- New topic: understand how it works underneath first (course module + explanation),
  then predictions, then drills.
- Drill kinds that mirror the exams: `recall`; scenario cards ("which approach, and why",
  kind `design`); hands-on `build` from Phase 2; `artifact review` cards (kind `fix`) in
  Phases 4–5.
- Each phase ends with a readiness topic: the guide's Section 7 sample questions,
  mocks, weak-spot fixes. Go/no-go two weeks before the exam.
- Rescheduling: online exams up to 1 h before, test centers 48 h before. Retake waits:
  14 days after a first fail, then 30, then 90.

## Changes
- (none yet)
