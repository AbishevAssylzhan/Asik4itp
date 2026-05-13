from reader import read_logs
from filters import ErrorIterator
from parser import parse_line
from decorators import log_call, timer


@log_call
@timer
def analyze():
    lines = list(read_logs("sample.log"))

    errors = list(ErrorIterator(lines))

    ips = set()

    for line in errors:
        data = parse_line(line)

        if data is not None:
            ips.add(data["ip"])

    print("Total lines:", len(lines))
    print("Errors:", len(errors))
    print("Unique error IPs:", ips)


if __name__ == "__main__":
    analyze()