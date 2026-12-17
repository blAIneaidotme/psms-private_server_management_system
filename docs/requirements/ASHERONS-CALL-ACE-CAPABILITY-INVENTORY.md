# Asheron's Call / ACEmulator — proposed capability inventory

Date: 2026-12-16. Documentary discovery draft; no architecture or deployment approved.

## Evidence and scope

ACE is a C#/.NET emulator using MySQL or MariaDB. Evaluate Linux, Windows and container profiles separately. The auth, shard and world databases have distinct roles; preserve coordinated recovery boundaries. World base and patch releases are separate from server binaries. Earlier source review identified startup-triggered maintenance flags and a difference between example configuration and class defaults; revalidate exact flags against the chosen release before execution. No installation or runtime test performed.

## Candidate capability groups

C = common candidate; O = optional reusable candidate; A = ACE-specific candidate. All are proposed, not verified implementation. Acceptance conditions below are prospective.

| ID | Type | Desired capability | Acceptance signal |
|---|---|---|---|
| ACE-01 | C | Identify installed build and provenance | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-02 | C | Acquire approved release | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-03 | C | Validate host OS and dependencies | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-04 | C | Track instance paths and configuration | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-05 | C | Protect database credentials | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-06 | C | Validate network endpoints | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-07 | C | Start process without implicit maintenance | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-08 | C | Observe process and readiness separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-09 | C | Graceful shutdown | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-10 | C | Explicit forced termination | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-11 | C | Collect logs and diagnostics | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-12 | C | Monitor resource consumption | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-13 | C | Track connected population | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-14 | C | Coordinate backup and restore | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-15 | C | Verify recovery before admission | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-16 | C | Audit administrative operations | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-17 | O | Schedule and cancel shutdown | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-18 | O | Broadcast player warnings | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-19 | O | Control admission independently of process | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-20 | O | Disconnect players under explicit authority | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-21 | O | Manage account creation and roles | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-22 | O | Inspect server statistics | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-23 | O | Manage database-backed settings | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-24 | O | Support native and container deployment profiles | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-25 | O | Track custom content separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-26 | A | Identify auth, shard and world databases independently | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-27 | A | Coordinate three-database recovery | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-28 | A | Track world base and patch release compatibility | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-29 | A | Separate schema migration from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-30 | A | Separate automatic world updates from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-31 | A | Separate custom world changes from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-32 | A | Review obsolete-reference cleanup before authorization | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-33 | A | Validate supported client revision and authorized assets | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-34 | A | Preserve ACE command access-level and execution-context restrictions | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-35 | A | Distinguish example configuration from class defaults | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-36 | A | Evaluate AGPL and upstream noncommercial disclaimer separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |

## Operational boundaries

Process existence, world admission, player sessions and database health are separate states. Prior research identified population, world open/close, shutdown scheduling/cancellation, statistics, account creation and broadcast commands; exact syntax, permissions and console versus in-game availability require release-specific verification. Starting a process does not authorize schema migration, world patching, custom content application or cleanup. Require explicit maintenance approval, backup and recovery validation. Track executable, schema, world content and customization versions separately. Never bundle proprietary client assets or credentials.

## Sources and gaps

- https://github.com/ACEmulator/ACE (server, license, configuration and source)
- https://github.com/ACEmulator/ACE/wiki (hosting and administrative documentation)
- https://github.com/ACEmulator/ACE-World-16PY (base world)
- https://github.com/ACEmulator/ACE-World-16PY-Patches (world releases)

This inventory consolidates the prior conversation's documentary findings. Exact source commit, flag names, command syntax, resource recommendations, ports, full setting coverage and acceptance tests remain to be pinned or validated; do not treat this as exhaustive or runtime-certified. Upstream AGPL-3.0 license and educational/noncommercial project disclaimer require separate review. No generalized architecture selected.

Total: 36 candidate groups (16 C, 9 O, 11 A).
