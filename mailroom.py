import sys
from datetime import date, timedelta
from pathlib import Path


def read_lines(path: str) -> list[str]:
    text = Path(path).read_text(encoding="utf-8")
    return text.strip().split("\n")


def count_subscribers(path: str) -> int:
    lines = read_lines(path)
    header = lines[0]
    total = 0
    for line in lines:
        if line != header:
            total += 1
    return total


def count_group(path: str, group: str) -> int:
    lines = read_lines(path)
    count = 0
    for line in lines:
        columns = line.split(",")
        if columns[3] == group:
            count += 1
    return count


def count_consent(path: str) -> int:
    lines = read_lines(path)
    header = lines[0]
    count = 0
    for line in lines:
        columns = line.split(",")
        if line != header and columns[5].strip() != "":
            count += 1
    return count


def joined_within(joined_on: str, days: int, run_date: str) -> bool:
    run = date.fromisoformat(run_date)
    start = run - timedelta(days=days)
    joined = date.fromisoformat(joined_on)
    return joined >= start and joined <= run


def count_joined_since(path: str, days: int, run_date: str) -> int:
    lines = read_lines(path)
    header = lines[0]
    count = 0
    for line in lines:
        columns = line.split(",")
        if line != header and joined_within(columns[4], days, run_date):
            count += 1
    return count


def next_send(run_date: str) -> str:
    parts = run_date.split("-")
    year = int(parts[0])
    month = int(parts[1]) + 1
    if month == 13:
        month = 1
        year += 1
    month_text = str(month)
    if month < 10:
        month_text = "0" + month_text
    day = date.fromisoformat(str(year) + "-" + month_text + "-01")
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return str(day)


def check_subject(issue_text: str) -> list[str]:
    lines = issue_text.split("\n")
    for line in lines:
        if line.startswith("Subject:"):
            subject = line[8:].strip()
            if subject == "":
                return ["empty"]
            if len(subject) > 50:
                return ["too long"]
            return []
    return ["missing"]


def check_issue(issue_text: str) -> list[str]:
    problems = check_subject(issue_text)
    lines = issue_text.split("\n")

    for line in lines:
        if line.startswith("Preview:"):
            preview = line[8:].strip()
            if len(preview) > 90:
                problems.append("preview too long")

    if "{{first_name}}" not in issue_text:
        problems.append("missing first_name greeting")

    links = len(issue_text.split("](http")) - 1
    if links == 0:
        problems.append("missing link")
    if links > 1:
        problems.append("too many links")

    has_reason_line = False
    for line in lines:
        if line.startswith("You're getting this because"):
            has_reason_line = True
    if not has_reason_line:
        problems.append("missing \"You're getting this because\" line")

    if "Unsubscribe: {{unsubscribe_url}}" not in issue_text:
        problems.append("missing Unsubscribe line")

    return problems


if __name__ == "__main__":
    run_date = str(date.today())
    since_days = ""
    previous = ""
    for word in sys.argv:
        if previous == "--run-date":
            run_date = word
        if previous == "--since-days":
            since_days = word
        previous = word

    if sys.argv[1] == "subscribers":
        path = "data/subscribers.csv"
        print("Total:", count_subscribers(path))
        for group in ["applicants", "current-students", "alumni"]:
            print(group + ":", count_group(path, group))
        print("Gave consent:", count_consent(path))
        if since_days != "":
            joined = count_joined_since(path, int(since_days), run_date)
            print("Joined in the last", since_days, "days before", run_date + ":", joined)

    if sys.argv[1] == "next-send":
        print("Next send after", run_date + ":", next_send(run_date))

    if sys.argv[1] == "check":
        issue_text = Path(sys.argv[2]).read_text(encoding="utf-8")
        problems = check_issue(issue_text)
        if problems == []:
            print("OK")
            sys.exit(0)
        for problem in problems:
            print(problem)
        sys.exit(1)
