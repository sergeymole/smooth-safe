# Smooth Safe

[Русский](README_RU.md) · [Upstream documentation](README-UPSTREAM.md) · [Security](SECURITY.md)

An **unofficial, experimental privacy-focused fork** of [Smooth 0.7.1](https://github.com/fursonek/smooth), a native Rust shell for Windows 11. Upstream authors: fursonek and Smooth contributors. It retains Smooth's glass bar, home panel, widgets and window-management features, with more restrictive defaults and a separate trial build.

**Publication candidate — unsigned, not independently audited or fully validated on Windows.** Nothing here establishes that the application is malware-free. This is not affiliated with Smooth upstream or Microsoft.

## Choose a build

| | Preview | Safe (`--try`) | Safe (normal) |
|---|---|---|---|
| Purpose | Appearance demonstration | Interactive trial | Full shell |
| Launch | `Smooth-Preview.exe --try` | `Smooth-Safe.exe --try` | `Smooth-Safe.exe` |
| Exit | `--quit` | `--quit --try` | `--quit` |
| Data subdirectory | Preview-071-Lab | Preview-071 | Root |
| Taskbar replacement / primary keyboard hook | Blocked | Blocked | Opt-in on a clean profile |
| Guard | No | No | Yes |
| Built-in HTTPS | Disabled | Disabled | Subject to settings / SMOOTH_OFFLINE |
| Launch apps | Restricted | Available with trial restrictions | Available |

Preview intentionally blocks app and file launch actions; this is not a general-purpose shell. Test in an isolated Windows 11 x64 VM first, with ordinary user privileges, Defender enabled and a fresh profile. Do not use real personal data. Do not run multiple modes simultaneously. Only x64 release candidates are provided.

## What's different

- Sensitive sources, taskbar replacement, keyboard capture, clipboard history, notification/OTP access, recent files and automatic update checks are opt-in on a clean profile.
- New protected store writes require DPAPI; encryption failure aborts the write instead of persisting plaintext. Legacy plaintext is not migrated; not all files are encrypted.
- Appearance-only configuration import/export avoids granting permissions or copying sensitive sources.
- Separate trial profiles and restrictions; built-in HTTPS disabled in trials. `SMOOTH_OFFLINE` disables built-in networking paths, not all OS or external process access.
- AI CLI calls require an explicit setting and `SMOOTH_ALLOW_AI_CLI=1`. Upstream binary replacement requires manual action and `SMOOTH_ALLOW_UPSTREAM_REPLACE=1`. Leave both variables unset.
- More cautious guard, removal, recovery and temporary-file handling.

Existing config files can override defaults. The application still interacts with local windows, data and OS APIs. Safe is a name, **not a security guarantee**. See [REVIEW.md](REVIEW.md) and [validation notes](docs/VALIDATION.md).

## First run

Check the release archive and extracted EXE hashes against the matching release manifest. A hash verifies integrity, not publisher identity. Keep Defender active; stop if it blocks the executable. No Authenticode signature is supplied.

Open PowerShell in the extracted build folder (not as administrator):

```powershell
$env:SMOOTH_HOME = Join-Path $env:LOCALAPPDATA ('SmoothLab-' + [guid]::NewGuid().ToString('N'))
$env:SMOOTH_OFFLINE = '1'
Remove-Item Env:SMOOTH_ALLOW_AI_CLI,Env:SMOOTH_ALLOW_UPSTREAM_REPLACE -ErrorAction SilentlyContinue
Start-Process -FilePath .\Smooth-Preview.exe -ArgumentList '--try'
# In the same terminal, with the same profile:
Start-Process -FilePath .\Smooth-Preview.exe -ArgumentList '--quit' -Wait
```

For Safe trial, substitute `Smooth-Safe.exe` and exit with `--quit --try`.
Verify the process exited. Full Safe is a separate test; after exiting its normal mode use
`Smooth-Safe.exe --restore` if the taskbar did not return, under the same data root.
Save work first; do not remove the recovery marker or old user data. See the release instructions for the complete recovery procedure.

## Build from source

Install Rust 1.101.0 and Visual Studio C++ Build Tools with the Windows SDK (x64 MSVC).
The repository contains the locked vendor tree and its licenses.

```powershell
cargo +1.101.0 build --release --locked --offline -p smooth-shell --target x86_64-pc-windows-msvc --features preview-only
# Copy the resulting smooth.exe as Smooth-Preview.exe before building the other flavor.
cargo +1.101.0 build --release --locked --offline -p smooth-shell --target x86_64-pc-windows-msvc
# target\x86_64-pc-windows-msvc\release\smooth.exe (Safe)
```

Historical binaries were cross-built for GNU LLVM/UCRT, not MSVC. Their exact shared source snapshot, dependency tree and original build recipe are supplied in the corresponding-source release asset; do not assume a bit-identical output from another toolchain. GitHub Actions is read-only and uploads workflow artifacts, not public releases. CI is prepared but has not yet run.

## License and credits

The application as a whole: [GPL-3.0-only](LICENSE). The original permissively licensed crates and third-party dependencies retain their terms. See [NOTICE.md](NOTICE.md) for authorship, upstream reference and notices. Distribute the exact corresponding source alongside each binary release, with no additional license restrictions. Do not upload private reports, logs, old profiles or credentials.

The proposed public repository is `sergeymole/smooth-safe`. Releases are not yet published.
