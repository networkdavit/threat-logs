# Threat Logs

Утилита для разбора access-логов веб-сервера.

Учебный репозиторий к уроку «Первый запуск незнакомого Python-проекта:
точка входа, аргументы, справка `--help`». Используется и в практическом
разборе урока, и в домашнем задании.

## Запуск

```bash
python -m loganalyzer <путь_к_логу> [--top N]
```

- выполнять из корня репозитория;
- путь к логу передаётся позиционно: `data/access.log`;
- `--top N` — сколько адресов показать (по умолчанию 5);
- `--status CODE` — фильтр по HTTP-коду ответа (по умолчанию `all`);
- `--verbose` — подробный вывод.

Пример:

```bash
$ python3 -m loganalyzer data/access.log --top 3
Топ IP-адресов по файлу data/access.log:
  203.0.113.17   412
  198.51.100.4   287
  192.0.2.90     133
```

## Требования

- Python 3.10+
- только стандартная библиотека: `pip install` не требуется

## Структура

```
threat-logs/
├── README.md
├── requirements.txt
├── data/
│   ├── access.log       # основной лог для практики и ДЗ
│   └── access.log.1     # старый лог
└── loganalyzer/         # пакет: запускать только через python -m
    ├── __init__.py
    ├── __main__.py      # точка входа пакета
    ├── cli.py           # разбор аргументов и функция main()
    └── parsing.py       # parse_line() и top_ips()
```

## Типичные грабли (из урока)

- запуск файла напрямую (`python3 loganalyzer/cli.py`) даёт
  `ImportError: attempted relative import with no known parent package` —
  пакет запускается через `-m` из корня репозитория;
- путь `access.log` без каталога даёт `FileNotFoundError` — файл лежит в `data/`;
- запуск не из корня репозитория даёт
  `ModuleNotFoundError: No module named 'loganalyzer'`.
