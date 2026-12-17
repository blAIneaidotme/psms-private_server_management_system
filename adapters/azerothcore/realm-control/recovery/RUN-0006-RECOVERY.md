# RUN-0006 recovery ledger — 2026-12-16

## Evidence

RUN-0006 and VAL-0006 (14 July) record a structurally validated, local-only S0 **scaffold**, not working software. 31 of the 62 created staging files belong to the control plane; the other 31 concern addons/features/protocols and stay with ExosWoW. See [RUN](../history/original/main/records/executions/RUN-0006-formalize-realm-control-and-feature-package-scaffold.md) and [validation](../history/original/main/records/validations/VAL-0006-realm-control-and-feature-package-scaffold-validation.md).

The historical Steam Deck Server Restart exported conversation contains a user-pasted 31-file inventory with individual sizes, under the July 16 intake copy; all 31 paths matched RUN-0006. The fresh Samsung search returned 116 paths, including three entire 31-file sets. Each of the 93 observations matches the corresponding historical size (16,782 bytes per set). The uploaded recovery archive then supplied all 93 files. Every corresponding path has an identical SHA-256 across all three copies: **31/31 distinct payloads recovered, byte-for-byte matching across copies**. The two gameplay concept examples are retained in the private archive and referenced by hash, not imported into PSMS.

| Copy | Historical/observed location |
|---|---|
| 31/31, all sizes match | `/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/azerothcoreb/intake/20260716/samsung-staging/raw/control-plane` |
| 31/31, all sizes match | `/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/Azerothcore/azerothcore-staging/control-plane` |
| 31/31, all sizes match | `/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/Azerothcore/intake/20260716/samsung-staging/raw/control-plane` |

See [machine-readable 31-path register](RUN-0006-INVENTORY.json) and [116-path local inventory](SAMSUNG-DRIVE-INVENTORY.tsv). The three schema files (989, 611, 797 bytes), command definition template (1338 bytes), preset definition template (881 bytes), and environment template (331 bytes) were located in all three sets. The 29 in-scope unique payloads, including all three original conceptual schemas, templates, and environment example, are preserved exactly in [historical staging](../history/samsung/run-0006/control-plane/). No invented replacements.

## Completed recovery and remaining gate

- All three supplied sets were read and hashed without changing originals; their paths are mapped in [the archive manifest](SAMSUNG-ARCHIVE-MANIFEST.json). Compare the original staging checksum manifest `records/validations/VAL-0005-created-files.sha256` if found; VAL-0006 records 146 entries and two successful checks.
- Recovered Samsung controller candidates, dashboard, desktop launcher and clone script revisions; inspect actual stable deployment and dev clone **read-only**. Preserve symlink target strings without following links outside the authorized source root.
- Quarantine copies outside a public Git checkout. Inspect for embedded credentials, Steam shortcut IDs, private paths, private family content, generated artifacts, SQL dumps, proprietary client assets or third-party code; retain originals privately and sanitized derivatives publicly. Exclude gameplay-specific concept examples from active PSMS implementation; their existence remains documented.
- Byte hashes compared, YAML safe-loaded, all nine shell-script occurrences passed Bash syntax, and dashboard Python AST parsed without running any application. Full schema semantics, behavioral tests, current local variants and canonical adapter selection remain pending.
- Do not use historical installation commands, alter services, change realm databases, or delete any duplicate.

## Additional local targets

The drive inventory located seven controller candidates (including dated July 19 and 20 backups), two clone-script revisions and the 31,594-byte dashboard source in `azerothcoreb`. Compiled bytecode and log are evidence pointers, not source imports. Also recover the internal stable `~/Azerothcore/ops/{tools,web,systemd,desktop}`, `~/.config/systemd/user/blaine-realm-web.service`, `blaine-shared-auth.service`, desktop opener and `tests/test_realm_controller.py`, `tests/test_realm_web.py` from the WD development clone and local machine, especially `realm_web.py.backup-20260818T152003-0700`. Exact current local root must be verified by the owner.

The latest archived v5.1.0 controller text and two user units are recoverable independently from the November conversation, but are sanitized transcript derivatives, not direct local files. The July dashboard source is recovered from Samsung. The later internal full dashboard, its shared-services patch and tests remain pending.
