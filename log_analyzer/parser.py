import re


def parse_line(line):
    pattern = r"(.+?)\s+(ERROR|INFO|WARNING)\s+(\d+\.\d+\.\d+\.\d+)\s+-\s+(.+)"

    match = re.search(pattern, line)

    if match is None:
        return None

    return {
        "timestamp": match.group(1),
        "level": match.group(2),
        "ip": match.group(3),
        "message": match.group(4)
    }