# python-practice — notes for agents

Personal practice repo for coding exams and interviews, in Python. It doubles as
a reference for Python syntax, data types and idioms. It is **study material, not
a project**: there is no build, no entry point and no test suite (one exception:
`testing/`). Nothing here imports anything else here, so each file stands alone.

Dedicated DSA work lives in a **separate repo**. `dsa/` here holds only the
problems that happened to come up in coursework — don't grow it into a full
DSA collection.

## Layout

| Path | Origin | Contents |
| --- | --- | --- |
| `fundamentals/` | course | 23 intro drills: operators, `math`, number formatting (`%`, f-string, scientific), `ord`/unicode, `eval` + `type()`, input-validation loops, `continue`/`break`, nested-loop print patterns, grade branching, `random` |
| `python_basics/` | course | Language semantics only: `global` vs local scope, tuple unpacking, implicit `None` return |
| `strings/` | course | `str` slicing/stepping, `split`/`strip`, and string problems (anagram, substring search, longest common substring, char frequency, digit reversal, username building, 12/24-hour parsing) |
| `dicts_sets/` | course | Inverting dicts, duplicate values, composing mappings, ranking with `sorted` + `lambda` (incl. tie handling), lookup tables, phonebook CRUD |
| `dsa/algorithms/` | course | Bubble sort, merge, power set via bitmask, greedy change, Newton's sqrt, list set-ops, index search, ISBN-10 check digit |
| `dsa/recursion/` | course | Fibonacci, power, GCD, list reverse/member, expression-tree counting, subset-sum backtracking, cartesian product |
| `oop/` | pre-existing | One concept per file: abstraction, encapsulation, inheritance, overriding, polymorphism, class/static attributes, getters/setters, operator overloading |
| `oop/exercises/` | course | 20 fuller exercise classes to practise on: accounts, e-wallet, clock, polynomial, equations, geometry, composition, five `ABC` sets |
| `exams/` | course | The three original exam PDFs (questions only; solutions are the files above) |
| `file_handling/` | mixed | Read/write basics, CSV with `DictReader`, `pickle` round trip and find-and-replace with `try/except` (course), plus a PIL GIF builder (pre-existing) |
| `comprehensions/`, `regular_expression/`, `practice/`, `json-generator/`, `temperature_difference/`, `testing/`, `hw09/`, `sep/`, and the root-level `animalfarm.py` / `decorators.py` / `generator.py` / `unpacking*.py` | pre-existing | Owner's earlier material — comprehensions, `re`, mixed drills, JSON, pytest, a PyScript app, and SE coursework (FastAPI, UML) |

"course" = moved here from the `SE-kmitl-python` repo on 2026-12-07, with
`lab_NN/noX.py` names replaced by descriptive ones. Original paths are
recoverable from that repo's history (commit `395a0d1`) if provenance matters.

## Conventions

- **Don't rewrite the solutions.** These are the owner's own answers, kept as a
  record of how they solved things. Fix a file only when asked.
- **Preserve the inline comments.** Many files carry the owner's study notes and
  commented-out alternative approaches. These are the point of the file, not
  clutter — never tidy them away.
- **No GUI code.** `turtle` and `tkinter` material was deliberately removed as
  useless for interviews; don't reintroduce either. (`practice/turtle_sq.py` is
  the owner's own and predates that cleanup.)
- **Stdlib only** in the study folders. Third-party deps appear only in
  pre-existing corners: `sep/` (FastAPI, pydantic, bcrypt, ZODB), `testing/`
  (pytest), `hw09/` (PyScript/Pyodide, browser-only), `file_handling/image_animation.py` (PIL).
- New material goes in the folder matching its **topic**, with a descriptive
  `snake_case` filename.

## Gotchas

- Only 1 of 89 course files uses an `if __name__ == "__main__"` guard. The rest
  run their demo at import time, so **importing a file executes it** — read files
  instead of importing them, and expect top-level `print()` output.
- 25 of the 89 course files call `input()` and will block on stdin (41 repo-wide). Feed them input rather than
  running them bare: `echo "42" | python3 fundamentals/grade_from_score.py`.
- Several near-duplicate pairs are **known and intentional** — the owner is
  reviewing them and chose to keep both for now. Don't "deduplicate" them:
  - `dsa/algorithms/sum_digits_iterative.py` ↔ `dsa/recursion/sum_digits.py`
  - `dsa/algorithms/route_distance_iterative.py` ↔ `dsa/recursion/route_distance.py`
  - `dsa/algorithms/find_member_positions.py` ↔ `find_word_positions.py`
  - `dsa/algorithms/atm_note_breakdown.py` ↔ `greedy_change.py`
  - `strings/reverse_four_digit_validated.py` ↔ `strings/reverse_number.py`
  - `oop/exercises/clock_ticking.py` ↔ `clock_with_validation.py`
  - the five `oop/exercises/abstract_*.py` all drill the same `ABC` pattern
- `fundamentals/` vs `python_basics/` is a thin split (intro drills vs. language
  semantics). Worth merging at some point; ask before doing it.
- `oop/get&set.py` has `&` in its name, so it can't be imported as a module.
- `file_handling/pickle_serialization.py` is the only file here **not** written by
  the owner: it was distilled from a course script whose pickle logic was buried
  in a tkinter file-dialog UI.
- The repo has unrelated uncommitted work in `sep/` — leave it alone.
