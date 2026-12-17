# AI Integration, Model, and Agent Governance

**Status:** Active  
**Authority:** Project owner and designated operators  
**Scope:** All AzerothCore realms, modules, tools, launchers, control-plane services, Playerbots integrations, NPC systems, and future AI-assisted modifications

## Purpose

This policy establishes the architectural and operational boundary for integrating artificial intelligence into the AzerothCore system.

The system may use AI for dialogue, roleplay, planning, recommendations, content generation, intent interpretation, testing, diagnostics, and other explicitly authorized capabilities. AI does not become an implicit authority over deterministic gameplay, infrastructure, databases, security, or governance.

Ollama and `mod-ollama-chat` are initial implementations, not permanent architectural dependencies.

## Governing principles

### 1. Human authority

The project owner retains final authority over:

- realm creation, promotion, modification, and deletion;
- server and database lifecycle operations;
- gameplay policy;
- model selection;
- capability approval;
- data retention;
- external network access;
- acceptance or rejection of AI-generated actions.

An AI-generated statement, plan, command, or intent is not authorization by itself.

### 2. Deterministic gameplay remains authoritative

Core AzerothCore logic, validated module logic, database constraints, and explicit server configuration remain authoritative.

AI may supplement gameplay but must not silently replace deterministic systems responsible for:

- combat resolution;
- loot generation;
- character state;
- authentication;
- permissions;
- economy integrity;
- database migrations;
- realm compatibility;
- security controls.

Playerbots combat and dungeon behavior remains governed by Playerbots code. An LLM may provide dialogue, personality, memory, or recommendations without becoming the combat authority.

### 3. Provider-neutral integration

Mods must not be permanently coupled to one model vendor or runtime.

AI-capable modules should use a governed adapter boundary supporting interchangeable providers such as:

- local Ollama;
- a future private blAIne AI service;
- another explicitly approved local inference runtime;
- an external provider only when separately authorized.

Ollama is the first reference adapter. It is not the system architecture.

### 4. Local-first and private-by-default

AI processing must remain local unless the project owner explicitly authorizes an external service.

Without explicit authorization:

- prompts must not leave the controlled environment;
- chat, character, account, database, and operational data must not be transmitted externally;
- telemetry must remain disabled;
- external model APIs must remain unconfigured;
- secrets must never be included in prompts or logs.

### 5. Explicit capability manifests

Every AI-enabled module or service must declare what it may:

- read;
- remember;
- generate;
- recommend;
- request;
- modify;
- execute.

Capabilities not explicitly granted are prohibited.

Dialogue-only integrations are read/generate systems. They do not gain database, GM-command, filesystem, process-control, or realm-control authority merely because they can interpret natural language.

### 6. Action validation boundary

AI output must be treated as untrusted proposed intent until validated.

Any AI-requested action affecting gameplay or infrastructure must pass through deterministic validation that checks:

- actor identity and authorization;
- realm and character scope;
- allowed action type;
- parameter bounds;
- current state;
- compatibility;
- rate limits;
- rollback requirements;
- audit requirements.

AI must never directly:

- execute arbitrary shell commands;
- write directly to AzerothCore databases;
- issue unrestricted GM commands;
- modify Compose files;
- start or stop realms;
- alter authentication;
- install modules;
- overwrite client assets.

Those actions require an approved deterministic interface and explicit capability.

### 7. Realm and character isolation

AI state is realm-local by default.

Character memory is character-local by default. Party, guild, account, or cross-realm memory requires an explicit policy and compatibility decision.

No AI module may create undeclared live synchronization between realms.

Worgoblin, ARAC, Faction Free, Vanilla, Ultimate, and future realms must retain independent AI capability declarations.

### 8. Model and prompt provenance

Every deployed AI configuration must identify:

- provider;
- model name;
- model version or digest when available;
- quantization;
- context limit;
- prompt-template version;
- module version;
- configuration version;
- source and license;
- date approved;
- realms where approved.

Changing the model or material prompt behavior is a governed version change, not an invisible implementation detail.

### 9. Auditability

AI-enabled actions and material dialogue events should be auditable at a level appropriate to their risk.

High-risk records must include:

- timestamp;
- realm;
- originating module;
- player, bot, character, or NPC identifier;
- provider and model identity;
- prompt-template version;
- requested capability;
- generated result or action proposal;
- validator decision;
- execution result;
- failure or fallback condition.

Secrets and unnecessarily sensitive content must be excluded or redacted.

### 10. Fail-safe operation

AI availability must not be required for core realm operation unless a realm is explicitly designed and approved around that dependency.

When the AI provider is unavailable, overloaded, invalid, or times out:

- gameplay must continue;
- Playerbots combat must continue using deterministic behavior;
- dialogue must fall back to scripted behavior, silence, or another declared fallback;
- requests must fail closed rather than gain additional authority;
- the worldserver must not wait indefinitely.

### 11. Resource governance

Each deployment must have explicit limits for:

- model memory;
- total system memory;
- context size;
- concurrent requests;
- request queue depth;
- timeout;
- response length;
- generation frequency;
- log growth;
- CPU or GPU utilization.

On the Steam Deck, AI testing must normally use one active realm and a small local model. `llama3.2:1b` is the initial reference model for Ollama Chat testing, not a permanent mandate.

Resource exhaustion must not be allowed to destabilize databases, authserver, worldserver, the desktop session, or realm-control services.

### 12. Security and prompt-injection resistance

Player chat, addon messages, NPC text, imported data, and model output are untrusted inputs.

Natural-language content must not be able to:

- expand its own capabilities;
- override governance;
- expose secrets;
- bypass permission checks;
- invoke tools outside its manifest;
- change system prompts or policies;
- cross realm boundaries;
- cause arbitrary code execution.

Deterministic authorization must occur outside the model.

### 13. Licensing and provenance

AI modules, models, datasets, prompt packs, and generated assets must comply with project provenance and licensing policy.

Before deployment, preserve:

- upstream repository;
- pinned commit or release;
- license;
- model source;
- model license;
- offline recovery artifact where practical;
- integration notes;
- compatibility findings.

### 14. AI-mod integration contract

Future AI-enabled mods should depend on a shared AI adapter contract rather than implementing provider calls independently.

The contract should provide:

- provider health;
- model identity;
- bounded generation requests;
- cancellation and timeout;
- structured response support;
- capability identity;
- realm and actor context;
- audit hooks;
- deterministic fallback;
- resource accounting.

This permits a future private blAIne AI implementation to replace Ollama without rewriting every mod.

## Capability risk classes

### Class A — Dialogue only

May generate non-authoritative dialogue or roleplay. No state mutation.

Examples:

- Playerbot conversation;
- NPC ambient chatter;
- personality and memory summaries.

### Class B — Advisory

May analyze state and recommend actions. Execution requires the player or operator.

Examples:

- dungeon strategy suggestions;
- build recommendations;
- diagnostics;
- proposed configuration changes.

### Class C — Validated gameplay actions

May request predefined gameplay actions through deterministic validation.

Examples:

- selecting an approved bot strategy;
- requesting a permitted companion command;
- choosing from bounded dialogue outcomes.

Requires an explicit capability manifest and audit trail.

### Class D — Privileged operations

Includes database writes, GM authority, filesystem modification, process control, authentication changes, module installation, and realm lifecycle control.

AI receives no direct Class D authority. Such operations require separate operator authorization and deterministic tooling.

## Initial governed implementation

The initial experimental implementation consists of:

- the Playerbots AzerothCore fork;
- `mod-playerbots`;
- `mod-ollama-chat`;
- a local Ollama provider;
- `llama3.2:1b` as the first Steam Deck resource-profile candidate.

This implementation is experimental until separately integrated, compiled, validated, resource-tested, and promoted.

Its initial permitted capability is Class A dialogue only.

## Deployment gate

An AI integration may be promoted only after:

1. provenance and licensing are recorded;
2. source and required dependencies are preserved;
3. capability class is declared;
4. realm scope is declared;
5. deterministic fallback is verified;
6. resource limits are established;
7. privacy and network behavior are validated;
8. failure behavior is tested;
9. rollback is documented;
10. the project owner approves promotion.

## Prohibited assumptions

No module may assume that:

- Ollama is always installed;
- a GPU is present;
- internet access exists;
- all realms share AI memory;
- all models follow instructions reliably;
- generated text is factually correct;
- generated actions are safe;
- an AI response grants authorization.

## Governance outcome

AI is a replaceable, bounded, observable subsystem operating under explicit human authority. It may enrich the AzerothCore experience without becoming an uncontrolled dependency or bypassing deterministic governance.
