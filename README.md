# SyncWave

## Русский

Односторонняя синхронизация локальных папок с SHA-256, предварительным планом, атомарным копированием и отказом от перезаписи отличающихся файлов по умолчанию. Не удаляет данные назначения, не следует по симлинкам.

Python 3.11+. Запуск:

```bash
python -m syncwave ./source ./backup
python -m syncwave ./source ./backup --apply
```

Тесты: `python -m unittest discover -s tests -v`.

## English

One-way local folder sync with SHA-256, dry-run planning, atomic copy and refusal to overwrite differing files by default. Never deletes destination data or follows symlinks.

Python 3.11+. Usage:

```bash
python -m syncwave ./source ./backup
python -m syncwave ./source ./backup --apply
```

Tests: `python -m unittest discover -s tests -v`.
