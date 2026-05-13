import sys


def read_logs(filepath):
    try:
        file = open(filepath, "r")

        for line in file:
            yield line.strip()

        file.close()

    except FileNotFoundError:
        print("File not found", file=sys.stderr)