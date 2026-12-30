# Smooth Safe changelog

## v0.7.1-safe.1 — candidate, 2026-12-30 (not released)

Based on Smooth v0.7.1, upstream commit 0b93af734ee2cc3ff02f89d10e24eb874bd22107.
Application code and locked dependencies are from the existing final review snapshot.

### Privacy and resilience
- Sensitive features opt-in for clean profiles.
- DPAPI required for new protected store writes; no plaintext fallback on failure.
- Restrict settings exchange to appearance and selected layout fields.
- Explicit gating for background AI CLI and upstream binary replacement.
- Built-in offline restrictions; improvements to recovery and temporary-file handling.

### Trial modes
- Separate restricted Preview build with preview-only Cargo feature and its own data directory.
- Safe --try runs separately, blocks taskbar replacement, primary hook and built-in HTTPS.
- Preview app launching is intentionally restricted.

### Publication preparation
- Bilingual README and release instructions, attribution and security policy.
- Vendored dependency source, toolchain notices and historical build instructions retained.
- Read-only CI and manual artifact packaging; upstream auto-release and Discord hook are not used.
- Historical EXEs retained unchanged; new release archives have new hashes. No new compilation.

### Known limitations
- No independent audit, Authenticode signing or verified build attestation.
- Not all data is encrypted; offline is not process isolation.
- Existing profiles can override defaults. Guard cannot guarantee recovery.
- Basic user trial reported successful with restrictions; full Windows validation pending.
- CI workflow not executed.

Original release history: [CHANGELOG-UPSTREAM.md](CHANGELOG-UPSTREAM.md).
