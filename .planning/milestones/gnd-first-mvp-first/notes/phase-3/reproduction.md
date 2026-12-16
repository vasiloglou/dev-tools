# Phase 3 reproduction

The independent review returned the exact marker GND3-244-19-56. Its verdict was CHANGES_REQUESTED. At cb7dfb2a I copied the eight Python examples, in order, from the review into a disposable project on beast-3, removing the surrounding Markdown indentation. I gave the installed dvtm process-phase script the arguments reader-audit --source subject.py --reader READER --consumer CONSUMER --format json. The example bodies remained data. Below each row gives the example number, READER, CONSUMER, exit code and the message or acceptance.

```text
1 read_tokens consume 1 subject.py:6 (read_tokens): regex call in structured reader
2 read_rows consume 1 subject.py:8 (read_rows): regex call in structured reader
3 parse_records check_records 0 accepted
4 parse_sections verify_record 0 accepted
5 parse_sections verify_record 0 accepted
6 parse_sections verify_record 0 accepted
7 parse_headings consume 0 accepted
8 parse_sections read_record 1 subject.py:6 (read_record): possible second parse of the reader body
```

F1 corresponds to examples 1 and 2. Both reject ordinary operations. F2 is example 3, which counts a type annotation. F3 covers 4 through 6, which accept a second parse after argument reordering, an earlier alias and a transformation. F4 is example 7, a compiled expression assigned by unpacking. F5 is example 8, a legitimate header split before reading the body. Each result contradicts the contract. The first and last are false refusals. The others miss violations.

## Repair at f32a60fc

On the preceding candidate, adding the regression tests alone gave 45 failed, 7 passed, 1058 deselected in 14.04s. With the repair the same eight review examples gave these results.

```text
1 read_tokens consume 0 accepted
2 read_rows consume 0 accepted
3 parse_records check_records 1 subject.py:6 (check_records): expected one direct call to parse_records
4 parse_sections verify_record 1 subject.py:6 (verify_record): possible second parse of the reader body
5 parse_sections verify_record 1 subject.py:7 (verify_record): possible second parse of the reader body
6 parse_sections verify_record 1 subject.py:9 (verify_record): possible second parse of the reader body
7 parse_headings consume 1 subject.py:6 (parse_headings): regex call in structured reader
8 parse_sections read_record 0 accepted
```

The audit now exposes --body-parameter for multi-input readers. Without an explicit selection, ambiguous inference refuses. Review the chosen parameter and the code around it. Dynamic indirection and equivalence of independently written algorithms remain outside the supported guarantee. The section reader itself was unchanged in this repair. The historical comparison against the frozen manifest was repeated with identical results.
