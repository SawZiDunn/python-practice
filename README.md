# Python Practice

Working notes and exercises for coding exams and interviews. Python is the main
language here, so this doubles as a reference for syntax, data types and idioms.

DSA is not the focus of this repo (it lives in its own repo) — `dsa/` holds only
the problems that came up alongside everything else.

## Exam papers
The original question papers, kept for reference alongside the solutions.

| File | Paper |
| --- | --- |
| [final_exam_20XX.pdf](exams/final_exam_20XX.pdf) | Final, closed book |
| [final_exam_2021_open_book.pdf](exams/final_exam_2021_open_book.pdf) | Final 2021, open book |
| [final_exam_sample.pdf](exams/final_exam_sample.pdf) | Final, sample paper |

## Fundamentals
[fundamentals/](fundamentals/) — intro-level drills, useful as a syntax refresher:
operators and `math`, number formatting (`%`, f-string, scientific), `ord`/unicode
escapes, `eval` and `type()` checks, input validation loops, `continue`/`break`,
nested-loop print patterns (stars, triangles, powers of two), grade branching,
`random` (dice tally, rock-paper-scissors), building a list from input.

## Python language & data types
| Folder / file | Contents |
| --- | --- |
| [python_basics/](python_basics/) | `global` vs. local scope, tuple unpacking, implicit `None` return |
| [animalfarm.py](animalfarm.py) | `nonlocal` and nested-function scope |
| [unpacking.py](unpacking.py), [unpacking1.py](unpacking1.py) | Sequence unpacking, `*args` |
| [decorators.py](decorators.py) | Decorator + wrapper function |
| [generator.py](generator.py) | Generator function with `yield` |
| [comprehensions/](comprehensions/) | List / dict / set comprehensions, `lambda`, `map`, `filter` |
| [strings/](strings/) | `str` slicing and step syntax, `split`/`strip`, plus string problems (anagram, substring search, longest common substring, char frequency, digit reversal, username building, 12/24-hour parsing) |
| [dicts_sets/](dicts_sets/) | Inverting dicts, duplicate values, composing mappings, ranking with `sorted` + `lambda` (incl. ties), lookup tables, a phonebook CRUD loop |
| [regular_expression/](regular_expression/) | `re` for validating, extracting and formatting |

## OOP
| Folder / file | Contents |
| --- | --- |
| [oop/](oop/) | Concept demos: abstraction, encapsulation, inheritance (+ `__init__`), overriding, polymorphism, class/static attributes, private attributes, getters/setters, operator overloading |
| [oop/exercises/](oop/exercises/) | Full exercise classes to practise on: bank/saving accounts, e-wallet, clock with validation, polynomial, linear & quadratic equations, `Rectangle2D` geometry, composition (person, department), and five `ABC` + `@abstractmethod` polymorphism sets |
| [sep/](sep/) | Software-engineering coursework: class diagrams, PlantUML, a bank model using ABCs, FastAPI apps (pydantic, Jinja2 templates, ZODB + bcrypt auth), an interview exercise |

## General coding problems
| Folder | Contents |
| --- | --- |
| [practice/](practice/) | Mixed drills: prime numbers, longest substring, pure functions, default-argument gotchas (incl. mutable default), CLI arguments, modules, formatting |
| [dsa/algorithms/](dsa/algorithms/) | Bubble sort, merging sorted lists, power set via bitmask, greedy change (notes + ATM), Newton's sqrt, list set-operations, index search, ISBN-10 check digit, iterative digit sum |
| [dsa/recursion/](dsa/recursion/) | Fibonacci (recursive vs. iterative), power, GCD, list reverse/member, expression-tree counting, subset-sum backtracking, cartesian product |

## Files, I/O and data formats
| Folder | Contents |
| --- | --- |
| [file_handling/](file_handling/) | Read/write basics, CSV sorting with `DictReader`, find-and-replace with `try/except`, `pickle` round trip (binary modes, pickle vs. json), building an animated GIF with PIL |
| [json-generator/](json-generator/) | Building and dumping JSON |
| [temperature_difference/](temperature_difference/) | Parsing numbers out of a text file |

## Testing
| Folder | Contents |
| --- | --- |
| [testing/](testing/) | `pytest` unit tests for a spellcheck module |

## Other
| Folder | Contents |
| --- | --- |
| [hw09/](hw09/) | PyScript/Pyodide food-ordering app in the browser |
