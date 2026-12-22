# CSA0609 – Design and Analysis of Algorithms – Assignment 1 (CO1)

Design, Analyse and Validate an Efficient Strategy for Computing Compound Growth in a Banking System

| | |
|---|---|
| **Name** | Saai Vardhan D |
| **Register Number** | 192525205 |
| **Course** | CSA0609 – Design and Analysis of Algorithms (Slot B) |
| **Faculty** | Manikandan Muthaiyan |
| **Report** | [REPORT.md](REPORT.md) (also submitted as a Word document) |

## Environment used

| Item | Value |
|---|---|
| Machine for the runs in `outputs/` | Cloud Linux sandbox |
| OS | Ubuntu 24 |
| Python | 3.12.3 |
| Libraries | NumPy 2.5.4, Matplotlib 3.11.2 (everything else is the standard library) |

Install the libraries:

    pip install -r requirements.txt

## Repository layout and how to run each task

| Folder | Task | Command |
|---|---|---|
| `Task01/` | Algorithms and correctness (inferred task) | `sh Task01/run.sh` |
| `Task02/` | Basic operation (2 marks) | `sh Task02/run.sh` |
| `Task03/` | Mathematical analysis of the iterative algorithms (inferred task) | `sh Task03/run.sh` |
| `Task04/` | Recurrences, Master Theorem and substitution (inferred task) | `sh Task04/run.sh` |
| `Task05/` | Validation for n = 10 to 1,000,000 (inferred task) | `sh Task05/run.sh` |
| `Task06/` | Design Challenge: 200,000 requests per hour, n up to 600 | `sh Task06/run.sh` |

`common/common.py` holds all the algorithms (brute force, recursions, binary exponentiation, table of powers). Each task writes to its own `outputs/` folder. Timings depend on the computer, so they may differ slightly from the report.

## Notes
Only Task 2 and the Design Challenge are worded in the assignment sheet I used; the other tasks are inferred from the CO1 coverage and the scenario.
