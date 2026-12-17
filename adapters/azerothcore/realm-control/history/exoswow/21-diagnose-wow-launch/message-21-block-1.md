# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 21, block 1

Raw node: `5b21a807-876c-5bfb-8d46-535e48e5b52b`. Local paths withheld where present.

```text
Continue in:

[local-project-path]

The recovery and shared-service-control implementation has passed 18 tests. Proceed with a bounded preservation and deployment operation.

1. Inspect the complete current diff and ensure it contains only:
   - recovered Realm Control source/deployment files
   - ops/RECOVERY.md
   - shared-service control implementation
   - tests and fixtures

2. Create a new branch named:
   feature/shared-service-controls

3. Commit the complete validated work with a clear commit message and push that branch to origin.

4. Do not merge into main and do not create or operate a pull request.

5. After the push succeeds, deploy only the changed dashboard/controller files to their installed locations:
   - [local-home-path]
   - [local-home-path]
   Include any other recovered deployment file only if its repository copy actually changed.

6. Before overwriting an installed file:
   - create a timestamped backup
   - record its original SHA-256
   - preserve permissions
   - validate the replacement syntax before activation

7. Restart only:
   blaine-realm-web.service

8. Do not start, stop, restart, or otherwise operate:
   - any realm worldserver
   - any realm database
   - the shared authserver
   - the shared-auth database
   - blaine-shared-auth.service

9. Validate without pressing service-control buttons:
   - dashboard service is active
   - HTTP page loads
   - both shared-service cards show Start, Stop, and Restart
   - confirmation behavior is present for shared-database Stop and Restart
   - browser/backend routes load without errors
   - existing realm controls still render

10. Report:
   - branch name
   - commit hash
   - push result
   - files deployed
   - backup paths and hashes
   - dashboard restart result
   - passive UI validation results
   - exact URL I should open for manual testing

Stop on any failure. Do not merge.
```
