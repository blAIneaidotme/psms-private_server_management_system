# Realm Control recovery — 2026-12-16

## Source pins and provenance

- Original: [blainesmith33/blaine-azerothcore](https://github.com/blainesmith33/blaine-azerothcore/tree/e1b7eb2557654ead8ce715aa9e7d0bb7b3a1dcd3), original main, plus `recovery/local-pre-reconciliation-20260823` (5edf4d5a65c6f07c10eb0e12ede0c3dd3f7d1fa0).
- Reconciled: [blAIneaidotme/exoswow-azerothcore](https://github.com/blAIneaidotme/exoswow-azerothcore/tree/393ddf64967f3c80ba40a6932fa2ea41678b7041).
- PSMS base: fd61ea309f7404bc7b81e7a45e85a83fd6d4d272.
- Enumerated all visible branch commit trees: 17 distinct original commit trees and 63 ExosWoW commit trees (80 total). Original main had 147 blobs; ExosWoW main 144 blobs. No standalone RUN-0006 staging paths in these Git trees. Original management governance retained as 132 distinct path/version copies (100 paths), including historical governance revisions and the recovery-branch AI policy. Historical archive root preserves original path relationships; revisions are keyed by source blob prefix. Direct archives stay in source repositories; no wholesale chat exports or gameplay source copied.
- Reconciled operational artifacts selected by control-plane scope. Direct older/newer management chat exports inspected; prior ExosWoW 45-pair first-pass findings used as evidence, not recertified as full raw-node reconciliation. See [PROVENANCE](PROVENANCE.json) and [conversation coverage](CONVERSATION-COVERAGE.md). Source repositories unchanged.
- User-supplied Samsung archive: 104 files, 40 unique SHA-256 payloads, 64 duplicate occurrences. 31 unique staging files (three complete sets, 93 occurrences), 9 distinct implementation/launcher payloads (11 occurrences). 38 distinct eligible payloads imported; two gameplay concept examples kept as private evidence only. SHA-256: `71a25f28bec4f1df1867a7087a1b86081105d875f893eee818b0abd8088e5269`. The original compressed archive must be retained privately on WD5T. Four private shortcut-ID values redacted across three unique Samsung scripts; additional shortcut ID redactions applied to transcript derivatives. No identified plaintext credentials carried into the recovered source; clone scripts reference MYSQL_ROOT_PASSWORD as an environment variable. This is a targeted screen, not a comprehensive secret-scanner certification.

## Implementation history (not selected canonical runtime)

| Stage | Evidence |
|---|---|
| 2026-07-14 S0 / RC-S0 | RUN-0006, VAL-0006: thirty-one management scaffold files, conceptual YAML, no running frontend/backend. Exact files recovered from three matching copies. |
| July desktop initial | Unversioned 323-line actual local controller and original installer transcript. User confirmed two-realm interactive status. |
| July v2 | 271-line controller — two pathname occurrences identical. Historical missing/stopped-state defect; keep rather than overwrite. |
| July v3.0 | Two distinct conversation-derived controller payloads and installer/patch variants. User-reported five-realm success; exact local v3.0 file not in supplied archive. |
| July v3.1.0 / 3.1.1 | Actual 542-line v3.1.0 and 542-line pre-Steam-launch v3.1.1 (two backup copies identical), plus 563-line later v3.1.1. Steam-launch generators and earlier direct Proton proposal preserved separately. |
| July clone | Two actual 571-line versions differ in two MySQL invocations (-Nse to -Ns). Provisioning history only; no database operation authorized. |
| July dashboard | Actual recovered 31,594-byte / 1,268-line Python dashboard, four API endpoints (status/action/command/logs), local loopback operator shell wrapper, Docker inspect/stats and constrained command parsing. Archive initial installer, async-action patch, user service, launcher/browser revisions separately. |
| July internal 5.0.0 | Historical reported six-realm internal deployment and startup, followed by resource pressure; manual selective controls supersede automatic start-all. Full exact v5.0 local source not yet recovered. |
| August shared services | User confirmed dashboard auth start/stop after stable deployment update; WD changes reportedly uncommitted/unpushed. Exact full production dashboard and tests still need recovery. |
| November v5.1.0 | Two overlapping user-pasted controller excerpts (260 + 188 minus 21 repeated lines) recovered 427-line sanitized controller; bash syntax valid. User-pasted actual systemd unit definitions and dashboard grep evidence archived. Full latest dashboard is not recovered; newer code cannot be inferred from grep. |

## Offline checks

- All nine actual shell file occurrences in the archive passed `bash -n`; seven controller occurrences reduce to five distinct byte payloads, two clone script revisions differ. Sanitized script copies also pass.
- Original dashboard AST parses; no application import, startup, Docker action or network test.
- All recovered staging YAML safe-loads; schemas deliberately carry NOT_YET_SELECTED IDs and NOT_IMPLEMENTED, and have not been asserted to be production JSON Schema validators. All three schema files and catalog/preset templates retained.
- Historical 5.1.0 transcript-derived controller passes `bash -n`; it is not byte-certified against the corresponding local file.
- Original evidence read immutably. No live DB, service, client, Docker, file deployment or restore changed. No third-party gameplay modules, addon implementations, proprietary game assets, compiled bytecode, current account credentials or DB contents migrated.

## Local authority and next steps

WD5T is the authoritative PSMS development workspace; Samsung originals are non-destructive recovery sources, not the new editable canonical workspace. Internal Steam Deck installation is the stable deployment and must remain untouched. Place the private original archive and hash on WD5T outside public Git. Pull the PSMS recovery commit into the actual WD5T clone after confirming remote and clean state. Do not remove either Samsung or internal source; separately identify and capture WD working-tree changes and the August dashboard rollback, exact current controller, current systemd and desktop files, and the two tests. Integrate via adapter tests before runtime or generalized platform expansion.
