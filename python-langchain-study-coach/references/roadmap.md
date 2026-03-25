# Python -> LangChain Learning Roadmap

Goal: let the learner progress phase by phase until they can roughly read LangChain tutorials, example code, and common source-level patterns without everything feeling like magic.

## Phase 1: Python data and control flow

- Goal: read and write small Python scripts with variables, basic types, conditionals, loops, and indentation.
- Topics: `int`, `float`, `str`, `bool`, `if/elif/else`, `for`, `while`, input/output, type conversion.
- Exit criteria:
  - explain what a variable stores
  - use conditionals and loops without indentation errors
  - convert between `str`, `int`, and `float` safely
- LangChain link: before reading a framework, the learner must be comfortable reading the plain Python around it.

## Phase 2: Functions, modules, files, and exceptions

- Goal: break code into reusable functions and modules, then read and write files safely.
- Topics: `def`, parameters, return values, imports, `with open(...)`, JSON basics, `try/except/finally`.
- Exit criteria:
  - write a function that returns data instead of only printing
  - split logic across two files with `import`
  - read and write text or JSON files
  - catch predictable input errors with `try/except`
- LangChain link: framework code is mostly modules, functions, config files, and guarded I/O.

## Phase 3: Core data transformations

- Goal: transform lists, dictionaries, and strings confidently.
- Topics: lists, dictionaries, sets, tuples, comprehensions, slicing, string methods, JSON-shaped data.
- Exit criteria:
  - iterate through nested lists/dicts without losing track of structure
  - use list or dict comprehensions where they simplify code
  - summarize or reshape data from one structure into another
- LangChain link: prompts, messages, metadata, and tool outputs are usually just transformed Python data structures.

## Phase 4: Classes and reusable abstractions

- Goal: read and write class-based code without confusion about state and methods.
- Topics: classes, `__init__`, instance attributes, instance methods, composition, basic inheritance.
- Exit criteria:
  - explain what `self` refers to
  - create a small class that stores state and exposes methods
  - read a simple class and trace how data moves through it
- LangChain link: most framework APIs expose configurable classes, not only loose functions.

## Phase 5: Intermediate Python used by frameworks

- Goal: become comfortable with the Python features that often make library code feel dense.
- Topics: decorators, `*args` and `**kwargs`, iterators, generators, context managers, `typing`, `dataclass`.
- Exit criteria:
  - explain the difference between `return` and `yield`
  - read a decorator and describe how it wraps another function
  - read type hints without treating them as syntax noise
  - recognize when a `dataclass` is being used as a data container
- LangChain link: framework code often leans on typing, wrappers, and iterator-style flows.

## Phase 6: Project literacy and application plumbing

- Goal: understand how real Python apps are packaged, configured, tested, and wired to external services.
- Topics: package layout, virtual environments, `pip`, environment variables, HTTP/JSON basics, logging, pytest, sync vs async basics.
- Exit criteria:
  - explain the difference between a script file and a package module
  - load config from environment variables instead of hardcoding secrets
  - read a small API call flow and understand request/response handling
  - recognize when code is async and what `await` means at a high level
- LangChain link: real LLM apps combine packages, network calls, config, and testable glue code.

## Phase 7: LangChain reading bridge

- Goal: map plain Python concepts onto common LangChain concepts and read simple examples end to end.
- Topics: prompt templates, message objects, runnable pipelines, output parsing, retrieval role, callback/tracing role, reading docs alongside code.
- Exit criteria:
  - explain a simple prompt -> model -> parser flow in plain Python terms
  - read a basic LangChain example and identify inputs, transforms, and outputs
  - locate where configuration, prompt text, model invocation, and parsing happen
  - explain what part is "just Python" and what part is "framework API"
- LangChain link: this phase is the finish line for the current roadmap.

## Pacing rules

- Advance only when the learner can meet most of the current phase exit criteria.
- Compress or skip earlier phases if the learner's existing code clearly demonstrates competence.
- Every active phase should produce `教学.md`, `练习.md`, and `学习进度.md`.
- Keep every session explicit about why the current topic matters for reading LangChain later.
