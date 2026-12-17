# blAIne Realm Control — PSMS AzerothCore management hub

Realm Control is the first domain integration of PSMS, not a game module. [PSMS–ExosWoW boundary](../../../docs/integrations/PSMS-EXOSWOW-BOUNDARY.md) establishes responsibilities.

## Archive layout

- [history/original/main](history/original/main/): original pinned governance, architecture, requirements, build/manifests, decisions, runs, validations; exact historical records retain their original maturity/authority wording.
- [history/original/revisions](history/original/revisions/): distinct older and recovery-branch versions keyed by original blob SHA prefixes.
- [history/exoswow](history/exoswow/): recovered conversation-derived controller/installers, dashboard and Steam revisions, v5.1 controller and systemd excerpts, requirements and evidence. Explicitly noncanonical historical text.
- [history/samsung/run-0006/control-plane](history/samsung/run-0006/control-plane/): 29 exact, in-scope unique staging files (including actual conceptual YAML schemas); the remaining two gameplay examples are private archive references only.
- [history/samsung/implementations](history/samsung/implementations/): nine distinct actual historical code/launcher payloads keyed by original SHA-256 prefix; private Steam shortcut IDs sanitized where identified; code/launchers saved as inert .txt candidates, not installed software.
- [recovery](recovery/): [report](recovery/RECOVERY-REPORT.md), [RUN-0006 ledger](recovery/RUN-0006-RECOVERY.md), [Samsung archive manifest](recovery/SAMSUNG-ARCHIVE-MANIFEST.json), [deployment evidence](recovery/DEPLOYMENT-EVIDENCE.md), [artifact names](recovery/ARTIFACT-NAMES.md), [provenance](recovery/PROVENANCE.json).

## Authority

WD5T is the authoritative PSMS development workspace. Samsung copies are preserved historical evidence; internal stable runtime is not the development source. No historical script is authorized to execute from this archive. A selected and tested adapter, operation schema version, dashboard, service definitions and deployment plan must be promoted through a separate governance and validation step. The original S0 scaffold, historical working prototypes, and current implementation status are distinct states.

The Samsung archive supplied the exact July dashboard and controller/clone revisions; current WD and internal versions, full later dashboard (especially uncommitted shared-auth controls), and original tests still need capture. No live deploy, release, internet exposure or gameplay change performed.
