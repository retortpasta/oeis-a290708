# Irredundant sets in crossed prisms by cardinality

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A290708](https://oeis.org/A290708) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　交差角柱グラフの冗長な頂点を含まない集合を大きさ別に数え、総数の8次漸化式とその最小性を証明した。

## Statement

For $n\ge2$ form the $2n$-crossed prism from two labeled cycles of length $2n$. In each consecutive pair of positions $2j,2j+1$, join each vertex of the first cycle to the vertex in the opposite position of that pair on the second cycle. An irredundant set $S$ is a vertex subset such that for each $v\in S$ some vertex $u$ satisfies $N[u]\cap S=\{v\}$, where $N[u]$ includes $u$. There is no requirement to dominate the whole graph.

Let $I_n(y)=\sum_S y^{|S|}$ over all such subsets. Put $I_1(y)=(1+2y)^2$ as a formal extension. The graph definition in [MathWorld](https://mathworld.wolfram.com/CrossedPrismGraph.html) starts at $2n=4$. In particular the listed value 9 at index 1 is a series convention.

Define $D(x,y)=1+\sum_{j=1}^{8}d_j(y)x^j$ by

$$
\begin{aligned}
d_1&=-(1+2y)^2, & d_2&=2y^2(2y^2-1),\\
d_3&=2y^3(y^3+14y^2-4),\\
d_4&=-y^5(5y^3+32y^2+2y-16),\\
d_5&=2y^6(y^4-40y^2-16y-8),\\
d_6&=2y^9(4y^2+25y-28),\\
d_7&=8y^{10}(y^2+12y+10), & d_8&=64y^{12}.
\end{aligned}
$$

Then

$$
\sum_{n\ge1}I_n(y)x^n=-x\,\frac{\partial D(x,y)/\partial x}{D(x,y)}.
$$

At $y=1$ the denominator becomes

$$
1-9x+2x^2+22x^3-23x^4-126x^5+2x^6+184x^7+64x^8.
$$

This proves both empirical formulas in [OEIS A290708](https://oeis.org/A290708), including the recurrence $I_n(1)=-\sum_{j=1}^8d_j(1)I_{n-j}(1)$ for $n>8$. Order eight is minimal even for an eventual recurrence over the rationals.

## Local test and trace

Group each pair of successive positions into one block, with the two left vertices first, then the two right vertices. Inside a block all four left-right edges occur. Its right vertices meet the next block's left vertices by a matching that preserves the cycle label. A block choice is one of 16 four-bit masks.

For three consecutive choices $a,b,c$, test each chosen vertex in $b$ for a private witness. It suffices to examine the four vertices of $b$, the right half of $a$ and the left half of $c$. These contain all possible witnesses and their closed neighborhoods are entirely visible in the three blocks. For $n=2$ the outer blocks coincide, but each individual closed neighborhood still uses distinct vertices and the two tested outer halves are disjoint.

Let $T$ have rows and columns indexed by ordered mask pairs. Set

$$
T_{(a,b),(b,c)}=[\text{all required witnesses exist}]\, y^{|c|}
$$

with all other entries zero. The vertical bars denote the number of selected bits. A closed walk of length $n$ with a specified time zero is exactly a cyclic list of masks with fixed block labels satisfying all tests. The list determines the starting pair. Periodic lists carry no extra multiplicity, and every block weight occurs once. This proves $I_n(y)=\operatorname{tr}(T^n)$ for $n\ge2$. At $n=1$ the trace is the diagonal test on triples $(a,a,a)$, giving the chosen extension by the finite calculation below.

## A finite polynomial certificate

Group identical polynomial rows. If $U$ is the matrix assigning each row to its group and $V$ lists the distinct rows, then $T=UV$. The smaller matrix $VU$ preserves traces of all positive powers by cyclicity, and preserves $\det(I-xT)$ by the rectangular determinant identity. Equivalently this determinant identity follows by eliminating either diagonal block of the block matrix with identity diagonal and off-diagonal blocks $xU,V$. The quotient sums columns in each group and never increases the degree in $y$ of an entry.

The verifier checks all $16^3$ triples, obtaining 1613 allowed transitions. Three successive row groupings reduce the dimension from 256 to 33, 16 and finally 11. Call the last matrix $M$. Its entries have degree at most four in $y$, so every coefficient in $\det(I-xM)$ has degree at most 44 in $y$. To verify $D=\det(I-xM)$ identically, the script compares all coefficients for the 45 integer values $y=0,\ldots,44$. It computes the determinant coefficients $q_k$ by

$$
q_0=1,\qquad kq_k=-\sum_{j=1}^k q_{k-j}\operatorname{tr}(M^j),
\qquad 1\le k\le11.
$$

This identity follows by logarithmic differentiation of the determinant and the geometric series for $(I-xM)^{-1}$. The three coefficients above degree eight vanish. Polynomial interpolation proves every coefficient identity, and the same logarithmic derivative gives the desired trace series for all $n$.

At $y=1$ the verifier performs rational Euclidean division on $D$ and its derivative and obtains a constant gcd. The constant term of $D$ is one, so the displayed generating function is reduced. A recurrence polynomial for any sufficiently long tail must multiply the series into a polynomial and hence be divisible by $D(x,1)$.

## Checks and sources

Run **python3 -I -B verify.py**. In addition to the determinant certificate it exhaustively constructs both cycles and their crossed matching and checks every vertex subset by size for $n=2,3,4$. The totals there are $77,609,5221$.

Eric W. Weisstein introduced [A290708](https://oeis.org/A290708) on 9 August 2017. Andrew Howroyd supplied its empirical formulas and the index-one value on 10 August 2017. [MathWorld's crossed prism entry](https://mathworld.wolfram.com/CrossedPrismGraph.html) also gives an independence polynomial for this family. Irredundance permits adjacent selected vertices when they have private witnesses. Searches on 10 December 2026 by identifier, crossed prisms, polygonal bigraphs and irredundance, including indexed proof projects and GitHub issues and pull requests, located no earlier proof of the stated series. This is a search limitation, without a priority claim.
