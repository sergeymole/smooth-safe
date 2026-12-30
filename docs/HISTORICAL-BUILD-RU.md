# Smooth 0.7.1 • Release x64 • 30 декабря 2026

Обе сборки получены из project/ с одним Cargo.lock. В комплект входят 40 локальных зависимостей vendor/, лицензии и инструкции. Локальные журналы и Git-бандл исключены из публичного комплекта. Нужны отдельные инструменты сборки Linux и целевая стандартная библиотека Rust. Для использования EXE компилятор не нужен.

## Соответствие исходников

* Upstream v0.7.1, 0b93af734ee2cc3ff02f89d10e24eb874bd22107. Локальный снимок upstream-snapshot имеет собственный Git ID 26d0ccfdc8a7d03708b73eef6356ee4d60233277.
* review/privacy-071, 13b1920d701e554eb577c950a0dadcf8c0faeee2. Это промежуточная версия.
* trial/preview-071, d6205012084becaa716b7bee3a1cafbaa2f1ec73. Итоговая версия. Для Preview нужна feature preview-only, для Safe используются обычные опции. Точные хеши EXE приведены в BINARIES.sha256.
* Каталог project уже содержит изменения; патчи не нужны. Все 240 файлов project/ сохранены побайтно из итогового локального снимка. Локальный Git-бандл не распространяется. Upstream доступен по ссылке ниже.
* Лицензия Smooth находится в project/LICENSE. Смотрите также сведения внутри project, vendor, licenses и audit/packages.tsv. Документация в project отражает историю проекта. При расхождении инструкций по сборке используйте этот файл.

## Происхождение

* https://github.com/fursonek/smooth/releases/tag/v0.7.1
* https://doc.rust-lang.org/rustc/platform-support/windows-gnullvm.html
* https://github.com/mstorsjo/llvm-mingw/releases/tag/20261215
* Rust 1.101.0 x86_64-unknown-linux-gnu, cargo 1.101.0. Сверены два загруженных архива.
* https://static.rust-lang.org/dist/2026-12-24/rust-std-1.101.0-x86_64-pc-windows-gnullvm.tar.xz — SHA-256 eea693227714dc4f48a582105d2cd794deaebf37dd0ee6fea5fae737d669c33a из манифеста Rust.
* llvm-mingw-20261215-ucrt-ubuntu-22.04-x86_64.tar.xz — SHA-256 7f4e94c4c3a22644d55d161c15c3c0cb4aae2373a83af87e460bb8c0af7058be из GitHub Releases. clang 23.1.8.
* Контрольная сумма подтверждает совпадение с опубликованными байтами. Проверки цифровой подписи цепочки поставок и повторной полностью независимой сборки на другой машине нет.

## Linux, подготовленное окружение

Сначала проверить Cargo.toml, .cargo, build.rs, Cargo.lock, содержимое vendor и профили компиляции. Рабочая папка после распаковки содержит project и vendor. В PATH заранее доступны указанные rustc, cargo, llvm-rc и x86_64-w64-mingw32-clang, путь до rust-std соответствует sysroot. Пример для отдельной оболочки стенда с новым временным CARGO_HOME. Параметр remap-path-prefix и время компоновки не гарантируют одинаковый SHA-256 в разных окружениях.

```bash
set -eu
root="$PWD"
export CARGO_HOME="$(mktemp -d)"
export CARGO_NET_OFFLINE=true
export CARGO_BUILD_JOBS=3
export CARGO_TARGET_X86_64_PC_WINDOWS_GNULLVM_LINKER=x86_64-w64-mingw32-clang
export WINDRES="$(command -v x86_64-w64-mingw32-windres)"
export CARGO_TARGET_X86_64_PC_WINDOWS_GNULLVM_RUSTFLAGS="--remap-path-prefix=$root=/build -C link-arg=-Wl,--no-insert-timestamp"
cat >"$CARGO_HOME/config.toml" <<CONFIG
[source.crates-io]
replace-with="reviewed"
[source.reviewed]
directory="$root/vendor"
CONFIG
cd project
mkdir "$root/bin"
for mode in Preview Safe
do
  export CARGO_TARGET_DIR="$root/target-$mode"
  set --
  if [ "$mode" = Preview ]; then set -- --features preview-only; fi
  cargo build --offline --locked --release -p smooth-shell --target x86_64-pc-windows-gnullvm "$@"
  cp "$CARGO_TARGET_DIR/x86_64-pc-windows-gnullvm/release/smooth.exe" "$root/bin/Smooth-$mode.exe"
done
sha256sum ../bin/*.exe
python3 ../qa/check_pe.py ../bin/Smooth-Preview.exe
python3 ../qa/check_pe.py ../bin/Smooth-Safe.exe --reference
python3 ../qa/test_logic.py
cargo test --locked --offline -p smooth-core -p smooth-motion -p smooth-shapes
```

В этом рецепте каталоги целей разделены. В рабочей среде Safe использовала отдельную копию кэша Cargo от Preview. Флаг --reference в check_pe.py выбирает обычное описание ресурса версии. Локальные переименования EXE не меняют встроенные ресурсы. Переносимые тесты и результаты Clippy использованы с этапа 2, без повторного запуска. В test_logic.py выборочно проверяются аргументы Preview и извлечённые функции Guard и профиля с подставным путём. Логи предварительной полной версии 13b1920, если присутствуют, не относятся к финальной Safe. Список зависимостей сохранён в audit/packages.tsv; служебные журналы не включены. Компиляция и статические проверки не заменяют тесты на Windows.
