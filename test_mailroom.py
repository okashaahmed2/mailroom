from mailroom import (
    count_subscribers,
    count_group,
    count_consent,
    joined_within,
    count_joined_since,
    next_send,
)

path = "data/subscribers.csv"


def test_total_subscribers_is_24():
    assert count_subscribers(path) == 24, "total should be 24"


def test_applicants_count_is_8():
    assert count_group(path, "applicants") == 8, "applicants should be 8"


def test_current_students_count_is_8():
    assert count_group(path, "current-students") == 8, "current-students should be 8"


def test_alumni_count_is_8():
    assert count_group(path, "alumni") == 8, "alumni should be 8"


def test_consent_count_is_24():
    assert count_consent(path) == 24, "consent should be 24"


def test_joined_30_days_before_run_date_counts_as_within_30_days():
    assert joined_within("2026-10-21", 30, "2026-11-20") == True, "joined on 2026-10-21 should count"


def test_7_subscribers_joined_in_last_30_days():
    assert count_joined_since(path, 30, "2026-11-20") == 7, "7 should have joined in the last 30 days"


def test_next_send_after_2026_11_20_is_2026_12_07():
    assert next_send("2026-11-20") == "2026-12-07", "next send after 2026-11-20 should be 2026-12-07"


def test_next_send_after_a_send_day_is_the_following_month():
    assert next_send("2026-12-07") == "2027-01-04", "next send after 2026-12-07 should be 2027-01-04"
