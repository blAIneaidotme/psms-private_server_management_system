# PROJECT_STATUS — private_server_management_system

Reviewed: 2026-12-16.

## Current design direction — requirements discovery

Owner direction: PSMS is a multi-game server-management hub; the historical Realm Control implementation is evidence, not the accepted architecture. First discovery pass completed: [AzerothCore capability inventory](docs/requirements/AZEROTHCORE-CAPABILITY-INVENTORY.md), consisting of 34 **proposed** grouped capabilities (18 common candidates, 7 optional reusable candidates, 9 AzerothCore-specific candidates). Second independent discovery pass completed: [ARK capability inventory](docs/requirements/ARK-CAPABILITY-INVENTORY.md), consisting of 38 **proposed** grouped capabilities (17 common candidates, 11 optional reusable candidates, 10 ARK-specific candidates). Separate ASE/ASA profiles, persistent maps, shared transfer data and cluster recovery are explicit. Source evidence is documentary; no ARK installation or runtime was tested. Classifications remain tentative until Killing Floor 2 and other selected platform discovery, comparison and owner review. No architecture, adapter contract, data model, implementation, deployment or legacy promotion approved.

The new repository preserves the old Git history. Local user-supplied dashboard hash inventory identified five distinct versions, four not yet in the repository; source bundle contents remain pending transfer, inspection and reconciliation. Neither source discovery nor requirements discovery certifies the current runtime.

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
3. Continue independent requirements discovery with Killing Floor 2 before the comparative capability classification; no generic models, adapter contracts or architecture selected. Preserve legacy source as evidence; treat reuse, replacement, or rejection as a later explicitly reviewed decision. Preserve selective lifecycle, shared auth isolation and stable deployment constraints.
4. ExosWoW independently owns gameplay defects and feature development. Do not execute archived scripts, force a current release or startup, expose management publicly or migrate databases as part of historical ingestion.

## Verification scope

Static source-history, uploaded archive and provenance reconciliation; original sources unchanged. No direct access to the Steam Deck drive or services. No runtime/deployment mutations or production readiness certification. Generalized architecture remains early-stage; recovery is not equivalent to implementation.
