**SAVEETHA SCHOOL OF ENGINEERING, SIMATS**

**CSA0609 – DESIGN AND ANALYSIS OF ALGORITHMS**

**ASSIGNMENT 1 (CO1)**

Design, Analyse and Validate an Efficient Strategy for Computing
Compound Growth in a Banking System

| **Field**       | **Details**                                                           |
|-----------------|-----------------------------------------------------------------------|
| Name            | Saai Vardhan D                                                        |
| Register number | 192525205                                                             |
| Programme       | B.Tech AIML                                                           |
| Course          | CSA0609 – Design and Analysis of Algorithms (assignment sheet: CSA06) |
| Slot            | B                                                                     |
| Term            | HS1 Dec – Mar 2027 (UG)                                               |
| Faculty         | Manikandan Muthaiyan                                                  |
| Total marks     | 50                                                                    |
| Submission date |                                                                       |

# Scope and Summary

**Method note: the assignment sheet I used contains the scenario, the
Design Challenge and the full wording of Task 2 (2 marks) only. Tasks 1,
3, 4, 5 and 6 below are inferred from the CO1 coverage (asymptotic
analysis, mathematical analysis, recurrences, Master Theorem,
substitution) and from the scenario; task numbers and marks other than
Task 2 may differ from your sheet. The Design Challenge is Task 6.**

All numbers in this report come from programs in the task folders and
were produced in a Python program on a Linux sandbox. The growth factor
g = 1.005 and the deposit amounts are the examples from the scenario or
invented.

Result in short: brute force needs n − 1 multiplications, which is
999,999 for n = 1,000,000. Binary exponentiation needs only 25 for the
same n (between ⌊log₂ n⌋ and 2⌊log₂ n⌋), so its cost is Θ(log n). Two
practical limits matter more than the multiplication count at n =
1,000,000: the answer for g = 1.005 overflows a double-precision float
(about 1.15 × 10²¹⁶⁶), and binary exponentiation has a larger rounding
error than brute force. For the Design Challenge (n ≤ 600, one g a
month) I recommend MODIFYING the design: keep binary exponentiation as
the general method and add a table of g¹…g⁶⁰⁰ built once a month in high
precision.

# Task 1 – Propose and Justify the Algorithms (inferred task)

Problem: given a real g \> 1 and an integer n ≥ 1, compute gⁿ; the
customer’s value is P × gⁿ. Input size is n (the number of periods); the
bank also cares about how the work grows when n goes from 10 to
1,000,000.

**Table 1: Proposed algorithms**

| **ID** | **Algorithm**         | **Idea**                                                              | **Design technique**                 |
|--------|-----------------------|-----------------------------------------------------------------------|--------------------------------------|
| A      | Brute force loop      | r = g; repeat n − 1 times: r = r × g                                  | Brute force / decrease by one        |
| B      | Recursion, n − 1      | gⁿ = gⁿ⁻¹ × g                                                         | Decrease and conquer, depth n        |
| C      | Halving, two calls    | gⁿ = g^⌊n/2⌋ × g^⌈n/2⌉, both computed separately                      | Divide and conquer (without reuse)   |
| D      | Halving, one call     | h = g^⌊n/2⌋; gⁿ = h × h, times g when n is odd                        | Divide and conquer with reuse        |
| E      | Binary exponentiation | Scan the bits of n from the top: square, and multiply by g on a 1-bit | Iterative form of D                  |
| F      | Table of powers       | Precompute g¹…g^N once; answer each request by lookup                 | Preprocessing (space–time trade-off) |

Correctness: algorithm A keeps the invariant “after i passes r =
g^(i+1)”; B and C are correct by induction on n using gⁿ = gⁿ⁻¹g and
g^(a+b) = gᵃgᵇ. For E the invariant is: after the leading k bits of n
have been processed, r = g^(the number formed by those bits). Squaring
doubles the exponent and a 1-bit adds one, so at the end r = gⁿ. The
program checks the invariant for every n from 1 to 299 with g = 3 and
compares all five algorithms with the exact integer 3ⁿ for n up to 200:
all matched. For g = 1.005 all algorithms agreed with exact 120-digit
arithmetic to a relative error below 2 × 10⁻¹⁴ for n ≤ 400.

# Task 2 – Identify the Basic Operation (2 marks)

Basic operation for every algorithm: one multiplication of two real
numbers (r × g, h × h or a × b). It is the only arithmetic done on the
data, and everything else (loop counter, comparison, recursion call, bit
test) happens a number of times proportional to it.

**Table 2: Basic operation of each algorithm**

| **Algorithm**           | **Where it occurs**                                                       | **Why it is suitable**                                                                          | **How the count changes with n**                                                |
|-------------------------|---------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| A Brute force           | Inside the loop body, once per pass                                       | Executed in the innermost loop; loop bookkeeping is one step per multiplication                 | Exactly n − 1; linear growth                                                    |
| B Recursion n − 1       | After each return: v × g                                                  | The only arithmetic; calls are one per multiplication, but also use stack space                 | Exactly n − 1; recursion depth also n                                           |
| C Halving, two calls    | Once at every internal node of the recursion tree (a × b)                 | Counting nodes of the tree is a count of multiplications                                        | Exactly n − 1 (a binary tree with n leaves has n − 1 internal nodes)            |
| D / E Halving or binary | h × h once per level; r × g only when the bit is 1                        | The only arithmetic; the number of levels is the bit length of n                                | Between ⌊log₂ n⌋ and 2⌊log₂ n⌋; grows by about one step each time n doubles     |
| F Table                 | Build: p × g for each entry. Request: one array access, no multiplication | Build cost counted once; a lookup does not multiply, so its basic operation is the array access | Build: N − 1 multiplications for N entries (independent of n); lookup: constant |

**Table 3: Multiplications counted and time measured (best of 7 runs)**

| **Algorithm and n**        | **Multiplications** | **Time (µs)** | **Nanoseconds per multiplication** |
|----------------------------|---------------------|---------------|------------------------------------|
| A brute force loop n=100   | 99                  | 1.69          | 17.0                               |
| A brute force loop n=900   | 899                 | 23.26         | 25.9                               |
| B recursion, n-1 n=100     | 99                  | 5.25          | 53.1                               |
| B recursion, n-1 n=900     | 899                 | 83.05         | 92.4                               |
| C halving, two calls n=100 | 99                  | 10.52         | 106.3                              |
| C halving, two calls n=900 | 899                 | 96.83         | 107.7                              |
| D halving, one call n=100  | 8                   | 0.59          | 74.0                               |
| D halving, one call n=900  | 12                  | 0.81          | 67.9                               |
| E binary iterative n=100   | 8                   | 0.41          | 51.5                               |
| E binary iterative n=900   | 12                  | 0.48          | 40.3                               |

Relation to behaviour: time per multiplication is roughly steady for one
algorithm (about 17–26 ns for the loop, about 100 ns for the two-call
recursion, which also pays for 2 calls per multiplication), so the count
of multiplications predicts how running time scales with n, while the
constant differs between algorithms. The B recursion rises from 53 to 92
ns when going from n = 100 to n = 900 because deep stacks cost more.
Caveat: a multiplication costs about the same only for fixed-size
floats. In exact arithmetic its cost grows with the number of digits (73
ns at 20 digits against 2.2 ms at 20,000 digits in this program), so for
exact big-number work the count of multiplications is no longer enough
and bit complexity is needed.

# Task 3 – Mathematical Analysis of the Iterative Algorithms (inferred task)

Algorithm A. The loop runs for i = 1 to n − 1, so M(n) = Σ 1 (i = 1…n−1)
= n − 1. This is Θ(n): for n ≥ 2, ½n ≤ n − 1 ≤ n, so c₁ = ½ and c₂ = 1
satisfy the definition. Best, worst and average are the same because the
count does not depend on the data.

Algorithm E. If n has L bits, the loop runs L − 1 = ⌊log₂ n⌋ times and
does one squaring per pass, plus one extra multiplication for every
1-bit after the leading one. So M(n) = ⌊log₂ n⌋ + (s(n) − 1), where s(n)
is the number of 1-bits in n. Since 1 ≤ s(n) ≤ L: best case ⌊log₂ n⌋ (n
= 2ᵏ), worst case 2⌊log₂ n⌋ (n = 2ᵏ − 1). For n ≥ 2, ½log₂ n ≤ ⌊log₂ n⌋
≤ M(n) ≤ 2log₂ n, so M(n) ∈ Θ(log n). Average: over all L-bit numbers
each of the L − 1 lower bits is 1 half the time, giving (L − 1) + (L −
1)/2 = 1.5(L − 1); the program’s averages (4.5, 10.5, 16.5, 22.5 for 4,
8, 12, 16 bits) agree.

**Table 4: Multiplications for the four values of n in the scenario**

| **n**     | **Brute force n − 1** | **Binary exact** | **Binary best** | **Binary worst** |
|-----------|-----------------------|------------------|-----------------|------------------|
| 10        | 9                     | 4                | 3               | 6                |
| 1,000     | 999                   | 14               | 9               | 18               |
| 100,000   | 99,999                | 21               | 16              | 32               |
| 1,000,000 | 999,999               | 25               | 19              | 38               |

Checks run by the program: all formulas matched the counters for every n
from 1 to 100,000 (binary) and 1 to 2,999 (brute force); the best and
worst cases occur exactly at 2ᵏ and 2ᵏ − 1.

<img src="report_assets/media/image1.png"
style="width:6.3in;height:3.78in" />

Figure 1: Multiplications against n (log scales); brute force is a
straight line of slope 1, binary exponentiation is almost flat

# Task 4 – Recurrences, Master Theorem and Substitution (inferred task)

- B: T(n) = T(n − 1) + 1, T(1) = 0. Backward substitution: T(n) = T(n
  − 2) + 2 = … = T(n − k) + k; at k = n − 1, T(n) = n − 1 ∈ Θ(n). The
  Master Theorem does not apply to this “subtract” form.

- C: T(n) = 2T(n/2) + 1. Here a = 2, b = 2, f(n) = Θ(n⁰), so d = 0 \<
  log_b a = 1: Master Theorem case 1, T(n) ∈ Θ(n). Exact solution n − 1.

- D/E: T(n) = T(n/2) + Θ(1). Here a = 1, b = 2, d = 0 = log_b a: case 2,
  T(n) ∈ Θ(n⁰ log n) = Θ(log n).

**Table 5: Master Theorem applied by the program (the last two rows are
for contrast, not algorithms in this task)**

| **Recurrence**                            | **a, b, d** | **Case** | **Result**       |
|-------------------------------------------|-------------|----------|------------------|
| T(n)=2T(n/2)+1                            | a=2,b=2,d=0 | 1        | Theta(n^1)       |
| T(n)=T(n/2)+1                             | a=1,b=2,d=0 | 2        | Theta(n^0 log n) |
| T(n)=2T(n/2)+n (for contrast: merge sort) | a=2,b=2,d=1 | 2        | Theta(n^1 log n) |
| T(n)=T(n/2)+n (for contrast)              | a=1,b=2,d=1 | 3        | Theta(n^1)       |

Substitution method for D (worst case T(n) = T(⌊n/2⌋) + 2, T(1) = 0).
Guess: T(n) ≤ 2⌊log₂ n⌋. Base: T(1) = 0 = 2⌊log₂ 1⌋. Step: assume it for
all smaller values; then T(n) ≤ 2⌊log₂⌊n/2⌋⌋ + 2 = 2(⌊log₂ n⌋ − 1) + 2 =
2⌊log₂ n⌋. The guess holds, and it is attained when n = 2ᵏ − 1.

<img src="report_assets/media/image2.png"
style="width:6.3in;height:2.38in" />

Figure 2: Recursion trees for n = 32: two calls create n − 1 internal
nodes; one call creates a single chain

Verification: the exact recurrences, solved by the program, equal the
counters of the real algorithms for every n tested (T(n)=T(n-1)+1 equals
counter: yes; T(n)=T(floor n/2)+T(ceil n/2)+1 equals counter: yes;
T(n)=T(floor n/2)+1+(n odd) equals counter: yes; T_two(n)=n-1: yes;
T_one(n)\<=2 floor(log2 n) (substitution claim): yes). Recursion depth
also matters in practice: for n = 1,000,000 algorithm B needs 1,000,000
nested calls and exceeds the default Python limit, while C and D need
only 20.

# Task 5 – Validation for n = 10, 1,000, 100,000 and 1,000,000 (inferred task)

**Table 6: Multiplications / time (the timer resolves about 1 µs, so
very small times are shown as the minimum)**

| **Algorithm**        | **n = 10**   | **n = 1,000**  | **n = 100,000**         | **n = 1,000,000**       |
|----------------------|--------------|----------------|-------------------------|-------------------------|
| A brute force loop   | 9 / 0.001 ms | 999 / 0.026 ms | 99,999 / 2.863 ms       | 999,999 / 29.011 ms     |
| B recursion, n-1     | 9 / 0.001 ms | 999 / 0.094 ms | fails (recursion depth) | fails (recursion depth) |
| C halving, two calls | 9 / 0.001 ms | 999 / 0.108 ms | 99,999 / 10.754 ms      | 999,999 / 108.763 ms    |
| D halving, one call  | 4 / 0.001 ms | 14 / 0.001 ms  | 21 / 0.001 ms           | 25 / 0.002 ms           |
| E binary iterative   | 4 / 0.001 ms | 14 / 0.001 ms  | 21 / 0.001 ms           | 25 / 0.001 ms           |

**Table 7: Value of the growth factor**

| **n**     | **Exact value of 1.005ⁿ** | **Binary exponentiation in float** | **log₁₀** |
|-----------|---------------------------|------------------------------------|-----------|
| 10        | 1.051140e+0               | 1.051140e+00                       | 0.022     |
| 1,000     | 1.465756e+2               | 1.465756e+02                       | 2.166     |
| 100,000   | 4.038087e+216             | 4.038087e+216                      | 216.606   |
| 1,000,000 | 1.152807e+2166            | inf                                | 2166.062  |

Finding 1 – overflow. At n = 1,000,000 the true value is about 10²¹⁶⁶,
beyond the largest double (about 1.8 × 10³⁰⁸), so every float algorithm
returns infinity however fast it is. Work with logarithms (n·ln g),
high-precision decimals, or cap the simulation horizon; a real savings
scheme would not grow by 10²¹⁶⁶, so such a simulation is a test of the
system and not a customer figure.

**Table 8: Relative error against 120-digit exact arithmetic**

| **n**   | **Brute force** | **Binary exponentiation** | **Library pow (g \*\* n)** |
|---------|-----------------|---------------------------|----------------------------|
| 10      | 1.4e-16         | 5.7e-16                   | 6.7e-17                    |
| 100     | 2.3e-16         | 3.5e-15                   | 3.7e-17                    |
| 1,000   | 1.4e-15         | 1.2e-14                   | 4.1e-17                    |
| 10,000  | 3.1e-16         | 2.3e-13                   | 3.2e-17                    |
| 100,000 | 1.7e-14         | 3.2e-12                   | 5.6e-17                    |

Finding 2 – accuracy. Binary exponentiation is much faster but less
accurate: squaring doubles the relative error already present, so early
rounding errors are magnified, and the error was 3.2e-12 at n = 100,000
against 1.7e-14 for brute force. The library routine is accurate to
about 5 × 10⁻¹⁷ because it works with extra precision internally. For
money this is harmless: for a deposit of 100,000 at n = 1,000 both
methods give 14,657,562.56 to the cent.

<img src="report_assets/media/image3.png"
style="width:6.5in;height:2.45556in" />

Figure 3: Running time and accuracy against n

Conclusion for a single request: use algorithm E (or D). Algorithm B
should not be used for large n because of its recursion depth; C does as
much work as brute force.

# Task 6 – Design Challenge: 200,000 Requests per Hour, n ≤ 600, One g per Month

Workload: 200,000 / 3,600 = 55.6 requests per second, 144,000,000
requests in a 30-day month, n from 1 to 600 (assumed uniform), same g
all month. Preprocessing is included in the analysis below, as the
assignment requires.

**Table 9: Comparison for the Design Challenge**

| **Design**                      | **Preprocessing**                  | **Multiplications per request** | **Per hour (200,000 requests)**    | **Measured seconds per hour of requests** |
|---------------------------------|------------------------------------|---------------------------------|------------------------------------|-------------------------------------------|
| Original: brute force           | None                               | 299.6 on average                | 59,926,654                         | 1.25                                      |
| Original: binary exponentiation | None                               | 10.75 on average (worst 16)     | 2,150,633                          | 0.099                                     |
| Modified: table g¹…g⁶⁰⁰         | 599 multiplications once per month | 0 (array lookup)                | 599 for the whole month, then none | 0.009                                     |

<img src="report_assets/media/image4.png"
style="width:6.5in;height:2.45556in" />

Figure 4: Cost per hour and cost per request for n between 1 and 600

- Break-even: building the table costs 599 multiplications; binary
  exponentiation costs 10.8 on average, so the table pays for itself
  after about 56 requests, which arrive in about one second.

- Memory: 601 doubles = 4,808 bytes. Build time: 0.56 ms.

- Accuracy: built with 120-digit arithmetic and rounded to double, the
  table has a maximum relative error of 1.1e-16, against 1.3e-15 if
  built by repeated float multiplication and 2.5e-14 when binary
  exponentiation is used for every request. The table is therefore also
  the most accurate option.

- If demand favours short durations (assumed here: 80% of requests have
  n ≤ 60), the average cost falls to 83.2 (brute force) and 6.9
  (binary), but the table remains cheapest.

Decision: MODIFY. Be honest about the size of the gain: 55.6 requests
per second is a light load, and even brute force handled an hour of
requests in about 1.2 seconds in this test, so the original design would
also have coped. The change is worth making because it removes about 60
million multiplications per hour, gives the best accuracy and constant
response time, and costs 4.8 KB and 599 multiplications a month. A full
redesign is not needed.

- Keep binary exponentiation for any request with n \> 600 and for a new
  g before the table is ready.

- Store the table with its g and rebuild it when g changes (once a
  month); a request with a different g must never read an old table.

- Validate n (1 to 600) before lookup; round the final amount P × gⁿ to
  the smallest currency unit only once, at the end.

- The decision would change if g changed per customer (then there is
  nothing to share), or if the n limit grew to millions; a table of 10⁶
  doubles is 8 MB, still possible, but its build cost of about 10⁶
  multiplications would then need to be justified against the number of
  requests.

# Conclusion

Brute force is Θ(n), binary exponentiation is Θ(log n), and the Master
Theorem, backward substitution and exact counts all agree. At n =
1,000,000 the practical problems are overflow and rounding, not speed.
For the bank’s request pattern, a monthly table built in high precision
on top of binary exponentiation is the best design.

# Appendix – Key Code (complete programs are in the task folders)

## Binary exponentiation (algorithm E)

def binary_iter(g, n):  
"""E. Binary (square-and-multiply) exponentiation, scanning bits left to
right."""  
r, m = g, 0  
for bit in bin(n)\[3:\]:  
r \*= r; m += 1  
if bit == '1': r \*= g; m += 1  
return r, m

## Table of powers (algorithm F)

def build_table(g, nmax=600, exact=True):  
"""F. Precompute g^1..g^nmax once. exact=True builds with 120-digit
arithmetic then rounds to float."""  
if exact:  
d = Decimal(g); t = \[0.0\]; p = Decimal(1)  
for \_ in range(nmax): p \*= d; t.append(float(p))  
return t  
t = \[1.0\]  
for \_ in range(nmax): t.append(t\[-1\] \* g)  
return t
