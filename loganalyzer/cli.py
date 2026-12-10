"""Разбор аргументов и основной сценарий."""

import argparse
import sys

from .parsing import parse_line, top_ips


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="loganalyzer",
        description="Считает топ IP-адресов по access-логу",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("log", help="путь к файлу лога")                      # позиционный
    parser.add_argument("--top", type=int, default=5,                          # флаг со значением
                        help="сколько адресов показать")
    parser.add_argument("--status", default="all",
                        help="фильтр по HTTP-коду, например 404")
    parser.add_argument("--verbose", action="store_true",                      # флаг-переключатель
                        help="подробный вывод")
    return parser


def main(argv=None) -> int:
    # Гарантирует читаемый вывод кириллицы в консоли Windows (cp1252)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    args = build_parser().parse_args(argv)
    if args.verbose:
        print(f"Читаю {args.log}, фильтр status={args.status}")
    with open(args.log, encoding="utf-8") as f:
        lines = [line for line in f if line.strip()]
    if args.status != "all":                                 # флаг реально работает
        lines = [line for line in lines
                 if parse_line(line)["status"] == args.status]
    print(f"Топ IP-адресов по файлу {args.log}:")
    for ip, count in top_ips(lines, limit=args.top):
        print(f"  {ip:<15} {count}")
    return 0

# Формат лога: Common Log Format (CLF), код ответа — предпоследнее поле строки.
# Для Combined-формата (с referer и user-agent) предпоследнее поле — другое,
# и parse_line из parsing.py пришлось бы переписать на индекс от начала записи.
