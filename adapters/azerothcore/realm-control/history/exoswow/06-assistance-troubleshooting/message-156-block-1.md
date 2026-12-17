# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 156, block 1

Raw node: `3f24cdf5-e78c-4e8d-a1a8-7a196f335fe0`. Local paths withheld where present.

```text
AZEROTHCORE HANDOFF — JULY 19, 2026

Project root:
`[local-project-path]`

CURRENT WORKING STATE

blAIne Realm Control v3.0.0 is installed and working. It can:
- Start all five realms
- Stop all five realms
- Start, stop, or restart one realm
- Show realm/database/worldserver status
- Display logs

Realms:
1. Vanilla WotLK — realm ID 1 — port 8085
2. Faction Free — realm ID 2 — port 8086
3. Wargoblin — realm ID 3 — port 8087
4. ARAC — realm ID 4 — port 8088
5. Ultimate — realm ID 5 — port 8089

Architecture:
- Vanilla is the only shared authserver.
- Every realm has its own world database, character database, and worldserver.
- Wargoblin, ARAC, and Ultimate are currently clean Vanilla-derived placeholders.
- Derived realms must never run their own authserver.
- Never use a derived realm as a cloning parent. Vanilla is the only parent baseline.

CONTROL COMMAND

Interactive controller:
`[local-home-path]`

Read-only status:
`[local-home-path] --status`

REALM LOCATIONS

Vanilla:
Source:
`[local-project-path]`
Compose:
`[local-project-path]`

Faction Free:
Source:
`[local-project-path]`
Compose:
`[local-project-path]`

Wargoblin:
Source:
`[local-project-path]`
Compose:
`[local-project-path]`
Runtime:
`[local-project-path]`
Database:
`[local-project-path]`
Build:
`[local-project-path]`

ARAC:
Source:
`[local-project-path]`
Compose:
`[local-project-path]`
Runtime:
`[local-project-path]`
Database:
`[local-project-path]`
Build:
`[local-project-path]`

Ultimate:
Source:
`[local-project-path]`
Compose:
`[local-project-path]`
Runtime:
`[local-project-path]`
Database:
`[local-project-path]`
Build:
`[local-project-path]`

SHARED ADDONS

The addons are now working for all realms through one symbolic link:

Client AddOns path:
`[local-project-path]`

Points to:
`[local-project-path]`

Do not duplicate addons per realm. All five realms currently use the same client.

NEXT OBJECTIVE

Internet is now available.

The next work is to:

1. Identify the authoritative Wargoblin and ARAC repositories/releases.
2. Record repository URLs, commit hashes, branches, licenses, dependencies, SQL files, configuration files, modules, source patches, and client-side requirements.
3. Download each mod into a controlled intake/staging location first.
4. Audit each mod against the clean Vanilla source before modifying the placeholder realm.
5. Install Wargoblin only into the isolated Wargoblin source/runtime/database.
6. Build, initialize, and test Wargoblin independently.
7. Install ARAC only into the isolated ARAC source/runtime/database.
8. Build, initialize, and test ARAC independently.
9. Do not modify Ultimate yet.
10. After Wargoblin and ARAC work independently, use Codex to compare:
   - Vanilla → Faction Free
   - Vanilla → Wargoblin
   - Vanilla → ARAC
11. Resolve C++, module, SQL, config, DBC, client-patch, race/class, faction, reputation, and hook conflicts before integrating Ultimate.

ULTIMATE RULE

Ultimate must not be created by copying or stacking derived realm directories.

Ultimate must be integrated deliberately into its isolated Vanilla-derived source tree using audited changes from each mod.

FIRST ACTION IN THE NEW CHAT

Begin with a read-only status check of:
- Realm Control
- Docker containers
- Wargoblin source Git state
- ARAC source Git state
- Ultimate source Git state

Then search online for the authoritative Wargoblin and ARAC mod sources before downloading or modifying anything.
```
