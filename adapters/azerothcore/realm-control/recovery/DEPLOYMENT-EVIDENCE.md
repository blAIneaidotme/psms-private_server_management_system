# Historical deployment evidence — no live validation

## Topology

One shared authentication domain, realm-local world/character DBs, separate Compose/runtime units. The stock clean baseline and derived Vanilla WotLK with AHBot are distinct. Vanilla is the approved derivation parent. Six selectable historical realm IDs/ports were captured by installed v5.1 controller: Vanilla WotLK (1/8085), Faction Free (2/8086), Worgoblin (3/8087; historical slug wargoblin), ARAC (4/8088), Ultimate (5/8089), CompAInion (6/8090). These are historical adapter fixtures, not current production discovery. Selective operation is intentional; no requirement to run all six simultaneously.

July start/stop and login evidence, status and web UI interaction, startup failures after storage mount loss, rootless Docker baseline and build evidence, auth dependency order, shared login and isolated realm DBs are preserved through original RUN/VAL, ADRs, source/build manifests and conversation pointers. No client patch, module code, SQL mechanic or game data copied. User-supplied November checkpoint: all six can start when selected; gameplay correctness remained unresolved. Seven source repos matched compared revisions but deployments/configs differed; five worldserver containers differed from active Compose. Shared auth provenance and CompAInion image/config were operational questions. A smaller physical database folder does not establish corruption.

## Backup evidence

Seven historical backups verified for file-format/checksum integrity: 3 logical (ARAC, Worgoblin, shared auth) and 4 physical (CompAInion, Faction Free, Ultimate, Vanilla). **No restore test**. The next gameplay defect diagnosis (ARAC character creation) belongs to ExosWoW; PSMS owns read-only service/config inventory, backup/restore policy, and operation evidence, and must wait for separate authorization before mutation. No current database contents or account data copied.

## Evidence and redactions

See the pinned [November reconciliation](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/23-diagnose-azerothcore-setup.md), [internal move](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/14-move-data-to-local.md), [dashboard update](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/21-diagnose-wow-launch.md) and [original build validations](../history/original/main/records/validations/). Local paths are historic evidence, not environment defaults for a portable adapter. Exact raw developer/user logs remain in their originating archives; publicly recovered derivatives exclude identified private identifiers and unrelated material.
