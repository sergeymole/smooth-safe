# Smooth Safe v0.7.1-safe.1 (experimental prerelease)

**Draft — do not publish before owner approval and validation.** Unofficial fork of
[fursonek/smooth v0.7.1](https://github.com/fursonek/smooth/releases/tag/v0.7.1),
GPL-3.0-only. Original authorship belongs to fursonek and Smooth contributors.

- Preview: deliberately restricted appearance demonstration; cannot launch apps through the panel.
- Safe: wider functionality; start with --try, exit with --quit --try.
- Privacy-sensitive features opt-in on clean profiles, DPAPI fail-closed writes,
  isolated trials, limited built-in networking, stronger recovery error handling.
- Existing user settings can enable sensitive features; offline isn't a sandbox.
- Unsigned, cross-built x64 GNU LLVM/UCRT candidates; native test coverage is incomplete.
  No claim of independent audit, build attestation or guaranteed recovery.

Download the matching binary ZIP, the corresponding-source ZIP and SHA256SUMS.txt from
the same release free of charge. Check hashes and Defender before launching. Do not
bypass protection. Historical EXE bytes are unchanged; repackaged ZIP hashes are new.
Detailed instructions and license notices are in each archive.

## Русский

Неофициальный экспериментальный форк Smooth 0.7.1. Preview намеренно ограничивает
запуск приложений; Safe поддерживает расширенную пробу с --try. Изменения приватности
и восстановления описаны в README. Сборки не подписаны и не прошли полную валидацию
на Windows. Скачивай соответствующие исходники и манифест SHA-256 из того же релиза,
проверяй Defender, не отключай защиту. Данные EXE не менялись, архивы переупакованы.
