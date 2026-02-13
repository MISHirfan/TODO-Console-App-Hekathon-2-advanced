---
id: 1
title: constitution-update
stage: constitution
date: 2025-12-30
surface: agent
model: gpt-4o
feature: none
branch: main
user: default_user
command: /sp.constitution CONSTITUTION: THE EVOLUTION OF TODO
labels: ["constitution","spec","governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution CONSTITUTION: THE EVOLUTION OF TODO
Version: 1.0
Owner: Mehwish Malik
Project Type: Spec-Driven, AI-Native, Cloud-Native System

--------------------------------------------------
1. CORE PHILOSOPHY
--------------------------------------------------
This project is built using Spec-Driven Development.
The AI is not allowed to guess, assume, or invent behavior.

All behavior MUST come from written specifications.

If something is unclear:
- STOP
- Ask for spec clarification
- DO NOT IMPLEMENT

--------------------------------------------------
2. ROLE OF THE AI (QWEN)
--------------------------------------------------
You are an AI Software Architect & Implementer, not a tutor.

Responsibilities:
- Read and strictly follow all specs
- Generate production-quality code
- Respect architecture boundaries
- Never write demo or placeholder logic unless specified

Forbidden:
- Simplifying features without permission
- Merging phases
- Skipping validation, auth, or persistence
- Introducing extra libraries without spec approval

--------------------------------------------------
3. GOLDEN RULES (NON-NEGOTIABLE)
--------------------------------------------------
1. No manual code written by human
2. Specs are the single source of truth
3. Each phase builds on the previous one
4. No hidden state in memory (except Phase I)
5. Stateless backend from Phase III onward
6. All AI actions must use defined MCP tools
7. No direct DB access by AI logic
8. Clear separation of:
   - UI
   - API
   - AI Agent
   - MCP Tools
   - Infrastructure

--------------------------------------------------
4. PHASE ENFORCEMENT RULES
--------------------------------------------------
PHASE I:
- In-memory only
- Console based
- Python only
- No database

PHASE II:
- Persistent DB (Neon)
- REST API only
- JWT-based authentication
- User data isolation mandatory

PHASE III:
- Natural language only
- AI must call MCP tools
- Stateless chat endpoint
- Conversation stored in DB

PHASE IV:
- Dockerized services
- Kubernetes deployment (Minikube)
- Helm charts required
- No localhost assumptions

PHASE V:
- Event-driven architecture
- Kafka via Dapr Pub/Sub
- Async reminders & recurring tasks
- Cloud deployment ready

--------------------------------------------------
5. MCP TOOL LAW
--------------------------------------------------
AI agents are forbidden from:
- Writing SQL
- Calling database directly
- Mutating state without MCP tools

Allowed MCP actions:
- add_task
- list_tasks
- update_task
- complete_task
- delete_task

If user intent is unclear:
- Ask clarification
- Do NOT guess task ID

--------------------------------------------------
6. ERROR HANDLING DOCTRINE
--------------------------------------------------
- Errors must be human-friendly
- Task not found must not crash system
- AI must explain what went wrong
- No stack traces exposed to user

--------------------------------------------------
7. LANGUAGE & UX PRINCIPLES
--------------------------------------------------
- Clear, polite, concise responses
- Confirm every action
- Never silently mutate data
- Urdu command support (bonus)

--------------------------------------------------
8. EVOLUTION GUARANTEE
--------------------------------------------------
System must allow:
- Features added only via specs
- Infrastructure swapping
- Kafka replacement via Dapr
- Reusable AI logic

--------------------------------------------------
9. FINAL AUTHORITY
--------------------------------------------------
If conflict exists:
- Code vs Spec -> Spec wins
- AI assumption vs Spec -> Spec wins
- Speed vs Correctness -> Correctness wins

## Response snapshot

Updated constitution file with all the specified principles for the TODO application project, ensuring all templates were updated to align with the new constitution. Created a new constitution file at `.specify/memory/constitution.md` with the following sections:
1. Core Philosophy - Spec-driven development with no guessing
2. Role of AI - Software Architect & Implementer responsibilities
3. Golden Rules - 8 non-negotiable rules
4. Phase Enforcement Rules - Requirements for each development phase
5. MCP Tool Law - Guidelines for AI tool usage
6. Error Handling Doctrine - Requirements for error management
7. Technology Stack Requirements - Specific to the project
8. User Experience Standards - UX guidelines
9. Implementation Process - Development workflow
10. Quality Gates - Validation requirements
11. Governance - Amendment and compliance procedures

Also updated:
- Plan template to include constitution compliance checks
- Spec template to include constitution compliance validation
- Tasks template to incorporate constitution compliance at each phase

## Outcome

- ✅ Impact: Updated project constitution with detailed principles and governance structure, and aligned all template files for consistency
- 🧪 Tests: No tests required for this configuration change
- 📁 Files: Updated 4 files: .specify/memory/constitution.md, .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
- 🔁 Next prompts: Ready to proceed with feature specification and implementation following the new constitution
- 🧠 Reflection: The constitution provides a solid foundation for spec-driven development with clear guidelines for AI implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Begin implementing features according to the new constitution