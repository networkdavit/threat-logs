"""Вспомогательные функции: разбор строк лога и подсчёт IP-адресов."""


def parse_line(line: str) -> dict:
    """Разбирает строку access-лога в формате Common Log Format (CLF).

    Пример строки:
    203.0.113.17 - - [09/Dec/2026:08:01:01 +0000] "GET /index.html HTTP/1.1" 200 1234
    IP — первое поле, код ответа — предпоследнее.
    """
    parts = line.split()
    return {"ip": parts[0], "status": parts[-2]}


def top_ips(lines: list[str], limit: int = 5) -> list[tuple[str, int]]:
    """Возвращает limit самых частых IP-адресов, отсортированных по убыванию."""
    counts: dict[str, int] = {}
    for line in lines:
        ip = parse_line(line)["ip"]
        counts[ip] = counts.get(ip, 0) + 1
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return ranked[:limit]
