# PSMS · FFXI client benchmark

Steam Deck Desktop Mode prototype. Requires Python 3, a browser, Steam, Proton 10.0, and the existing local FFXI installation. Start LandSandBoat separately. Run `python3 psms.py` from this directory. Keep the terminal open. Ctrl+C stops the dashboard. No account details are stored by PSMS.

1. Launch client 1 or use an existing session. Log in through the loader. Verify exactly one matching process remains in-world before selecting **Record solo**. Play a repeatable three-minute route.
2. Keep that character connected. Launch client 2 with a different account, party up and set follow manually. Wait for loading to settle. Select **Record together** and repeat the route. Keep graphics, camera, foreground window, server load and other apps consistent.
3. Review the mean differences in Analytics. Paired CSVs in ~/PSMS-benchmarks share a timestamp. Each row records elapsed seconds and one sample. Empty GPU fields indicate missing telemetry. The chart shows recent host CPU. Sampling continues with the browser minimized.

Both launches default to the existing proton-private installation on WD5T. Shared-prefix concurrency is unverified. If the second launch fails, inspect the Konsole output. To select a separately prepared installation, set PSMS_PREFIX_2 to its absolute compatibility data directory containing pfx before running Python. PSMS does not copy prefixes or change server settings.

Process detection counts current-user Linux comm names xiloader.exe, pol.exe and ffxi.exe. A loader may be transient or coexist with another process. If the count differs from the number of in-world clients, stop the test and check process names with `ps -eo pid,comm | grep -Ei 'pol[.]exe|ffxi|xiloader|wine'`. Do not infer character identity from the count.

The host delta includes background processes, server work and dashboard overhead. RAM uses total minus available. RSS excludes other Proton helpers and can count shared pages twice. GPU uses the first available DRM gpu_busy_percent counter. This test does not measure frame times. Client changes or sampling gaps over 2.5 seconds invalidate an active phase.

Run `python3 test_psms.py` with all games closed for a short synthetic Linux smoke test. It uses temporary sleep processes and never starts Proton.

## Controller support

Start Steam under the account with the working FFXI shortcut. PSMS reads local shortcuts.vdf files and asks Steam to launch the unique FFXI entry targeting the private xiloader.exe. Steam handles the first client's compatibility settings and controller layout. Confirm input in-world before recording. If lookup fails, launch FFXI manually from Steam and keep PSMS open for automatic detection. 
### Second controller session

Add the same private xiloader.exe as a separate non-Steam game named **FFXI 2** with a distinct shortcut ID. Match the original Start In, launch options, Proton 10.0 compatibility and controller layout. Keep the original **FFXI** shortcut intact. PSMS never edits Steam settings. If Steam has not saved the shortcut yet, exit and restart Steam before testing.

In FFXI Config for the private prefix, enable the gamepad and disable gamepad input while inactive. Use windowed mode. PSMS relies on Steam and game focus handling and does not intercept controller events. Before recording, sign in to separate accounts, select both characters, then switch windows in both directions. Move the cursor in a menu and verify only the focused session responds. Also check that neither responds when PSMS has focus. If both respond or the second session is blocked, skip recording until input and concurrency have been resolved.
