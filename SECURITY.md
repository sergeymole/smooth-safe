# Security policy / Политика безопасности

## Status

Experimental 0.7.1-based candidate only. There is no supported stable release, SLA, independent security certification, or Authenticode signing. Earlier static review and tests are evidence, not proof of security. See docs/VALIDATION.md.

Report a suspected vulnerability privately using GitHub's **Report a vulnerability** button after the maintainer enables private vulnerability reporting. If the button is unavailable, do not post exploit details or sensitive material publicly; use a verified private contact with the maintainer (none has been announced yet). Upstream-only issues should be reported through upstream's private channel, not impersonated here.

Include build name, EXE SHA-256, OS build, affected component, sanitized reproduction, expected and actual result, and impact. Do not attach passwords, tokens, clipboard history, private files, real notification screenshots or unredacted logs. Prefer fabricated test data. Allow coordination before publishing details.

Keep Defender enabled; if there is a detection, stop. Offline mode is not a sandbox. A saved configuration may enable sensitive sources. Recovery can fail if the guard or Explorer is unavailable. Prioritize disposable test profiles and VM snapshots.

## Русский

Проект экспериментальный; гарантии безопасности, сроки исправлений и независимая сертификация отсутствуют. Уязвимости после публикации направляй через конфиденциальный GitHub Security Advisory (кнопка Report a vulnerability должна быть отдельно включена владельцем). Пока канала нет, не размещай детали эксплуатации в открытых Issues. Для ошибок оригинала используй приватный канал upstream.

Нужны версия, SHA-256 EXE, сборка Windows, компонент, обезличенные шаги воспроизведения и последствия. Не прикладывай реальные секреты, содержимое буфера и приватные файлы. При блокировке Defender прекрати тест. Offline не заменяет изолированный стенд.
