# Validation and residual risks (2026-12-30)

## Reused evidence

The previous review covered 62,133 lines of Rust at inventory level and identified 15 findings. It was a partial static review, not line-by-line proof of all unsafe code. The build report records 427 portable tests and 6 targeted tests (433 total, no reported failures); separate small harnesses used substituted environment paths. No tests were rerun for this publication-only preparation.

Both candidate binaries were cross-built from the final shared snapshot using Rust 1.101.0, Cargo 1.101.0 and LLVM-MinGW 20261215, target x86_64-pc-windows-gnullvm. Historical PE checks reported AMD64 GUI, asInvoker, ASLR, NX, relocations, no writable/executable section and no Authenticode certificate. Hashes verified during packaging. No binary executed here.

New preparation checked the retained source archive manifest, 240 snapshot files against the local bundle, original source baseline against the saved upstream ZIP, all 40 vendor package checksums in Cargo.lock and 1,992 listed vendor file digests, candidate binary archive hashes and their internal manifests. Targeted static scanning for secret patterns and private paths found only test fixtures / generic examples in the inspected project; this is not exhaustive. Public contributor identities and license notices are not removed.

The user reported a successful Preview launch and clean exit, inability to launch apps via restricted Preview, then successful basic interaction in Safe --try. The taskbar spacing issue was reported resolved. No recorded complete clean-VM test, performance benchmark, process/network trace, DPAPI failure test on Windows, Defender report, sleep/resume or full Safe installation/recovery validation.

## Open risks

- Guard observes process death, not every hang; recovery can fail.
- DPAPI protects only the intended store, not all data; explicit export, legacy files and some backups can be plaintext.
- Existing configuration can opt into sensitive features. CLI/external programs and OS actions are not fully isolated.
- OS/API behavior, Explorer restoration and multiple displays require native testing.
- Built-in update endpoint still refers to upstream. Leave upstream replacement disabled.
- No independent reproducible build, signed binary or current vulnerability database scan. The earlier audit snapshot is historical.
- The new GitHub workflow targets Windows MSVC; it is a separate untested build route. Its output may differ from historical LLVM-MinGW binaries. No claim of matching historical hashes for future CI artifacts.

Before a release, use a clean Windows 11 x64 VM with Defender enabled; validate Preview, Safe --try, then normal Safe separately. Check app switching, data isolation, unexpected network/process activity, DPAPI and guard recovery with synthetic data, then test display and sleep/resume. Consider a fresh dependency advisory check. Do not call the candidate a verified stable release.
