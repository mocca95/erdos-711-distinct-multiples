# Distinct multiples in translated intervals

**Partial results on [Erdős problem 711](https://erdosproblemaday.com/problem/711).**
Tony Montero Canete · 23 December 2026

[Read the complete collection with bookmarks (PDF, 28 pages)](output/pdf/erdos-711.pdf)

Write $f(n,m)$ for the least integer $L$ for which the open interval
$(m,m+L)$ contains pairwise distinct integers $a_1,\dots,a_n$ with
$k\mid a_k$. Set $F(n)=\max_m f(n,m)-1$ and define $h_{\mathbb P}(n)$
analogously for primes up to $n$. The conjecture $F(n)\le n^{1+o(1)}$
remains open. All four notes are drafts for mathematical review.

## Upper bound

[Distinct multiples at moderate starting points](output/pdf/moderate.pdf) · [LaTeX](moderate.tex)

For fixed $0<\xi<1/3$ and every $0\le m\le\exp(n^\xi)$ we obtain

$$ f(n,m)\le n^{1+\max\{\xi,1/(5-\alpha)\}+o(1)}, $$

where $\alpha$ is the largest real root of $z^3-4z+2=0$. At $\xi=1/4$
this replaces the exponent $1.313093\ldots$ in
[Shin's Theorem 2](https://github.com/La5u/erdos-711) by $1.300763\ldots$.
The new step uses primes dividing a point as auxiliary pivots even when
their progressions were absent from the chosen family. The estimate for
moduli with two large prime factors holds for every translate.

For unrestricted starts, let $\Lambda$ and $\theta$ be the limsup
exponents of $F(n)/n$ and $h_{\mathbb P}(n)/n$, respectively.
Theorem 4 proves $\theta\le\Lambda\le\max(\theta,(\sqrt{13}-3)/2)$.
Thus $\Lambda=\theta$ whenever $\theta\ge0.3027756377\ldots$.
This comparison alone does not reduce the unconditional upper exponent $4/3$.

## Comparing the two exponents

[Comparing distinct multiples for primes and general moduli](output/pdf/fibres.pdf) · [LaTeX](fibres.tex)

For $0\le\theta\le\rho=(\sqrt{13}-3)/2$ the new comparison is

$$
\Lambda\le\max\left\{\frac{1+(\alpha-1)\theta}{4},\quad
\sup_{a\in\mathbb Z_{\ge1}}
\frac{a(1+a\theta)}{a^2+(3+\theta)a+4-2\theta}\right\}.
$$

This improves the combination of the earlier comparison and
[Davis's transfer](https://itsdavis.com/solved-conjectures/results/erdos-711-distinct-multiples/transfer/)
throughout $1/(9-\alpha)<\theta<\rho$. For example, a prime bound with
$\theta=1/4$ would give $\Lambda<0.292196$. The argument uses two consecutive
divisor moments for one large prime and the smallest degrees seen on a
positive proportion of incidences for two large primes.

## A necessary configuration at the upper exponent

[Long sequences of projections from prime progressions](output/pdf/paths.pdf) · [LaTeX](paths.tex)

If $\Lambda=1/3$, a single collection of prime progressions of length
$L$ must produce many families of lines. At fixed $H\ge2$ there must be
at least $L^{4-o(1)}$ differences $d$ with $L^{3-o(1)}$ lines each.
Each family takes at most $L^{2+o(1)}$ values per time $1\le j\le H$.
Each line $x+jhp$ has a partner $x+jkq$ at signed distance $jd$, and
all prime labels $p,q$ in a family are distinct. Theorem 1 gives
quantitative bounds when $H$ grows as a power of $L$.

The conditional test in Corollary 3 allows the exceptional differences
to depend on the chosen progressions. Proposition 4 shows that choosing
the exceptions in advance would recover the unrestricted integer
projection inequality for fixed $H$. This is an obstruction to simplifying
the test. The test itself has not been proved.

## Lower bound

[Long intervals without distinct prime multiples](output/pdf/centered.pdf) · [LaTeX](centered.tex)

Let $X=\log n$, $c=(\log 2)/2$, $\rho=\log(4/3)/\log 2$ and let $r$
be the largest integer with $\sum_{i\le r}(\log p_i-c)\le X$, where
$p_i$ is the $i$th prime. The first theorem gives

$$ \log(h_{\mathbb P}(n)/n)\ge c r+
(c/\rho+o(1))X^\rho/(\log X)^2. $$

This refines the leading term of [Chen and Korsky, Theorem 1.3](https://arxiv.org/abs/2607.26450v2).
Allowing the indices of a progression to be negative lets the modulus
exceed $n$. Combining prime powers gives an unbounded factor over all
squarefree moduli in the sufficient test of Lemma 2. Theorem 4 gives a
stronger bound. Proposition 5 limits that test for arbitrary residue maps.

## Reproduction

Run the following commands with Python 3.10 or later and standard LaTeX
with pdfLaTeX, Latin Modern and microtype. The checks need no third-party packages. To assemble the single bookmarked PDF, install pypdf 6 in the active Python environment and run `make collection`. The individual papers and all tests can be reproduced separately.

~~~sh
make check > actual.txt
diff -u checks.txt actual.txt
make -B paper
~~~

- [local_checks.py](local_checks.py) enumerates random-map choices exactly
  for small prime powers and products. All slopes are checked separately.
- [check.py](check.py) compares modular projections with actual CRT translates,
  tests the high-digit construction and certifies finite interval lengths.
- [upper_checks.py](upper_checks.py) checks the arithmetic of the exponent
  and a mixed incidence count with auxiliary pivots. It includes a test with
  disjoint sets of rows and pivots.
- [continuation_checks.py](continuation_checks.py) checks consecutive moments,
  the two-prime encoding and six path counts. The finite configurations
  test the counting identities. They are not asymptotic Hall obstructions.
- [checks.txt](checks.txt) records the output. [RESEARCH.md](RESEARCH.md)
  contains sources, discarded approaches, review notes and the remaining problem.

The tests cover finite instances and algebraic identities. The proofs of
the asymptotic statements are in the manuscripts.

### A finite certificate

At $n=2^{256}$, the tests give $h_{\mathbb P}(n)>501583n$.
One can check this using Lemma 2 of the lower-bound note with $A=n/2$,
$H=501583n$ and $Q$ built from the first 43 primes. Use exponents
$7,5,3,2$ on $2,3,5,7$ respectively and exponent one on the rest.
For each prime power take the smaller of the unit bound in Lemma 3 and,
when available, the high-digit bound in Section 4.2. All comparisons use
integers or rational numbers. The search makes no optimality claim.

Here is the elementary prime-count estimate used by the script. Let
$n=2^N$ for the even $N\ge64$ in the table. The base-two logarithm of
the central binomial coefficient is at least $n-\log_2(n+1)\ge n-N-1$.
Each prime contributes at most $N$ to this logarithm by the floor formula
for factorial valuations. Primes at most $\sqrt n$ therefore contribute
at most $N\sqrt n$. Above $\sqrt n$ each occurs at most once and those
in $(n/3,n/2]$ have exponent zero. For $d=\lfloor n/3\rfloor$ the product
of primes up to $d$ is at most $2^{2d+N}$. Indeed primes in
$(\lceil d/2\rceil,d]$ divide the middle binomial coefficient of order
$d$, bounded by $2^d$. Iterate with $\lceil d/2\rceil$ until reaching one,
summing at most $N$ rounded terms of a geometric series. It follows that

$$ \pi(n)-\pi(n/2)\ge
\frac{n-(N+1)-N\sqrt n-2\lfloor n/3\rfloor-N}{N}. $$

This proves the prime-count input without relying on a numerical estimate
for an asymptotic error term.

## Review and provenance

OpenAI Codex (GPT-6) developed the arguments, drafted the papers and ran
the experiments. Separate agents performed adversarial reviews. No human
refereeing, formal verification or priority determination is claimed.
