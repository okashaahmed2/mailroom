from mailroom import (
    count_subscribers,
    count_group,
    count_consent,
    joined_within,
    count_joined_since,
    next_send,
)

path = "data/subscribers.csv"

assert count_subscribers(path) == 24, "total should be 24"
assert count_group(path, "applicants") == 8, "applicants should be 8"
assert count_group(path, "current-students") == 8, "current-students should be 8"
assert count_group(path, "alumni") == 8, "alumni should be 8"
assert count_consent(path) == 24, "consent should be 24"

assert joined_within("2026-10-21", 30, "2026-11-20") == True, "joined on 2026-10-21 should count"
assert count_joined_since(path, 30, "2026-11-20") == 7, "7 should have joined in the last 30 days"
assert next_send("2026-11-20") == "2026-12-07", "next send after 2026-11-20 should be 2026-12-07"
assert next_send("2026-12-07") == "2026-12-21", "next send after 2026-12-07 should be 2026-12-21"

print("All checks pass.")
