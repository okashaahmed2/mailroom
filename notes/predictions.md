# Predictions

## Step 0
Decision: Datacraft Bootcamp Weekly, for bootcamp students and applicants.
1. Yes, it will be able to tell, because CLAUDE.md is loaded in every session and it imports AGENTS.md.
2. A classmate will get AGENTS.md, CLAUDE.md, pyproject.toml and notes/.

### Step 0 · Modify
1. AGENTS.md and CLAUDE.md will change.
2. Yes.

## Step 1
1. Total: 24
2. applicants 8, current-students 8, alumni 8
3. Python will see a row as a list.

### Step 1 · New pieces
1. `sys.argv`: the content which is in sys.argv
2. `if __name__ == "__main__":`: File directly run
   file import from mailroom and then run

### Step 1 · Modify
1. 1 consent
2. Two files will change: mailroom.py and checks.py.

## Step 2
1. Someone who joined on 2026-10-21 counts. 7 subscribers joined in the last 30 days before 2026-11-20: Amara, Noah, Zainab, Mateo, Elif, Yusuf, Kwame.
2. First Monday of December 2026: 2026-12-07, because that date is a Monday. Next send after 2026-12-07: ____
Step 2, prediction 2 (filled in before the code was written): Next send after 2026-12-07: 2026-12-21

### Step 2 · New pieces (made before the run)
1. 0
2. 6
3. 2026-12-01

## Step 3
1. Yes, it will crash. The last line will say ValueError or ValueNotFoundError.
2. The error will name read_lines.

## Step 4
1. checks.py has 9 asserts.
2. If one test fails, pytest will still run the other tests.

## Step 5
My six case predictions, made before the real check_subject was written:
1. "Datacraft Bootcamp opens enrollment Monday": no problems
2. "Your Datacraft Bootcamp class starts Monday at 9am" (50 characters): no problems
3. "Your Datacraft Bootcamp class starts Monday at 10am" (51 characters): one problem, too long
4. an empty subject: one problem, empty
5. a subject of only spaces: one problem, empty
6. no Subject line at all: one problem, missing
### Step 5 · New pieces
1. `str.startswith`
   - `line.startswith("Subject:")`: predicted True, got True
   - `line.startswith("Preview:")`: predicted True, got False
   - `"subject: hello".startswith("Subject:")`: predicted False (case sensitive), got False
2. String slicing
   - `line[8:]`: predicted " Datacraft Bootcamp opens enrollment Monday" (space at start), got that
   - `line[8:].strip()`: predicted "Datacraft Bootcamp opens enrollment Monday", got that
   - `"Subject:      "[8:].strip() == ""`: predicted True, got True

## Step 6
1. issues/issue-01.md: no problems
2. a preview of 91 characters: one problem, preview too long
3. no {{first_name}} in the body: one problem, missing first_name greeting
4. two links, one of them starting http://: one problem, too many links
5. no footer and no greeting: three problems: missing greeting, missing "You're getting this because" line, missing Unsubscribe line
### Step 6 · New pieces
1. `in` on strings
   - `"{{first_name}}" in "Hi {{first_name}},"`: predicted True, got True
   - `"{{first_name}}" in "Hi there,"`: predicted False, got False
2. `split` on a longer piece of text
   - `"[A](https://x) and [B](http://y)".split("](http")`: predicted ['[A', 's://x) and [B', '://y)'], got that
   - `len(...)` of that: predicted 3, got 3
3. `list.append`
   - `problems.append("too many links")` on an empty list: predicted ['too many links'], got that
4. `sys.exit`
   - `print("before")`, `sys.exit(1)`, `print("after")`: predicted "before" printed, "after" not, exit code 1; got that
