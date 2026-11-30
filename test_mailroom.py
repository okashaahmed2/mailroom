from pathlib import Path

from mailroom import (
    count_subscribers,
    count_group,
    count_consent,
    joined_within,
    count_joined_since,
    next_send,
    check_subject,
    check_issue,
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


def test_subject_about_enrollment_has_no_problems():
    issue_text = "Subject: Datacraft Bootcamp opens enrollment Monday\nPreview: Hello"
    assert check_subject(issue_text) == [], "this subject should have no problems"


def test_subject_of_50_characters_has_no_problems():
    issue_text = "Subject: Your Datacraft Bootcamp class starts Monday at 9am\nPreview: Hello"
    assert check_subject(issue_text) == [], "a 50-character subject should have no problems"


def test_subject_of_51_characters_is_too_long():
    issue_text = "Subject: Your Datacraft Bootcamp class starts Monday at 10am\nPreview: Hello"
    assert check_subject(issue_text) == ["too long"], "a 51-character subject should be too long"


def test_empty_subject_is_empty():
    issue_text = "Subject: \nPreview: Hello"
    assert check_subject(issue_text) == ["empty"], "an empty subject should be empty"


def test_subject_of_only_spaces_is_empty():
    issue_text = "Subject:      \nPreview: Hello"
    assert check_subject(issue_text) == ["empty"], "a subject of only spaces should be empty"


def test_no_subject_line_is_missing():
    issue_text = "Preview: Hello\n\nHi {{first_name}},"
    assert check_subject(issue_text) == ["missing"], "no Subject line should be missing"


top = "Subject: Datacraft Bootcamp opens enrollment Monday\nPreview: Your monthly data science guide.\n\n"
greeting = "Hi {{first_name}},\n\n"
body = "On Monday, Datacraft Bootcamp opens enrollment for the next cohort.\n\n"
link = "[Apply to Datacraft Bootcamp](https://datacraft.example/apply)\n\n"
sign_off = "Keep learning,\nThe Datacraft Bootcamp team\n\n"
footer = "You're getting this because you joined the Datacraft Bootcamp mailing list.\nDatacraft Bootcamp, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n"


def test_issue_01_has_no_problems():
    issue_text = Path("issues/issue-01.md").read_text(encoding="utf-8")
    assert check_issue(issue_text) == [], "issue-01.md should have no problems"


def test_preview_of_91_characters_is_too_long():
    long_top = "Subject: Datacraft Bootcamp opens enrollment Monday\nPreview: Your monthly data science guide. Early applicants get the first week free, so apply soon!!!\n\n"
    issue_text = long_top + greeting + body + link + sign_off + footer
    assert check_issue(issue_text) == ["preview too long"], "a 91-character preview should be too long"


def test_body_without_first_name_is_missing_first_name_greeting():
    issue_text = top + "Hi there,\n\n" + body + link + sign_off + footer
    assert check_issue(issue_text) == ["missing first_name greeting"], "no {{first_name}} should be missing first_name greeting"


def test_two_links_one_starting_http_is_too_many_links():
    second_link = "[Read our blog](http://datacraft.example/blog)\n\n"
    issue_text = top + greeting + body + link + second_link + sign_off + footer
    assert check_issue(issue_text) == ["too many links"], "two links should be too many links"


def test_no_link_is_missing_link():
    issue_text = top + greeting + body + sign_off + footer
    assert check_issue(issue_text) == ["missing link"], "no link should be missing link"


def test_no_greeting_and_no_footer_has_three_problems():
    issue_text = top + body + link + sign_off
    expected = [
        "missing first_name greeting",
        "missing \"You're getting this because\" line",
        "missing Unsubscribe line",
    ]
    assert check_issue(issue_text) == expected, "no greeting and no footer should have three problems"
