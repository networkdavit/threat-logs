"""Точка входа пакета: python3 -m loganalyzer <путь_к_логу> [--top N]"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
