# Erdős #203 · A sharp bound for fixed divisors of period 120

Can one positive integer $m$ coprime to 6 make $F_m(k,\ell)=1+m2^k3^\ell$ composite for every $k,\ell\ge0$? We give a partial result. We count pairs certified by a prescribed set of proper prime divisors. A missed pair may still give a composite number.

**For primes with both base orders dividing 120, the exact maximum coverage is 7,808 of 14,400 cells, or $122/225$.** Every multiplier
$$
m=194774158519+561109679130t,\qquad t=0,1,2,\ldots
$$
attains it. Thus every such multiplier has a proper divisor certificate on the same periodic subset of the entire quadrant. Even with optimal choices, 6,592 residue pairs escape these primes.

**Adding just 23 and 47 raises the exact maximum for this enlarged list to $623/1035$ (about 60.19%).** One progression attaining it is
$$
m=56305742071519+606559563139530t,\qquad t=0,1,2,\ldots
$$
Both progressions are reduced and give $m\equiv1\pmod6$. The second bound concerns exactly ten primes. Other primes with orders dividing the enlarged period are outside that bound.

## The finite certificate

The first list is complete because
$$
\gcd(2^{120}-1,3^{120}-1)=5^2\cdot7\cdot11\cdot13\cdot31\cdot41\cdot61\cdot241.
$$
Write $P=(5,7,11,13,31,41,61,241)$. In this order the phases in [certificate.json](certificate.json) are
$$
(1,2,9,5,12,35,26,8).
$$
For each prime $p$, its phase $h_p$ imposes $m h_p\equiv-1\pmod p$. These simultaneous congruences and $m\equiv1\pmod6$ give the first progression by the Chinese remainder theorem. Whenever $2^k3^\ell\equiv h_p\pmod p$, the prime divides $F_m(k,\ell)$. All representatives exceed every listed prime, so each divisor is proper, including at the origin if covered.

On $T=(\mathbb Z/120\mathbb Z)^2$, count cells by testing
$$
\gcd(1+194774158519\cdot 2^k3^\ell,\ \prod_{p\in P}p)>1
$$
for $0\le k,\ell<120$. The count is 7,808. Replacing the representative by $-1$ in this test gives the all-phases-one baseline of 7,572, a difference of 236 cells. Each hit repeats on every nonnegative lift since $2^{120}$ and $3^{120}$ are both 1 modulo each prime. The fraction in one period equals the limiting fraction in growing squares by tiling and discarding boundary strips.

## Why no multiplier can do better on this list

For $p\in P$ the map $f_p(k,\ell)=2^k3^\ell\bmod p$ is a homomorphism from $T$ to the multiplicative group modulo $p$. A multiplier can select at most one fibre of each map. If it selects none, adding any nonempty fibre can only increase the union. Conversely, every selection of one nonempty fibre per prime can be realized simultaneously by arbitrarily large admissible multipliers by CRT. It suffices to maximize the union of eight fibres.

Here is an exhaustive procedure with a small search space. Process the primes in order $5,7,11,31,13,41,61,241$. Start with $H=T$. At each prime take one phase from each coset of $f_p(H)$ in $f_p(T)$, then replace $H$ by $H\cap\ker f_p$. Indeed, translating every cell by $u\in H$ preserves all previous fibres and multiplies the current phase by $f_p(u)$. Later phases remain free. Such translations preserve union size, so by induction these choices retain a representative of every attainable size.

The successive numbers of choices, obtained by enumerating the images of the cells and remaining shifts, are
$$
1,1,2,2,6,20,60,60.
$$
For each of the 480 choices through 41, let $U$ be the union so far and compute $b=\max_Z |Z\setminus U|$ over the retained fibres for 241. For each retained fibre $Y$ for 61, skip that branch if $|U\cup Y|+b\le7808$. This is safe because $Z\setminus(U\cup Y)\subseteq Z\setminus U$. Otherwise test every retained $Z$ directly. None exceeds 7,808. This finite upper bound and the witness prove sharpness.

## Two independent extra periods

Modulo 23 the order of 2 is 11 and $3^{11}=1$ modulo 23. Modulo 47 the order of 2 is 23 and $3^{23}=1$ modulo 47. For each pair $(p,d)=(23,11),(47,23)$, the powers of 2 form the entire set of $d$th roots of unity modulo $p$ since they already give $d$ distinct roots. Consequently for any reachable phase and each $\ell$ there is exactly one $k\bmod d$ giving that phase.

The periods $120,11,23$ are pairwise coprime, so CRT in each exponent makes the three grids independent under uniform counting modulo their product. Each new prime can remove at most $1/d$ of the remaining cells. The second progression keeps the eight original congruences and imposes $m\equiv-1$ modulo both new primes, so both gains are attained. The covered fraction is therefore
$$
1-\left(1-\frac{122}{225}\right)\frac{10}{11}\frac{22}{23}=\frac{623}{1035}.
$$

## Reproduction and scope

Run `python3 check.py` with [check.py](check.py) and the certificate together, using Python 3.10 or later and its standard library. Volas found the phase vector and verified its coverage. The separate checker recomputes divisibility directly, proves the finite upper bound by enumeration and checks the extra periods. The result gives no proof for the remaining exponent pairs and makes no priority claim.
