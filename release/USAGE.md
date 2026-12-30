# Smooth Safe — candidate build / тестовая сборка

Windows 11 x64. Unofficial GPL-3.0-only fork of fursonek/smooth 0.7.1.
Unsigned; not independently audited or fully validated on Windows. Stop if Defender
blocks a file. Check SHA-256 against the provided manifest; hashes are not signatures.
Use a separate VM, ordinary privileges, clean data root and synthetic data.

Preview: run Smooth-Preview.exe --try, stop with --quit. It deliberately cannot
launch apps through the panel. Safe: run Smooth-Safe.exe --try, stop with --quit --try.
Double-click Safe starts normal mode (with Guard), not a trial. Use the same SMOOTH_HOME
for start and stop; do not run multiple modes. Check that the process disappears.
Set SMOOTH_OFFLINE=1 for the process to limit built-in network paths; this is not a sandbox.
Leave SMOOTH_ALLOW_AI_CLI and SMOOTH_ALLOW_UPSTREAM_REPLACE unset.
If a normal Safe session fails to restore the taskbar, save work, stop it with --quit,
then run --restore from the same environment and check all displays. Do not delete recovery
markers or existing data. Restart Explorer from Task Manager if necessary.
Use the repository README for source/build details.

## По-русски

Проверь SHA-256 и Defender. Не обходи блокировки. Проводи пробу на отдельной виртуальной
машине, без администратора и настоящих данных.

Preview: запуск Smooth-Preview.exe --try, выход --quit. Открытие приложений
через панель намеренно ограничено. Safe: запуск Smooth-Safe.exe --try,
выход --quit --try. Двойной клик Safe запускает обычный режим с Guard.
Не меняй SMOOTH_HOME между запуском и выходом. Убедись, что процесс исчез.
SMOOTH_OFFLINE=1 ограничивает встроенные сетевые обращения, не изолирует программу.
Оставляй SMOOTH_ALLOW_AI_CLI и SMOOTH_ALLOW_UPSTREAM_REPLACE незаданными.
Если после выхода из обычной Safe панель не вернулась, сохрани работу,
выполни --restore с тем же окружением и проверь все экраны. Не удаляй маркер
восстановления и старые данные. При необходимости перезапусти Проводник.
