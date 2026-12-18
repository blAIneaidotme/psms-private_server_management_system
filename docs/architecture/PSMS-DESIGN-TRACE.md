# PSMS — proposed design responsibility trace

**Date:** 2026-12-18  
**Status:** Proposed responsibility routing; no atomic acceptance certification, architecture approval, or platform implementation.  
**Source:** [c465587](https://github.com/blAIneaidotme/psms-private_server_management_system/commit/c46558791f2691d380770bca84e0d70af5af5672), [cross-game comparison + original trace files](../requirements/CROSS-GAME-REQUIREMENTS-COMPARISON.md). [Provisional architecture](PSMS-PROVISIONAL-ARCHITECTURE.md) defines R01–R11; [boundary review](PSMS-DESIGN-BOUNDARY-REVIEW.md) covers the 26 conflicts and 23 identified edition entries.

## Coverage definition and method

This ledger provides a proposed review lead for each of the 1,623 original **grouped** candidate requirements across 21 families. It does not merge, change, drop, reinterpret as supported, or convert them into mandatory features. Source keys are family + source ID, not bare IDs; editions and nested profiles retain original applicability. The original exact row (including acceptance and evidence cells) is in the referenced source trace file and line. Source path, original class/section, original line and original blob are recorded there. We repeat original source line, blob SHA and title to permit an independent exact cross-check.

Method: primary lead is determined from the 41 comparison topics via the explicit routing table below. Baseline consultation responsibilities are assigned by that same routing table. A conservative text scan of the complete original row and its title adds potential compound review hints and associated consulting responsibilities, using the term patterns below. Remove the lead from consultation targets and deduplicate. These are *review cues*, not a semantic classification of every subclause. A term may appear only in supporting evidence, or a necessary meaning may be expressed with no matched term. No hint is a proof, and a missing hint is not proof of inapplicability. For complex rows, use the native-profile context and conflict cases in the boundary review; do not substitute the routing for examination of the exact original acceptance conditions.

Every row remains at **proposed; native validation pending**. An unmapped subclause has not been proven absent. All primary responsibilities are allocated; complete atomic requirement decomposition, cross-domain acceptance allocation, and actual implementation coverage are not established. This is an initial design review aid, not a full requirements-to-test matrix or a certification. No native action or validation occurred.

## Ledgers

| File | Rows |
|---|---:|
| [PSMS-DESIGN-TRACE-01A.tsv](PSMS-DESIGN-TRACE-01A.tsv) | 150 |
| [PSMS-DESIGN-TRACE-01B.tsv](PSMS-DESIGN-TRACE-01B.tsv) | 200 |
| [PSMS-DESIGN-TRACE-02.tsv](PSMS-DESIGN-TRACE-02.tsv) | 255 |
| [PSMS-DESIGN-TRACE-03.tsv](PSMS-DESIGN-TRACE-03.tsv) | 252 |
| [PSMS-DESIGN-TRACE-04.tsv](PSMS-DESIGN-TRACE-04.tsv) | 221 |
| [PSMS-DESIGN-TRACE-05.tsv](PSMS-DESIGN-TRACE-05.tsv) | 211 |
| [PSMS-DESIGN-TRACE-06.tsv](PSMS-DESIGN-TRACE-06.tsv) | 219 |
| [PSMS-DESIGN-TRACE-07.tsv](PSMS-DESIGN-TRACE-07.tsv) | 115 |
| **Total** | **1623** |

TSV fields: family, source_id, primary_topic, original_trace_file (relative to ../requirements/), original_trace_line (1-based including header), original_source_line, original_source_blob_sha, original_title, proposed_lead, consult_responsibilities (comma-separated), compound_review_hints (comma-separated; empty if no applicable term pattern), status.

Validation before commit: all 1,623 source keys present exactly once; every original trace row reference, primary topic, source line, blob SHA and title agrees with the pinned comparison; all lead and consultation IDs valid; no lead repeated in its own consultation list. All 41 topics represented and all 11 provisional responsibilities have assigned primary rows. 26 conflict cases and 23 edition entries reviewed in the companion document. Counts refer to primary assignments, not coverage of all meanings, native availability, feature priorities or completed tests.

## Primary responsibility counts

| Responsibility | Original grouped candidates |
|---|---:|
| R01 Management and authority | 119 |
| R02 Profile and evidence registry | 64 |
| R03 Host execution and placement | 156 |
| R04 Deployment and resource registry | 62 |
| R05 Artifact lifecycle | 113 |
| R06 Configuration and extensions | 368 |
| R07 Operation orchestration | 144 |
| R08 Persistence and recovery | 245 |
| R09 Observation and diagnostics | 94 |
| R10 Native gameplay administration | 181 |
| R11 External connectivity and integrations | 77 |
| **Total** | **1623** |

| Family | R01 | R02 | R03 | R04 | R05 | R06 | R07 | R08 | R09 | R10 | R11 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AzerothCore | 2 | 3 | 3 | 5 | 4 | 2 | 6 | 4 | 3 | 2 | 0 | 34 |
| ARK | 1 | 0 | 2 | 7 | 5 | 6 | 6 | 5 | 3 | 2 | 1 | 38 |
| KF2 | 2 | 0 | 2 | 1 | 3 | 8 | 6 | 2 | 4 | 6 | 2 | 36 |
| FFXI | 3 | 2 | 4 | 4 | 5 | 7 | 4 | 7 | 3 | 3 | 0 | 42 |
| EQEmu | 3 | 1 | 3 | 7 | 3 | 6 | 6 | 10 | 4 | 6 | 3 | 52 |
| SWGEmu | 4 | 1 | 4 | 3 | 3 | 6 | 6 | 9 | 5 | 6 | 1 | 48 |
| ModernUO | 5 | 4 | 7 | 3 | 2 | 9 | 5 | 11 | 2 | 2 | 0 | 50 |
| ACE | 5 | 3 | 5 | 1 | 4 | 10 | 6 | 6 | 4 | 5 | 1 | 50 |
| NWN:EE | 5 | 1 | 8 | 1 | 3 | 22 | 9 | 17 | 6 | 6 | 5 | 83 |
| Conan Exiles | 7 | 1 | 8 | 5 | 7 | 24 | 7 | 9 | 4 | 7 | 4 | 83 |
| 7 Days to Die | 6 | 5 | 6 | 2 | 7 | 27 | 4 | 14 | 4 | 11 | 3 | 89 |
| Valheim | 3 | 2 | 6 | 2 | 7 | 14 | 7 | 19 | 3 | 7 | 6 | 76 |
| V Rising | 3 | 3 | 7 | 2 | 9 | 23 | 7 | 14 | 2 | 11 | 6 | 87 |
| Enshrouded | 7 | 3 | 12 | 1 | 6 | 21 | 8 | 15 | 5 | 5 | 6 | 89 |
| Palworld | 6 | 6 | 13 | 1 | 9 | 29 | 11 | 15 | 7 | 9 | 3 | 109 |
| Project Zomboid | 7 | 5 | 12 | 2 | 8 | 37 | 6 | 13 | 4 | 13 | 5 | 112 |
| Left 4 Dead 2 | 8 | 4 | 8 | 2 | 5 | 37 | 8 | 5 | 3 | 26 | 13 | 119 |
| Minecraft Java | 10 | 4 | 10 | 2 | 6 | 23 | 5 | 13 | 6 | 11 | 2 | 92 |
| Satisfactory | 8 | 4 | 16 | 3 | 6 | 18 | 9 | 20 | 9 | 11 | 5 | 109 |
| Dark Age of Camelot | 12 | 7 | 9 | 4 | 4 | 23 | 8 | 20 | 6 | 14 | 3 | 110 |
| Soldier of Fortune II | 12 | 5 | 11 | 4 | 7 | 16 | 10 | 17 | 7 | 18 | 8 | 115 |
| **Total** | 119 | 64 | 156 | 62 | 113 | 368 | 144 | 245 | 94 | 181 | 77 | 1623 |

A low count or zero is just a lead routing count. No one should deprioritize less frequent unique needs or infer unsupported features from this matrix.

## Topic routing rules

| Comparison topic | Proposed review lead | Baseline consult |
|---|---|---|
| CMP-01 Artifact and release identity | R05 | R02, R06 |
| CMP-02 Acquisition, install and repair | R05 | R02, R03, R07 |
| CMP-03 Host and runtime compatibility | R03 | R02, R04, R05 |
| CMP-04 Deployment identity and isolation | R04 | R03, R07, R08 |
| CMP-05 Service topology and dependencies | R04 | R03, R07, R09 |
| CMP-06 Capacity, storage and resource fit | R03 | R04, R07, R09 |
| CMP-07 Endpoint and network connectivity | R03 | R04, R09, R11, R01 |
| CMP-08 Discovery, listing and matchmaking | R11 | R04, R09, R10, R01 |
| CMP-09 Client, asset and protocol compatibility | R02 | R05, R06, R10 |
| CMP-10 Configuration authority and schema | R06 | R02, R04, R07 |
| CMP-11 Configuration change and reload | R06 | R07, R09, R02 |
| CMP-12 Game rules and feature policy | R06 | R02, R10 |
| CMP-13 World, map, zone and content selection | R06 | R04, R08, R10 |
| CMP-14 Initialization and start | R07 | R03, R04, R05, R06, R08, R09 |
| CMP-15 Health, readiness and status | R09 | R03, R04, R07, R10 |
| CMP-16 Lifecycle and stop orchestration | R07 | R03, R04, R08, R09 |
| CMP-17 Crash handling and supervision | R07 | R03, R09, R08 |
| CMP-18 Maintenance, schedules and notices | R07 | R01, R09, R10 |
| CMP-19 Logs and diagnostics | R09 | R03, R01 |
| CMP-20 Metrics and player/session observation | R09 | R04, R10, R01 |
| CMP-21 Update, release and rollback | R05 | R02, R06, R07, R08 |
| CMP-22 Persistence ownership and state model | R08 | R04, R02, R06 |
| CMP-23 Save, flush and consistency | R08 | R07, R09, R10 |
| CMP-24 Backups and retention | R08 | R03, R07, R01 |
| CMP-25 Restore and recovery verification | R08 | R05, R07, R09, R10 |
| CMP-26 Migration, copy, reset and decommission | R08 | R04, R05, R07, R01 |
| CMP-27 Database bootstrap and schema evolution | R08 | R05, R06, R07 |
| CMP-28 Extension and package lifecycle | R06 | R05, R02, R07, R01 |
| CMP-29 Custom content and gameplay boundary | R06 | R02, R05, R10, R01 |
| CMP-30 Accounts, authentication and admission | R10 | R01, R04, R11 |
| CMP-31 Player and community moderation | R10 | R01, R09 |
| CMP-32 Operator roles and privilege boundaries | R01 | R02, R10, R07 |
| CMP-33 Administrative interfaces and commands | R10 | R01, R02, R07 |
| CMP-34 Security, secrets and privacy | R01 | R02, R03, R06, R10, R11 |
| CMP-35 Authorization, auditing and safety | R01 | R07, R09 |
| CMP-36 Session, match and active-player lifecycle | R10 | R04, R07, R08, R09 |
| CMP-37 Linked deployments, transfers and shared coordination | R04 | R07, R08, R10, R11 |
| CMP-38 External services, companion and wrapper integrations | R11 | R01, R03, R06, R09 |
| CMP-39 Licensing, redistribution and product boundaries | R02 | R01, R05, R06 |
| CMP-40 Evidence, unknowns and compatibility testing | R02 | R09, R05, R07 |
| CMP-41 Recording, replay and historical artifacts | R08 | R09, R10, R01 |

## Conservative additional consultation cues

The patterns below are case-insensitive searches over title + exact source row. Flags are only review hints; match is not a determination of applicability or actual acceptance ownership. The expression is reproduced so the routing can be regenerated and audited.

| Flag | Additional consultation IDs |
|---|---|
| data-consistency | R08, R07 |
| identity-admission | R01, R10 |
| native-compatibility | R02 |
| topology-impact | R04 |
| host-boundary | R03 |
| configuration-content | R06 |
| artifact-change | R05 |
| operation-risk | R07, R01 |
| observation | R09 |
| native-administration | R10 |
| external-integration | R11 |
| privacy-distribution | R01, R02 |

```text
data-consistency : /\b(?:backup|restore|rollback|checkpoint|quiesc|flush|persist|database|migration|savegame|save game|retention|schema evolution|wipe|truncate)\w*/i
identity-admission : /\b(?:authentication|authorization|account|admission|credential|identity|identities|password|token|permission|privilege|banlist|allowlist|whitelist|blacklist|role|roles)\w*/i
native-compatibility : /\b(?:ABI|protocol|client compatibility|crossplay|platform|version|revision|build|release|unsupported|unverified|license|entitlement|redistribut)\w*/i
topology-impact : /\b(?:shared|dependen|cluster|realm|shard|zone|endpoint|port|isolation|multi.instance|proxy|routing|transfer|ownership|scope)\w*/i
host-boundary : /\b(?:Windows|Linux|Wine|Proton|container|runtime|host|mount|filesystem|disk space|resource limit|runner|process)\w*/i
configuration-content : /\b(?:configur|settings|preset|override|mod|plugin|extension|content|asset|script|map rotation)\w*/i
artifact-change : /\b(?:install|acquir|download|package|manifest|checksum|digest|update|upgrade|downgrade|binary|binaries|build artifact)\w*/i
operation-risk : /\b(?:destruct|irrevers|delete|reset|wipe|truncate|force|restart|shutdown|stop|schedul|approval|retry|mutat|repair|rollback|migrat)\w*/i
observation : /\b(?:observ|readiness|health|status|metric|diagnostic|log|telemetry|monitor|query|verify|verification|evidence|postcondition)\w*/i
native-administration : /\b(?:RCON|GM|DM|console|admin|moderation|command|player|session|match|lobby)\w*/i
external-integration : /\b(?:external|third.party|provider|relay|matchmaking|master server|webhook|Discord|Steam|EOS|PlayFab|listing|discovery service|public registration)\w*/i
privacy-distribution : /\b(?:privacy|sensitive|secret|credential|redact|licen[cs]|entitlement|proprietary|redistribut|consent|exposure)\w*/i
```

Examples: FFXI-27 protected vs replaceable DB tables routes to R08 and asks for configuration, identity, shared ownership and orchestration review; VR-E27 startup wipe routes to R08 and requires R01/R07 review plus config check in B08, regardless of keyword results; SOF2 multiple protocol endpoints require B02/B23 review even when the primary topic is not session. Cross-case scenario guidance takes precedence over mechanical hints. The full original text remains the authority.

## Owner review workflow

- Review proposed eleven responsibilities and 26 conflict responses together with the source-ledger union. Reviewers can follow any row back to exact original candidate, original classification, source revision, native references and acceptance language.
- When a group contains more than one meaning, split into atomic acceptance clauses in the next detailed design pass. Retain lineage to source row and applicability to exact profiles, including unsupported/not-applicable/external-only/unknown/contradictory cases and rationale. Assign each clause one accountable responsibility and collaborators; verify coverage bidirectionally and keep unaddressed gaps explicit.
- Define exact acceptance method and evidence requirements (including negative tests, safe recovery and permission checks) before approving implementation. Mark documented vs observed profile capability separately. No unresolved native behavior treated as verified.
- Owner's first proposed cohort remains AzerothCore and LandSandBoat after design approval; it is not a claim that the other nineteen families are optional to consider in architecture. No other profile implementation has been approved. Scope expansion remains possible without altering original evidence.

Only architecture review is requested now. No package acquisition, runtime reconciliation, implementation, or deployment action follows automatically.
