Totient quotients
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic --untrusted note.tex with Tectonic 0.17.0 or run
pdflatex note.tex twice. The bibliography is in note.tex.

Run python3 check.py with Python 3.9 or newer and assertions enabled.
It checks the worked example and 35 distinct reduced fractions i/j
with 1 <= i,j <= 7 for each of the three printed exponent choices.
It computes the totients by factorization and checks the inclusion
of prime divisors. The all-input proof is in Section 2.
The Lean declarations linked in Section 2 cover the exponents (3,5,2,2).
Theorem 1 in Section 1 gives the criterion used by the construction.
The checker also counts coprime integers directly and tests (1) on
every pair 1 <= m,n <= 24 with each prime of n dividing m, for
(3,5,2,2), (3,11,4,2), (1,4,3,3) and (2,6,2,2).
