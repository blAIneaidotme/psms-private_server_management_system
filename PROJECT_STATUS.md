# PROJECT_STATUS — private_server_management_system

Reviewed: 2026-12-16.

## Realm Control recovery — historical ingestion

PSMS now owns the blAIne Realm Control AzerothCore management hub; ExosWoW owns gameplay modules, addons, and mechanics. See [integration boundary](docs/integrations/PSMS-EXOSWOW-BOUNDARY.md).

- Original governance, requirements, architecture, decisions, build/manifests and run/validation evidence: 132 selected distinct path/version records (100 paths), from original main and recovered branch, pinned by commit and blob.
- Reconciled controller/clone installers, dashboard and Steam launcher revisions, deployment requirements and evidence captured as historical derivatives. November v5.1.0 controller assembled from overlapping user-pasted output (427 lines, syntax checked), plus historical systemd unit definitions and partial dashboard evidence.
- Samsung archive: 104 source-file occurrences / 40 unique SHA-256 payloads. RUN-0006: **31/31** recovered from 3 complete byte-identical staging sets. 29 in-scope staging payloads including all three conceptual schemas preserved exactly in PSMS; 2 gameplay concept examples retained as private evidence only. 9 distinct local implementation/launcher payloads recovered, including five controller versions, two clone revisions, actual 31,594-byte July dashboard, desktop file; duplicates mapped, no loss of distinct versions. Private Steam shortcut identifiers redacted where identified. Source archive remains private.
- All nine shell occurrences pass Bash syntax; recovered dashboard Python AST parses; all actual recovered YAML parses safely. No behavioral, live-service, schema semantics, deployment or restore test performed here.
- Historical S0 scaffold design and later operational prototypes are not evidence of production-grade authorization or generalized framework completion.

[Recovery report](adapters/azerothcore/realm-control/recovery/RECOVERY-REPORT.md) · [RUN-0006 register](adapters/azerothcore/realm-control/recovery/RUN-0006-INVENTORY.json) · [Archive manifest](adapters/azerothcore/realm-control/recovery/SAMSUNG-ARCHIVE-MANIFEST.json) · [Provenance](adapters/azerothcore/realm-control/recovery/PROVENANCE.json) · [Deployment evidence](adapters/azerothcore/realm-control/recovery/DEPLOYMENT-EVIDENCE.md).

## Next work and authority

1. Ensure the PSMS clone and private original recovery archive are on WD5T as authoritative development; retain the Samsung originals and do not touch the independent internal stable deployment.
2. Recover WD/uncommitted August shared-auth dashboard changes and current internal originals, including full later realm_web.py, controller, service definitions, launchers, tests and backup/validation evidence. Reconcile against recovered versions and record source hashes. No claim that latest local code was captured.
3. Define generic host/server/instance models and adapter contract; promote selected recovered source only after offline tests and explicit review. Preserve selective lifecycle, shared auth isolation and stable deployment constraints. Add structured health and backup/restore validation before additional server adapters.
4. ExosWoW independently owns gameplay defects and feature development. Do not execute archived scripts, force a current release or startup, expose management publicly or migrate databases as part of historical ingestion.

## Verification scope

Static source-history, uploaded archive and provenance reconciliation; original sources unchanged. No direct access to the Steam Deck drive or services. No runtime/deployment mutations or production readiness certification. Generalized architecture remains early-stage; recovery is not equivalent to implementation.
