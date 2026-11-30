from mailroom import count_subscribers, count_group, count_consent

path = "data/subscribers.csv"

assert count_subscribers(path) == 24, "total should be 24"
assert count_group(path, "applicants") == 8, "applicants should be 8"
assert count_group(path, "current-students") == 8, "current-students should be 8"
assert count_group(path, "alumni") == 8, "alumni should be 8"
assert count_consent(path) == 24, "consent should be 24"

print("All checks pass.")
