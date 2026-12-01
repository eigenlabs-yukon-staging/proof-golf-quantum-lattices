# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Candidate awaiting mathematical review

## Immutable targets

1.1 Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

1.5 Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
following properties. Let b be a positive definite integral form on a lattice Λ of rank m ≥1
with basis (e_{i}), and let Σ, c and ε be as in Theorem 1.4(c); suppose that (Width) holds.
(a) Given the Gram matrix of b, of at most β bits, A_{0} computes an advice string χ of
poly(β) bits. The expected number of steps and the number of qubits are at most
T (m, β).
(b) Given the Gram matrix, Σ, c and ε, of at most β bits in total, and the output χ of
A_{0}, the algorithm A_{1} returns, in at most T (m, β) steps and with at most T (m, β)
qubits, an element y of Λ^{♯}, represented by the integers b(y, e_{i}), which have poly(β)
bits. Conditionally on χ and on all previous executions of A_{1}, the distribution of y is
within statistical distance ε of D_{Λ^♯,√Σ,c}.

## Complete active graph · prerequisites before consumers

lattices | Definitions 1.2–1.3 · lattices and discrete Gaussians | uses fixed foundations

J | §2 · notation for the integral lattice | uses lattices

2.2 | Definition 2.2 · projections | uses fixed foundations

2.3 | Proposition 2.3 (Isometries that act trivially on J♯/2J) | uses J, 2.2

2.4 | Definition 2.4 · the finite group | uses 2.2, J

2.5 | Lemma 2.5 (Properties of Γ) | uses 2.3, 2.4

3.1 | Definitions 3.1–3.2 · hiding and Hermite form | uses fixed foundations

3.3 | Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]) | uses 3.1

3.4 | Definition 3.4 · the class state | uses 3.1, 2.4

foundations | Fixed appendix prerequisites | uses fixed foundations

3.8 | Proposition 3.8 (Preparation of the class state) | uses 3.3, 3.4, 2.5, foundations, 2.3

4.1 | Section 4 parameters and Definition 4.1 | uses 2.4

4.4 | Construction 4.3 and Proposition 4.4 · subgroup state conversion | uses 2.5, 3.1, 4.1, foundations

4.7 | Definition 4.7 · Fourier sampling | uses fixed foundations

4.11 | Algorithm 4.10 and Theorem 4.11 · generators of H | uses 4.4, 3.4, 4.7, 4.1, 3.1, 2.5, foundations

params | Table 5.1 · parameter choices | uses fixed foundations

5.1 | Lemma 5.1 (Bounds for the parameters) | uses params

5.2 | Theorem 5.2 (Unimodular summands) | uses 2.3, 2.5, 3.8, 4.11, 5.1, foundations

6.3 | Proposition 6.3 (Decoder) | uses 2.3, 5.2, foundations

metric | §7.1 · inner product and coordinates | uses lattices

7.3 | Proposition 7.3 (Gaussian sampling given short dual vectors) | uses 6.3, foundations, metric

7.5 | Proposition 7.5 (Short dual vectors) | uses 7.3, foundations, metric

notation | Running time, inputs and circuit conventions | uses fixed foundations

runtime | §7.3 · common resource bound | uses notation, 5.1, 7.5

1.1 | Theorem 1.1 (Rotations of ℤᵐ) | uses 7.5, 5.2, 2.3, runtime, notation, foundations

width | Input hypotheses of Theorem 1.4(c) and (Width) | uses lattices, notation

1.4 | Theorem 1.4 (Integral lattices) | uses runtime, 7.3, width, metric

1.5 | Corollary 1.5 (Gaussian sampler) | uses 1.4, 7.5, runtime, width, foundations, 7.3

## Exact contracts for all active nodes (including untouched inputs)

lattices [paper 15] Definition 1.2 (Lattices). A positive definite quadratic space over Q is a finite-dimensional
Q-vector space with a positive definite symmetric bilinear form b with values in Q. The
norm of a vector y is its length ∥y∥= b(y, y)^{1/2}, and not the number b(y, y), which is
often called the norm in the literature on integral lattices. A lattice is a finitely generated
subgroup Λ of a positive definite quadratic space Λ_{Q} over Q such that Λ spans Λ_{Q}; we put
Λ_{R} = Λ_{Q} ⊗R. This notion is narrower than the usual one, that of a discrete subgroup of a
Euclidean space, with arbitrary real inner products, for which we use the term Euclidean
lattice (Appendix A.2): the lattices in the present sense are the Euclidean lattices with
rational inner products.
• The rank of Λ is dim Λ_{Q}, and its Gram determinant is the determinant of the Gram
matrix of a basis. The dual of Λ is Λ^{♯}= {y ∈Λ_{Q} : b(y, Λ) ⊆Z}.
• Λ is integral, and b is an integral form on Λ, if b(Λ, Λ) ⊆Z, that is, Λ ⊆Λ^{♯}; and Λ is
unimodular if Λ = Λ^{♯}. Thus an integral form in this sense is positive definite, and its
Gram matrix on a basis of Λ has integer entries.
• An isometry Λ →Λ^{′} of lattices is an isomorphism of groups that preserves the inner
products; an isometry of Λ is an isometry Λ →Λ.
• By ⊥we denote orthogonal sums. An orthogonal summand of Λ is a subgroup P with
Λ = P ⊥(Λ ∩P ^{⊥}); it is a unimodular summand if it is a unimodular lattice. A lattice
Λ ≠ 0 is indecomposable if its only orthogonal summands are 0 and Λ.
• A full-rank set in Λ is a family of dim Λ_{Q} linearly independent vectors of Λ; the norm
of the family is the largest norm of its members.
Definition 1.3 (Discrete Gaussians). Let Λ be a lattice with form b, let Σ be a positive
definite operator on Λ_{R} that is symmetric with respect to b, and let c ∈Λ_{R}. The discrete
Gaussian D_{Λ^♯,√Σ,c} is the probability distribution on Λ^{♯}with
D_{Λ^♯,√Σ,c}(y) ∝exp
(−π b(y −c, Σ^{−1}(y −c))
).
If Σ = s^{2} is a scalar, with s > 0, then s is the width of this distribution, which is denoted
by D_{Λ}♯_{,s,c}, and by D_{Λ}♯_{,s} if c = 0 (Appendix A.2).
For a symmetric operator A ≥0 we denote by Tr A its trace and by ∥A∥its largest
eigenvalue.

J [paper 22] In Sections 2 to 5, J is an integral lattice of rank r ≥1, with basis (e_{i}) and Gram matrix
G; (e^{∗}
_{i} ) is the basis of J^{♯}dual to (e_{i}), so that b(e_{i}, e^{∗}
_{j}) = δ_{ij} and e_{k} = ∑
_{l} G_{lk}e^{∗}
_{l} . We have
J ⊆J^{♯}. For a lattice L let O(L) be the automorphism group of L, that is, the group of
isometries h of L_{Q} with hL = L; it is finite, and O(J) = O(J^{♯}). We put
n = Hom(J^{♯}, J) = {X ∈End J_{Q} : XJ^{♯}⊆J}.
As J ⊆J^{♯}, the group n is closed under composition; it is free abelian of rank r^{2}. An
isometry h ∈O(J) acts trivially on J^{♯}/2J if and only if (h −1)J^{♯}⊆2J, that is, h −1 ∈2n.
By X^{†} we denote the adjoint of X with respect to b.

2.2 [paper 22] Definition 2.2 (The set B(J)). Let B(J) be the set of orthogonal projections p of J_{Q} with
pJ^{♯}⊆J. For p, p^{′} ∈B(J) we write p^{′} ≤p if pp^{′} = p^{′}. An atom of B(J) is an element p ≠ 0
such that the only p^{′} ∈B(J) with p^{′} ≤p are 0 and p.

2.3 [paper 22–23 (statement), 23 (proof)] Proposition 2.3 (Isometries that act trivially on J^{♯}/2J).
(a) If h ∈O(J) and h −1 ∈4n, then h = 1.
(b) The map p ↦1 −2p is a bijection of B(J) onto {h ∈O(J) : h −1 ∈2n}.
(c) The elements of B(J) commute with each other, and for p, p^{′} ∈B(J) the maps pp^{′},
p −pp^{′} and p + p^{′} −pp^{′} lie in B(J). With the order ≤, B(J) is a finite Boolean
algebra with least element 0. The product of 1 −2p and 1 −2p^{′} is 1 −2q, where
q = p + p^{′} −2pp^{′} is the symmetric difference of p and p^{′}. There are at most r atoms,
and every p ∈B(J) is the sum of the atoms p^{′} ≤p.
(d) The map p ↦pJ^{♯}is a bijection of B(J) onto the set of unimodular orthogonal
summands of J; the atoms correspond to the indecomposable unimodular summands.
If u ∈J has norm one, then p = b(·, u) u is an atom, and pJ^{♯}= Zu.

2.4 [paper 23] For x ∈Z^{r×r} let X : J^{♯}→J be the map with Xe^{∗}
_{j} = ∑
_{i} x_{ij}e_{i}; we call x the matrix of X.
Let κ ≥2 be an integer.
Definition 2.4 (The group Γ). Let Γ be the set (Z/2^{κ−1})^{r×r} with the product
x ∗y = x + y + 2 xGy.
(2.1)
For 0 ≤i ≤κ −1 let Γ_{i} = {x ∈Γ : x ≡0 mod 2^{i}}. Let H ⊆Γ consist of the classes modulo
2^{κ−1} of the matrices of −p, for p ∈B(J).

2.5 [paper 23–24 (statement), 24 (proof)] Lemma 2.5 (Properties of Γ).
(a) The map x ↦X is an isomorphism of groups Z^{r×r} →n. If x and y are the matrices
of X and Y , then xGy is the matrix of XY = X ◦Y . For a vector u = ∑
_{i} u_{i}e_{i} of
norm one, the projection b(·, u) u has the matrix (u_{i}u_{j})_{i,j}.
(b) Γ is a group with neutral element 0. It acts faithfully on J^{♯}/2^{κ}J; the class of x acts
as 1 + 2X.
(c) The Γ_{i} are normal subgroups, and x ∗Γ_{i} = x + Γ_{i} = Γ_{i} ∗x for all x ∈Γ. For
i ≤κ−2 the map z ↦2^{i}z induces an isomorphism of F^{r×r}
2
onto Γ_{i}/Γ_{i+1}, and Γ_{i}/Γ_{i+1}
is contained in the center of Γ/Γ_{i+1}.
(d) H is the subgroup of those elements of Γ whose action on J^{♯}/2^{κ}J is induced by
an isometry of J. It is an elementary abelian 2-group, isomorphic to the group of
isometries of J that act trivially on J^{♯}/2J; it is generated by at most r elements; and
H ∩Γ_{1} = {0}.

3.1 [paper 25] Definition 3.1 (States that hide a subgroup). In this definition Γ is an arbitrary finite
group. Let ∆be a unitary representation of Γ on a Hilbert space H, and Φ ∈H a state,
that is, a unit vector. The state Φ hides a subgroup K of Γ with respect to ∆if ⟨Φ, ∆(g)Φ⟩
is 1 for g ∈K and 0 for all other g ∈Γ.
Thus ∆(g)Φ depends only on the coset gK, and the states that correspond to distinct
cosets are orthogonal.
For a tuple B = (B_{1}, . . . , B_{r}) of vectors and a matrix T with r rows we write BT for the
tuple of vectors ∑
_{i} B_{i}T_{ij}; for a map g we write gB = (gB_{i})_{i}; and Gram(B) = (b(B_{i}, B_{j}))_{i,j}.
Let ν ≥r be an integer.
Definition 3.2 (Hermite normal form). A matrix T ∈Z^{r×ν} of rank r is in Hermite normal
form if there are indices j_{1} < · · · < j_{r} such that, for every i, T_{ij} = 0 for j < j_{i}, T_{iji} > 0,
and 0 ≤T_{lji} < T_{iji} for l < i.
For every M ∈Z^{r×ν} of rank r there is exactly one U ∈GL_{r}(Z) with U^{−1}M in Hermite
normal form [Sto00, pp. 23 and 54]; the matrix U^{−1}M is the Hermite normal form of M.
This is the version of the Hermite normal form for row operations; it is used in the same way
for integer matrices of other sizes and full row rank. The HNF basis of a nonzero subgroup
P of a lattice is the unique basis of P for which the matrix whose rows are the coordinate
vectors of its members, with respect to the given basis of the lattice, is in Hermite normal
form.

3.3 [paper 26 (statement), 26 (proof)] Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]).
The map (B, T) ↦BT is a bijection from the set of pairs (B, T), where B is a basis of J^{♯}
and T ∈Z^{r×ν} is a matrix of rank r in Hermite normal form, onto the set of tuples in (J^{♯})^{ν}
that span J_{Q}. Its inverse Y ↦(B_{Y} , T_{Y} ) can be computed in polynomial time.

3.4 [paper 26] Definition 3.4 (The class state). Let κ ≥2 and ν ≥r be integers, and s, s_{∗}> 0 real
numbers such that the vectors of J^{♯}of norm at most s_{∗}span J_{Q}. The class state is
Θ = Z^{−1/2} ∑
_{B,T} f(B, T) |B mod 2^{κ}J, Gram(B), T⟩,
with Z = ∑
_{B,T} f(B, T)^{2}, where B runs through the bases of J^{♯}, T runs through the
matrices of rank r in Z^{r×ν} in Hermite normal form, and
f(B, T) =
{
exp
(−_{π}
_{2s2} Tr(T T Gram(B) T)
)
if the members of BT have norm at most s_{∗},
0
otherwise.
The group Γ acts on the Hilbert space with the basis states |a, M, T⟩, for a ∈(J^{♯}/2^{κ}J)^{r},
M ∈Q^{r×r} and T ∈Z^{r×ν}, by the representation ∆with ∆(x)|a, M, T⟩= |(1 + 2X)a, M, T⟩,
where X ∈n is a map whose matrix represents x ∈Γ.
The coordinates with respect to the basis (e^{∗}
_{j}) identify the group J^{♯}/2^{κ}J with Z^{r}/2^{κ}GZ^{r}.
A class is represented by its unique element (c_{i})_{i} with 0 ≤c_{i} < τ_{i} for all i, where τ_{1}, . . . , τ_{r}
are the diagonal entries of the Hermite normal form of the symmetric matrix 2^{κ}G; thus
every class is represented by exactly one bit string. The entries a, M and T of a basis state
are stored in one register, and Γ acts on the bit strings of this register by permutations; a
string whose first entry does not represent an element of (J^{♯}/2^{κ}J)^{r} is fixed.
The matrix T ^{T} Gram(B) T is the Gram matrix of the tuple BT. Let Y be the finite set
of tuples Y = (y_{j})_{j} in (J^{♯})^{ν} that span J_{Q} and satisfy ∥y_{j}∥≤s_{∗}for all j. By Lemma 3.3,
Θ = Z^{−1/2} ∑
Y ∈Y
∏
_{j≤ν} ρ_{s}(y_{j})^{1/2} |B_{Y} mod 2^{κ}J, Gram(B_{Y} ), T_{Y} ⟩,
(3.1)
with ρ_{s}(y) = exp(−π∥y∥^{2}/s^{2}).

foundations [paper 247–254] Lemma A.1 (Basis from a full-rank set). There is a polynomial-time algorithm that, given
the Gram matrix of a basis of a lattice L and a full-rank set (v_{i}) in L, of at most β bits in
total, computes a basis (e_{i}) of L with ∥˜e_{i}∥≤∥˜v_{i}∥for all i. This basis is size-reduced, and
its Gram matrix has poly(β) bits.

Lemma A.2 (Poisson summation; tail bound; monotonicity). Let s > 0,
c ∈L_{R}, and
δ = ρ_{1/s}(L^{∗}\ 0).
(a) We have
ρ_{s}(L + c) = s^{m} det(L)^{−1} ∑
_{y∈L∗}ρ_{1/s}(y) e^{2πi⟨y,c⟩}.
(Poisson)
Moreover, ^{1−δ}
_{1+δ} ρ_{s}(L) ≤ρ_{s}(L + c) ≤ρ_{s}(L), and ρ_{s}(L) ≥s^{m} det(L)^{−1}.
(b) Let A ≥0 be a nonzero symmetric operator on L_{R}, and let x ≥0. For y ∼D_{L,s,c},
Pr
[
⟨y −c, A(y −c)⟩≥s^{2}
2π
((Tr A)^{1/2} + (2x∥A∥)^{1/2})^{2}]
≤
ρ_{s}(L)
ρ_{s}(L −c) e^{−x}.
(c) The function s ↦ρ_{s}(L) is nondecreasing, and s ↦s^{−m}ρ_{s}(L) is nonincreasing.

Remark A.3 (A weaker form of the tail bound). As (a + a^{′})^{2} ≤2a^{2} + 2a^{′2}, Lemma A.2(b)
also holds with ^{s2}
π
(Tr A + 2x∥A∥
) in place of
s2
2π
((Tr A)^{1/2} + (2x∥A∥)^{1/2})^{2}. The operator
y ↦⟨v, y⟩v has trace and norm ∥v∥^{2}.

Lemma A.5 (Gaussian mass outside a ball). Let Λ be a Euclidean lattice with inner
product b, L a Euclidean lattice with L_{R} = Λ_{R}, S a positive definite form on Λ_{R}, and let
0 < λ_{0} ≤λ_{1}(Λ) and x ≥1 satisfy
Tr(S^{−1}b)^{1/2} + (2x ∥S^{−1}b∥)^{1/2} ≤(2π)^{1/2}λ_{0}.
Then ρ_{S}(Λ \ 0) ≤2 e^{−x} and ρ_{4S}({z ∈L : ∥z∥≥(1/2)λ_{0}}) ≤e^{−x}ρ_{4S}(L).

Lemma A.6 (Gaussian mass of the dual lattice; proper subspaces). Let s > 0.
(a) If L has a basis (e_{i}) with ∥˜e_{i}∥≤R_{1} ≤s for all i, then ρ_{1/s}(L^{∗}) ≤(1+2.01 e^{−πs2/R2}
^{1})^{m}.
(b) D_{L,s}(L ∩E) ≤(1/2)ρ_{2/s}(L^{∗}) for every proper subspace E of L_{R}.

Definition A.8 (Circuits, algorithms, steps). We fix a finite set of gates with algebraic
entries, closed under inverses, that contains the NOT, Hadamard, controlled Hadamard,
controlled-NOT and Toffoli gates and the gate diag(1, 1, 1, e^{2πi/16}) and is universal in the
following sense: for every n ≥1 the gates of the set, applied to n qubits, generate a subgroup
of the unitary group of (C^{2})^{⊗n} whose image in the projective unitary group is dense.
• A circuit is a finite sequence of gates from this set and of measurements of single
qubits in the computational basis; these gates and measurements are its elementary
operations. It may have an input register, which contains a bit string and is used
only as a control. It may have an output register; the output of the circuit is then
the outcome of a measurement of this register in the computational basis at the end.
All qubits outside the input register start in the state |0⟩, and a measured qubit is
afterward used only as a control. The size of a circuit is its number of elementary
operations; a circuit without measurements is unitary; and C^{◦}is the unitary circuit
obtained from a circuit C by omitting the measurements.
• A quantum algorithm is a classical randomized algorithm on a random access machine
that may construct circuits, execute them on fresh qubits and use the outcomes. A
quantum algorithm is Las Vegas if it terminates with probability one and its output
is always correct. The steps of a quantum algorithm are its bit operations, including
those for the construction of the circuits, and the elementary operations of these
circuits; its number of qubits is the largest number of qubits of these circuits.
• Let β be an integer, and let a list of rational numbers of at most β bits each be given;
the integer β and these numbers are called parameters. A uniform family of circuits
assigns to every choice of the parameters a circuit that reads its input, of at most β
bits, from its input register, and whose elementary operations are computed one after
the other, in poly(β) steps each, by a fixed algorithm that is given the parameters. A
uniform circuit with given parameters is the circuit that a uniform family of circuits
assigns to these parameters; in a statement on uniform circuits the family does not
depend on the values of the parameters.
In contrast to a polynomial-time uniform family in the usual sense, which has one circuit
for each input length, a uniform family of circuits is indexed by the parameters, and the
size of its circuits need not be polynomial in β. Quantum random access to classical or
quantum memory is not among the elementary operations. As measured qubits are used
only as controls, the outcomes of the measurements of C, together with the output of C,
have the same joint distribution as the outcomes of a measurement of the same qubits and
of the output register at the end of C^{◦}(principle of deferred measurement).
The bounds for quantum algorithms also hold, with other absolute constants, if the set
of gates is replaced by the set that consists of the NOT, Hadamard, controlled-NOT and
Toffoli gates and the gates diag(1, i) and diag(1, e^{2πi/8}). In fact, the inverses of these six
gates and the controlled Hadamard gate are products of a bounded number of them; the
proof of Fact A.10 applies to them; and the gate diag(1, 1, 1, e^{2πi/16}), which is used only in
the quantum Fourier transform of Definition 37.4, can be replaced by a phase shift (see the
paragraph after the proof of Theorem 37.13). Conversely, each of the six gates is a product
of a bounded number of gates of the set fixed in Definition A.8, applied to its qubits and
one further qubit.

Convention A.9 (Circuits).
• (Independence) Every execution of an algorithm uses fresh random bits and fresh qubits.
Hence every bound for the probability of an event in one execution holds conditionally
on the results of all preceding computations. To condition on an execution means to
condition on its input, its random bits and the outcomes of its measurements.
• (Superposition) The sequence of elementary operations of a uniform circuit C does
not depend on its input, so that the circuit C^{◦}and its inverse can be applied to
superpositions of inputs. Accordingly, a list in a uniform circuit has a fixed number of
entries of fixed length, some of which may be empty, and case distinctions are carried
out by operations that are controlled by the contents of registers. A list is sorted if its
entries are in the lexicographic order of the bit strings that represent them.
• (Classical computations) Except in Lemma 13.1, every function of the input or of
the outcomes that is used in the description of a circuit is computed by this circuit
(Fact A.10(a)) into qubits used only as controls, and uncomputed afterward. The
functions that occur are computed by deterministic algorithms in time polynomial
in the bit length of the input: Hermite and Smith normal forms [Sto00] and the
other computations with lattices listed in Appendix A.1, Gram–Schmidt vectors,
size reduction, remainders, products and inverses of matrices, echelon forms over F_{2},
approximations of exp, of sin, of square roots and of angles, comparisons of rational
numbers, tests of integrality, and lexicographic sorting of bit strings.
• (Distances) Distances between vectors of a Hilbert space are taken in its norm, and
distances between operators in the operator norm on the subspace on which the ancilla
qubits are in the state |0⟩; distances between distributions are statistical distances.
States, and operators that are approximated by circuits, are compared up to a global
phase, that is, a scalar of absolute value one; ancilla qubits that begin and end in the
state |0⟩are omitted.
• (Registers) Registers for integers have polynomially many qubits, and this number is
chosen such that all integers in the supports of the prepared states are represented.
A vector such as ∑
_{z∈Z}m α_{z}|z⟩lies in the Hilbert space with basis (|z⟩)_{z∈Z}m, and the
Hilbert space of a register is identified with the subspace spanned by the |z⟩that are
represented in it.
• (Input) A circuit takes objects as input if it depends on them only by reading them
from its input register or, as part of a larger circuit, from qubits that the larger circuit
has computed.

Fact A.10 (Reversible computation, by the method of [Ben73]; rotations [vMW12, Theo-
rem 4.3]).
(a) A function F on bit strings of a fixed length that a deterministic algorithm computes
in time T, where T is at least this length and the bit length of a description of the
algorithm, can be computed by a unitary circuit of size poly(T) that maps |t⟩|0⟩|0⟩
to |t⟩|F(t)⟩|0⟩. If F is a bijection and F ^{−1} can be computed in time T as well, by
an algorithm whose description has at most T bits, there is a unitary circuit of size
poly(T) that maps |t⟩|0⟩to |F(t)⟩|0⟩. These circuits depend only on the algorithms,
on the length of the bit string t and on T, and they can be constructed from these data
in time poly(T).
(b) A rotation of a qubit, or a phase shift, by the angle 2πk/2^{j}, where the integer 0 ≤k < 2^{j}
is contained in a register, can be carried out within ε by a unitary circuit of size
poly(j, log(1/ε)).
This circuit can be constructed from j and ⌈log(1/ε)⌉in time
poly(j, log(1/ε)).
(c) If two unit vectors are within ε of each other, the outcome distributions of any
measurement on them are within statistical distance ε of each other.

Lemma A.11 (Gaussian states). Let (e_{i}) be a basis of a lattice L of rank m ≥1 in a
Euclidean space, with rational Gram matrix, and let ˜e_{i} be its Gram–Schmidt vectors. Let
0 < ε ≤(1/2), and let a, s > 0 be numbers with rational squares such that e^{−πa2} ≤1/(24m) and
s ≥a∥˜e_{i}∥for all i; let the Gram matrix, a^{2}, s^{2} and ε have at most β bits in total. Then
there is a unitary circuit that takes the Gram matrix and s^{2} as input, maps |0⟩to within
5m e^{−πa2} + ε of
∑
_{z∈Z}m D^{L,s}
(∑
_{i} z_{i}e_{i}
)^{1/2}|z⟩⊗|0⟩,
and can be constructed from m, β, ε and a^{2} in poly(β, a^{2}, log(1/ε)) steps.
The circuit is a quantum analogue of Klein’s sampler [Kle00, GPV08], as in [Bra18,
Lemma 2.15] and [LMZ23, Section 5.2.1]; the state of the register of each coordinate
is prepared by the method of [GR02]. See also [dBF25, Section 6], where the numbers of
gates and of qubits are bounded, and the references given there; for sublattices of Z^{m} of
rank m and widths greater than 2^{2m} times the m-th successive minimum, a Gaussian state
is prepared in [Reg09, Lemma 3.12].

Construction B.1 (Sampling circuit; following [Reg09, Lemma 3.14]). Let (e_{i}) be a basis
of Λ, c ∈Λ_{R} and 0 < ε ≤(1/2); let the Gram matrix of (e_{i}), the ⟨c, e_{i}⟩and ε be rational, of at
most β bits in total. Let M be the least power of two with M^{2} ≥49 β^{2} 2^{β}, and L =
1
_{M} Λ.
Let Q be the set of all y ∈Λ^{∗}with ⟨y −c, e_{i}⟩∈(−M/2, M/2] for all i; it is a complete
set of representatives of Λ^{∗}/MΛ^{∗}. Let C be a circuit whose input register contains a coset
of Λ in L, represented by a bit string of length m log M, and possibly further input, and
whose output register contains ‘none’ or the coordinates of an element of L. We consider
the unitary circuit that consists of the following operations.
1. Prepare, by Lemma A.11 for L, the basis (e_{i}/M), the width (1/2), a^{2} = β + 1 and the
error bound ε/2^{5}, a state within ε/2^{4} of ρ_{1/2}(L)^{−1/2} ∑
_{z∈L} ρ_{1/}
√
_{2}(z)|z⟩. Then multiply
|z⟩by exp(2πi⟨c, z⟩), within ε/2^{4}.
2. Compute the coset z + Λ, that is, the coordinates of Mz modulo M, into a second
register.
3. Apply C^{◦}to the second register; subtract the content of its output register from the
first register if this content is not ‘none’; apply (C^{◦})^{−1}.
4. Apply the quantum Fourier transform |k⟩↦M^{−m/2} ∑
_{j} exp(−2πi k · j/M)|j⟩over
(Z/M)^{m} to the second register, within ε/2^{4}.
5. Replace |j⟩by |y⟩, for the y ∈Q with ⟨y, e_{i}⟩≡j_{i} mod M, represented by the integers
⟨y, e_{i}⟩.
As m ≤β and ∥e_{i}∥^{2} ≤2^{β}, Lemma A.11 applies in operation 1, with a bound poly(β) for
the total bit length of the data in place of β, and 5m e^{−π(β+1)} ≤2^{−β}/2^{5} ≤ε/2^{5}. The phase
shifts in operations 1 and 4 are carried out by Fact A.10(b), after ⟨c, z⟩is computed modulo
1 within ε/2^{8}. The circuit takes the Gram matrix, the numbers ⟨c, e_{i}⟩and the further
input of C as input. It consists of C^{◦}, the inverse of C^{◦}and, if the output register of C has
poly(β) qubits, poly(β) further elementary operations; if, moreover, C is a uniform circuit
with parameter β^{′} in place of β and has size at most 2^{poly(β′)}, the whole circuit can be
constructed in poly(β, β^{′}) steps per elementary operation, the measurements of C included.

Proposition B.2 (Reduction of Gaussian sampling to decoding). In the situation of
Construction B.1, for z ∈L let P(z) be the probability that the output of C on the coset
z + Λ is z, and put
δ_{C} =
∑
z∈L
(1 −P(z)
) ρ_{1/2}(z)/ρ_{1/2}(L),
δ_{Λ} = ρ_{1}(Λ \ 0).
Suppose that δ_{Λ} ≤(1/3) and δ_{C} ≤(1/2). Then the circuit of Construction B.1 maps |0⟩to within
(2δ_{C} + 3δ_{Λ})^{1/2} + (1/2)ε of ∑
_{y∈Λ}∗D_{Λ}∗_{,1,c}(y)^{1/2}|y⟩⊗|0⟩. The same number bounds the statistical
distance between D_{Λ}∗_{,1,c} and the distribution of the outcome of a measurement of the register
of y.
The circuit C may contain measurements, and the final state of its ancilla qubits may
be arbitrary, because the bound depends only on the numbers P(z); compare [BBBV97,
Section 4] and, for q-ary lattices, [CH26, Section 4]. In [Reg09, Lemma 3.14] the decoder
is an oracle whose answers are always correct, the center is 0, and the decoding radius is
less than (1/2)λ_{1}(Λ); probabilistic decoders for errors with a discrete Gaussian distribution are
treated in [SSTX09, Lemma 4.3], and by [LPR13a, Lemma 4.4] and [PRSD17, Lemma 6.7]
it suffices that the decoder succeeds with all but negligible probability when the difference
between the target and the lattice point has a continuous Gaussian distribution of the width
specified there. In Proposition B.2 the bound on δ_{Λ} replaces the hypothesis on λ_{1}(Λ).

3.8 [paper 27 (statement), 27–28 (proof)] Proposition 3.8 (Preparation of the class state). Let the following be given:
• rational numbers R ≥2 and 0 < ε ≤
1
_{2}, and a full-rank set (χ_{i})_{i≤r} in J^{♯}with
∥χ_{i}∥^{2} ≤R; let G, (χ_{i}), R and ε have at most β bits in total;
• integers d ≥9 + 4 ln r and κ with
2^{κ} ≥2dR.
(3.2)
Put ν = 4rd, s^{2} = dR and s^{2}
_{∗}=
1
_{3}s^{2}(r + 2d), and let Θ be the class state for these
parameters. Then there is a unitary circuit that takes G and (χ_{i}) as input (Definition A.8
and Convention A.9), maps |0⟩to within
(3 (ν + r + rν) e^{−d})^{1/2} + ε
of Θ ⊗|0⟩, and can be constructed from r, β, R, d, κ and ε in poly(β, d, κ, log(1/ε)) steps. For these parameters Θ is a unit vector that hides H in the representation of Definition 3.4.

4.1 [paper 28–29] w = r^{2} + 1,
k = κ −1,
µ = r^{2} + ⌈log(16 κ (r + 1))⌉.
For η, z ∈F^{r×r}
2
let η · z = ∑ η_{ij}z_{ij}.
Definition 4.1 (Γ-registers). A Γ-register is a set of qubits with a unitary representation
∆of Γ on their Hilbert space; its controlled action is the operation |x⟩|Ξ⟩↦|x⟩∆(x)|Ξ⟩.

4.4 [paper 30 (statement), 29–30 (construction and proof)] Proposition 4.4 (Subgroup state conversion; following [II24, Lemma 2]). The state Φ
obtained in Construction 4.3 hides HΓ_{i} with respect to the representation ∆.

4.7 [paper 30] Definition 4.7 (Fourier sampling). Let F : F^{n}
_{2} →Γ be a map. Fourier sampling on a
Γ-register with respect to F is the following procedure, in which the Fourier transform
is that of the group F^{n}
_{2}, not that of Γ: apply Hadamard gates to n fresh qubits, then
the operation |v⟩|Ξ⟩↦|v⟩∆(F(v))|Ξ⟩, then again Hadamard gates to the n qubits, and
measure these qubits.

4.11 [paper 32 (statement), 31–32 (construction and proof)] Theorem 4.11 (Generators of H). Let Prep of size ≤Q prepare within ε₁ of a class state Θ that hides H, with clean ideal ancillas. Let Q also bound the class controlled action, group arithmetic, and binary elimination circuits used below. Put N=2μw^(κ−2) in the parameters of 4.1. The algorithm outputs r group elements, generating H with probability ≥1−1/16−Nε₁, in size N poly(Q) and at most N calls to Prep.

params [paper 32–33] Let R ≥2 be a rational number. The parameters are chosen as functions of r and R in the
order of Table 5.1.
parameter
value
used in
λ
⌈log(4rR)⌉
Lemma 5.1
d
16λ^{2}
Proposition 3.8
κ
the least integer with 2^{κ} ≥2dR
(3.2), Theorem 5.2
s^{2}, s^{2}
_{∗}, ν
dR, (1/3)s^{2}(r + 2d), 4rd
Proposition 3.8
w
r^{2} + 1
Construction 4.3
µ
r^{2} + ⌈log(16κ(r + 1))⌉
Algorithm 4.10
N = N(r, R)
2µw^{κ−2}
Theorem 4.11
Table 5.1: Parameters of the circuit of Theorem 5.2.

5.1 [paper 33 (statement), 33 (proof)] Lemma 5.1 (Bounds for the parameters).
(a) d ≥9 + 4 ln r, and 2^{κ−2} > R.
(b) log N ≤7λ^{2}, and
(3 (ν + r + rν) e^{−d})^{1/2} ≤1/(16N).
(c) If
m
≥
1 is an integer with r
≤
m + 1 and R
≤
145m^{2}, then N
≤
m^{4 log m+4 log log 4m} (4m)^{C} with an absolute constant C.

5.2 [paper 33 (statement), 34 (proof)] Theorem 5.2 (Unimodular summands). Let r ≥1 and β ≥r be integers, and R ≥2 a
rational number of at most β bits. There is a uniform circuit with parameters r, β and R
(Definition A.8), of size at most N(r, R) poly(β), with the following properties.
• Its input, of at most β bits, consists of the Gram matrix of an integral lattice J of
rank r and a full-rank set (χ_{i}) in J^{♯}with ∥χ_{i}∥^{2} ≤R.
• Every output is a sorted list of pairwise orthogonal nonzero unimodular summands of
J, each given by its HNF basis. With probability at least (3/4) the output is the list of all
indecomposable unimodular summands.

6.3 [paper 35 (statement), 35–36 (proof)] Proposition 6.3 (Decoder). Let β ≥m ≥1 be integers, and 0 < ε ≤(1/2) a rational number
of at most β bits. There is a uniform circuit with parameters m, β and ε (Definition A.8)
and the following properties. Its input, of at most β bits, consists of the Gram matrix of an
integral form b on a lattice Λ of rank m, a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m,
and a target t ∈Λ_{Q}.
(a) Its size is at most N(m + 1, 145m^{2}) poly(β).
(b) Every output is an element z ∈t + Λ with ∥z∥< (1/2), or ‘none’. There is at most one
such z; if there is one, it is returned with probability at least 1 −ε.

metric [paper 36] Let ⟨·, ·⟩be a second inner product on Λ_{R}, with a rational Gram matrix; in the proof of The-
orem 1.4(c) it is b(y, Σy^{′}). In this subsection norms and discrete Gaussians (Appendix A.2)
are taken with respect to ⟨·, ·⟩unless stated otherwise; Λ^{∗}is the dual lattice with respect
to this inner product, and A is the operator with b(y, y^{′}) = ⟨y, Ay^{′}⟩, which is symmetric
and positive definite with respect to both forms. An element y of Λ^{∗}is represented by the
integers ⟨y, e_{i}⟩, for the given basis (e_{i}) of Λ.

7.3 [paper 37 (statement), 37 (proof)] Proposition 7.3 (Gaussian sampling given short dual vectors). Let the following be given,
of at most β bits in total: the Gram matrices of b and ⟨·, ·⟩on (e_{i}); a full-rank set in Λ^{♯}
of norm at most 12 m with respect to b; the numbers ⟨c, e_{i}⟩for a point c ∈Λ_{Q}; the square
s^{2} ∈Q of a number s > 0; and 0 < ε ≤(1/2). Suppose that
(Tr A)^{1/2} +
(4 ln(8/ε) ∥A∥
)^{1/2} ≤(2π)^{1/2}s.
(7.1)
Then there is a unitary circuit of size at most N(m+1, 145m^{2}) poly(β) that can be constructed
in at most N(m + 1, 145m^{2}) poly(β) steps and maps |0⟩to within ε of
∑
_{y∈Λ∗}D_{Λ^*,s,c}(y)^{1/2}|y⟩⊗|0⟩.
A measurement of the first register yields an element of Λ^{∗}, represented by integers of
poly(β) bits, whose distribution is within statistical distance ε of D_{Λ^*,s,c}.

7.5 [paper 38 (statement), 38 (proof)] Proposition 7.5 (Short dual vectors). There is a quantum algorithm that, given the Gram
matrix of an integral form b on Λ and 0 < ε ≤(1/2), of at most β bits in total, returns, in at
most N(m + 1, 145m^{2}) poly(β) steps and with at most N(m + 1, 145m^{2}) poly(β) qubits, a
full-rank set in Λ^{♯}of norm at most 12 m, of poly(β) bits, or, with probability at most ε,
‘failure’.

notation [paper 14] We write log = log_{2}, and ln for the natural logarithm. The letter C denotes a positive
absolute constant, which may be different at each occurrence; constants with an index are
fixed; and poly(x, y, . . . ) denotes a quantity that is bounded by a polynomial in x, y, . . .
whose degree and coefficients are absolute constants; the polynomial may be different
at each occurrence.
The steps of an algorithm are its bit operations, quantum gates
and measurements; see Definition A.8 for steps, the number of qubits and Las Vegas
algorithms. The representation of lattices and vectors, the notation for Gaussian masses
and the conventions on quantum circuits are fixed in Appendix A; the quantum step [Reg09,
Lemma 3.14] of Regev’s reduction from worst-case lattice problems to LWE is treated in
Appendix B. Running times are stated in terms of the function
T (m, β) = m ^{4 log m+4 log log 4m} β^{C_T} ,
(1.1)
where β ≥2 is an upper bound for the bit length of the input, and C_{T} is a fixed absolute
constant, which is chosen in Sections 7.3 and 26.1. Bounds that are smaller for all sufficiently
large m, if β is bounded by a fixed polynomial in m, are proved in Part 5 (Table 31.1).

runtime [paper 39 (statement), 39 (proof)] The common resource bound in §7.3 is at most T(m, β), with expected step counts in Theorems 1.1 and 1.4(a) and Corollary 1.5(a).

1.1 [paper 14 (statement), 39 (proof)] Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

width [paper 15–16] Theorem 1.4 (Integral lattices). Let b be a positive definite integral form on a lattice Λ of
rank m ≥1, given by its Gram matrix on a basis, and let 0 < ε ≤(1/2) be a rational number.
In each part let β ≥2 bound the bit length of the input, and put T = T (m, β). In parts (b),
(c) and (d) the input contains a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m.
(c) (Gaussian sampling) Let Σ be a positive definite operator on Λ_{R} that is symmetric
with respect to b and has a rational matrix, let c ∈Λ_{Q}, and suppose that
(Tr Σ^{−1})^{1/2} + (4 ln(8/ε) ∥Σ^{−1}∥)^{1/2} ≤(2π)^{1/2}.
(Width)

1.4 [paper 15–16 (statement), 39 (proof)] Theorem 1.4(c) (Gaussian sampling). Let b be a positive definite integral form on a rank m≥1 lattice Λ, given by its Gram matrix on a basis. Let 0<ε≤1/2 be rational and let the input include a full-rank set (χᵢ) in Λ♯ of b-norm at most 12m. Let Σ be positive definite and b-symmetric with a rational matrix and let c∈Λ_Q. Suppose (Tr Σ⁻¹)^(1/2) + (4 ln(8/ε) ∥Σ⁻¹∥)^(1/2) ≤ (2π)^(1/2) (Width). For inputs of at most β≥2 bits there is a quantum algorithm with at most T(m,β) steps and qubits whose output, encoded by the integers b(y,eᵢ), has statistical distance at most ε from D_{Λ♯,√Σ,c}.

1.5 [paper 16 (statement), 39 (proof)] Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
following properties. Let b be a positive definite integral form on a lattice Λ of rank m ≥1
with basis (e_{i}), and let Σ, c and ε be as in Theorem 1.4(c); suppose that (Width) holds.
(a) Given the Gram matrix of b, of at most β bits, A_{0} computes an advice string χ of
poly(β) bits. The expected number of steps and the number of qubits are at most
T (m, β).
(b) Given the Gram matrix, Σ, c and ε, of at most β bits in total, and the output χ of
A_{0}, the algorithm A_{1} returns, in at most T (m, β) steps and with at most T (m, β)
qubits, an element y of Λ^{♯}, represented by the integers b(y, e_{i}), which have poly(β)
bits. Conditionally on χ and on all previous executions of A_{1}, the distribution of y is
within statistical distance ε of D_{Λ^♯,√Σ,c}.

## Changed and inherited proof obligations · full current arguments

### 2.3

(a) If h≠1, take a shortest moved y∈J♯. Write hy−y=4v with v∈J⊆J♯. Then ∥v∥≤∥y∥/2, so hv=v. Isometry gives b(y,v)=b(hy,v)=b(y,v)+4b(v,v), impossible for v≠0. (b) The reflection 1 − 2p for p ∈ B(J) preserves J♯ by integrality and involutivity, hence preserves its dual J. Conversely, if h = 1 + 2X with X ∈ n, then h² − 1 = 4(X + X²) ∈ 4n. By (a), h² = 1, so h is self-adjoint and p = (1 − h)/2 is an orthogonal projection in n.

(c) The congruence kernel in (b) is a group in which every element squares to 1, so its reflections commute, as do their projections. Simultaneous orthogonal diagonalization identifies B(J) with a finite family of subsets of the r coordinate positions via the diagonal entries 0 and 1. Intersection, difference and union have the displayed projection formulas and remain in n. The union of this family is its top; the family is a Boolean algebra on that top. Its atoms are disjoint nonempty subsets, so there are at most r and every member is their union, corresponding to an orthogonal sum of projections. The product formula follows by multiplying the reflections.

(d) For P = pJ♯ and Q = (1 − p)J♯, orthogonality gives J♯ = P ⊥ Q and J = P♯ ⊥ Q♯, with duals taken in their spans. Since P ⊆ J ⊆ J♯, intersection with the span of P gives P ⊆ P♯ ⊆ P. Conversely a unimodular summand P of J splits off unchanged in J♯, so its orthogonal projection is the inverse correspondence. Projection order corresponds to inclusion. Nested unimodular summands split orthogonally by the projection onto the smaller one, while any orthogonal decomposition of a unimodular integral summand has unimodular factors by multiplicativity of determinants. Thus atoms correspond to indecomposable summands. For unit u ∈ J, b(J♯,u) = ℤ because the values are integers and include b(u,u)=1. Thus b(·,u)u projects onto the line and has image ℤu on J♯, giving a rank-one atom.

parent dependencies: 2.1, 2.2, J

parent contract: Proposition 2.3 (Isometries that act trivially on J^{♯}/2J).
(a) If h ∈O(J) and h −1 ∈4n, then h = 1.
(b) The map p ↦1 −2p is a bijection of B(J) onto {h ∈O(J) : h −1 ∈2n}.
(c) The elements of B(J) commute with each other, and for p, p^{′} ∈B(J) the maps pp^{′},
p −pp^{′} and p + p^{′} −pp^{′} lie in B(J). With the order ≤, B(J) is a finite Boolean
algebra with least element 0. The product of 1 −2p and 1 −2p^{′} is 1 −2q, where
q = p + p^{′} −2pp^{′} is the symmetric difference of p and p^{′}. There are at most r atoms,
and every p ∈B(J) is the sum of the atoms p^{′} ≤p.
(d) The map p ↦pJ^{♯}is a bijection of B(J) onto the set of unimodular orthogonal
summands of J; the atoms correspond to the indecomposable unimodular summands.
If u ∈J has norm one, then p = b(·, u) u is an atom, and pJ^{♯}= Zu.

parent proof:

Proof. (a) This is Proposition 2.1 for L = J^{♯}, as 4nJ^{♯}⊆4J ⊆4J^{♯}.
(b) For p ∈B(J) the map h = 1 −2p is an isometry with h^{2} = 1 and hJ^{♯}⊆J^{♯}; so
hJ^{♯}= J^{♯}, and h −1 = −2p ∈2n. Conversely let h = 1 + 2X be an isometry of J with
X ∈n. As n is closed under products, h^{2} −1 = 4 (X + X^{2}) lies in 4n; so h^{2} = 1, by (a).
Hence p = −X satisfies p^{2} = p, and h^{†} = h^{−1} = h gives p^{†} = p: the map p is an orthogonal
projection.
(c) The set of isometries in (b) is finite, it contains 1, and it is closed under products
because n is; so it is a group, of exponent at most two, hence abelian. Hence the elements
p, p^{′} of B(J) commute; therefore pp^{′}, p (1 −p^{′}) and 1 −(1 −p)(1 −p^{′}) are orthogonal
projections, and they lie in n. We have (1 −2p)(1 −2p^{′}) = 1 −2 (p + p^{′} −2pp^{′}). Distinct
atoms have product zero, hence orthogonal images; so there are at most r atoms. The
finite set B(J) is a Boolean algebra with meet pp^{′}, join p + p^{′} −pp^{′} and relative complement
p −pp^{′}, and its greatest element is the join of all its elements; hence every element is the
join, that is, the sum, of the atoms below it.
(d) Let p ∈B(J) and P = pJ^{♯}⊆J. Then J^{♯}= P ⊥(1 −p)J^{♯}, and J = (J^{♯})^{♯}is
the orthogonal sum of the dual P ^{♯}of P, taken in P_{Q}, and of a lattice in the orthogonal
complement; so P ^{♯}= J ∩P_{Q}. Now P ⊆J gives P ⊆P ^{♯}, and J ⊆J^{♯}gives P ^{♯}⊆J^{♯}∩P_{Q} = P.
Hence P = P ^{♯}is unimodular, and a summand of J.
Conversely, if J = P ⊥P ^{′} with P unimodular, then J^{♯}= P ⊥P ^{′♯}, and the orthogonal
projection onto P_{Q} maps J^{♯}onto P ⊆J.
For p, p^{′} ∈B(J) we have pp^{′} = p^{′} if and only if p^{′}J^{♯}⊆pJ^{♯}. The orthogonal summands
of the unimodular lattice pJ^{♯}are unimodular, and they are the unimodular summands of
J that lie in pJ^{♯}; this proves the assertion on atoms. If b(u, u) = 1, then b(·, u) u is an
orthogonal projection of rank one, which maps J^{♯}into Zu and u to u.

reference dependencies: 2.1, 2.2, J

reference contract: Proposition 2.3 (Isometries that act trivially on J^{♯}/2J).
(a) If h ∈O(J) and h −1 ∈4n, then h = 1.
(b) The map p ↦1 −2p is a bijection of B(J) onto {h ∈O(J) : h −1 ∈2n}.
(c) The elements of B(J) commute with each other, and for p, p^{′} ∈B(J) the maps pp^{′},
p −pp^{′} and p + p^{′} −pp^{′} lie in B(J). With the order ≤, B(J) is a finite Boolean
algebra with least element 0. The product of 1 −2p and 1 −2p^{′} is 1 −2q, where
q = p + p^{′} −2pp^{′} is the symmetric difference of p and p^{′}. There are at most r atoms,
and every p ∈B(J) is the sum of the atoms p^{′} ≤p.
(d) The map p ↦pJ^{♯}is a bijection of B(J) onto the set of unimodular orthogonal
summands of J; the atoms correspond to the indecomposable unimodular summands.
If u ∈J has norm one, then p = b(·, u) u is an atom, and pJ^{♯}= Zu.

### 2.5

The chosen source and target bases identify n with integer matrices, and the intervening basis change eₖ = Σₗ Gₗₖ e*ₗ gives the composition matrix xGy. Applying the rank-one projection to e*ⱼ gives uⱼu.

Since XJ♯ ⊆ J ⊆ J♯, the map 1 + 2X preserves 2^κ J and is invertible on the quotient by the finite geometric series in −2X, since (−2X)^κ vanishes there. Two maps induce the same action precisely when their matrices agree modulo 2^(κ−1), since the e*ⱼ generate J♯. Composition gives x ∗ y, so these actions identify Γ with a group with identity 0.

For z in Γᵢ the corrections to x + z in the two product orders are divisible by 2^(i+1). The cosets equal x + Γᵢ because multiplication of z by I + 2xG on the left or I + 2Gx on the right is invertible modulo 2^(κ−1). Thus Γᵢ is normal and the next layer is central with the asserted additive law.

An isometry inducing x lies in 1 + 2n, hence is 1 − 2p by 2.3(b), and conversely every such reflection induces a member of H. If its residue lies in Γ₁ then it belongs to 1 + 4n and is trivial by 2.3(a). This proves injectivity even after reduction modulo 2. By 2.3(c) the commuting atom reflections generate this elementary abelian group with at most r generators.

Elements use r²(κ−1) bits. Products and geometric-series inverses use polynomial time in κ and the bit length of G. Use binary matrices as the chosen representatives of the layer coordinates.

parent dependencies: 2.3, 2.4

parent contract: Lemma 2.5 (Properties of Γ).
(a) The map x ↦X is an isomorphism of groups Z^{r×r} →n. If x and y are the matrices
of X and Y , then xGy is the matrix of XY = X ◦Y . For a vector u = ∑
_{i} u_{i}e_{i} of
norm one, the projection b(·, u) u has the matrix (u_{i}u_{j})_{i,j}.
(b) Γ is a group with neutral element 0. It acts faithfully on J^{♯}/2^{κ}J; the class of x acts
as 1 + 2X.
(c) The Γ_{i} are normal subgroups, and x ∗Γ_{i} = x + Γ_{i} = Γ_{i} ∗x for all x ∈Γ. For
i ≤κ−2 the map z ↦2^{i}z induces an isomorphism of F^{r×r}
2
onto Γ_{i}/Γ_{i+1}, and Γ_{i}/Γ_{i+1}
is contained in the center of Γ/Γ_{i+1}.
(d) H is the subgroup of those elements of Γ whose action on J^{♯}/2^{κ}J is induced by
an isometry of J. It is an elementary abelian 2-group, isomorphic to the group of
isometries of J that act trivially on J^{♯}/2J; it is generated by at most r elements; and
H ∩Γ_{1} = {0}.

parent proof:

Proof. (a) The first assertion holds because (e^{∗}
_{j}) is a basis of J^{♯}, and (e_{i}) one of J. We
have XY e^{∗}
_{j} = ∑
_{k} y_{kj}Xe_{k} = ∑
_{k,l} y_{kj}G_{lk}Xe^{∗}
_{l} = ∑
_{i}(xGy)_{ij}e_{i}. Moreover b(e^{∗}
_{j}, u) u = u_{j}u.
(b) As X(2^{κ}J) ⊆2^{κ}J, the map 1 + 2X acts on J^{♯}/2^{κ}J. The maps 1 + 2X and 1 + 2X^{′}
act in the same way if and only if 2(X −X^{′})J^{♯}⊆2^{κ}J, that is, x ≡x^{′} mod 2^{κ−1}. We have
(1 + 2X)(1 + 2Y ) = 1 + 2 (X + Y + 2XY ), and by (a) the matrix of X + Y + 2XY is x ∗y.
As (2X)^{κ}J^{♯}⊆2^{κ}J, the inverse of 1 + 2X on J^{♯}/2^{κ}J is ∑
_{i<κ}(−2X)^{i}, which is of the same
form.
(c) For z ∈Γ_{i} we have x ∗z = x + (1 + 2xG) z and z ∗x = x + z (1 + 2Gx). The matrices
1 + 2xG and 1 + 2Gx are invertible modulo 2^{κ−1}; so x ∗Γ_{i} = x + Γ_{i} = Γ_{i} ∗x. For x ∈Γ_{i}
this shows that the finite set Γ_{i}, which contains 0, is closed under products; hence Γ_{i} is a
subgroup, and it is normal. If z ∈Γ_{i}, then x ∗z and z ∗x both lie in x + z + Γ_{i+1}; so they
agree modulo Γ_{i+1}, and the product on Γ_{i}/Γ_{i+1} is induced by the addition of matrices.
(d) If h ∈O(J) induces the action of 1+2X, then (h−1−2X)J^{♯}⊆2^{κ}J, and h−1 ∈2n;
so h = 1 −2p with p ∈B(J), by Proposition 2.3(b), and x is the class of the matrix of
−p. Conversely, the class of the matrix of −p acts as the isometry 1 −2p. If this class
lies in Γ_{1}, then p ∈2n and 1 −2p ∈1 + 4n; so p = 0, by Proposition 2.3(a). Therefore
the homomorphism that maps the isometry 1 −2p to the class of the matrix of −p is
injective, and so is its composition with the reduction modulo 2; and H ∩Γ_{1} = {0}. By
Proposition 2.3(c) every element of B(J) is a symmetric difference of atoms; hence H is
generated by at most r elements.
For unimodular J the group Γ acts on J/2^{κ}J as the principal congruence subgroup of
level 2 of GL_{r}(Z/2^{κ}), and Γ_{i} as that of level 2^{i+1}. The elements of Γ are in bijection with
the bit strings of length r^{2}(κ −1), and products and inverses can be computed in time
polynomial in κ and the bit length of G. We also regard z ∈F^{r×r}
2
as a matrix with entries
0 and 1, so that 2^{i}z is an element of Γ_{i}.

reference dependencies: 2.3, 2.4

reference contract: Lemma 2.5 (Properties of Γ).
(a) The map x ↦X is an isomorphism of groups Z^{r×r} →n. If x and y are the matrices
of X and Y , then xGy is the matrix of XY = X ◦Y . For a vector u = ∑
_{i} u_{i}e_{i} of
norm one, the projection b(·, u) u has the matrix (u_{i}u_{j})_{i,j}.
(b) Γ is a group with neutral element 0. It acts faithfully on J^{♯}/2^{κ}J; the class of x acts
as 1 + 2X.
(c) The Γ_{i} are normal subgroups, and x ∗Γ_{i} = x + Γ_{i} = Γ_{i} ∗x for all x ∈Γ. For
i ≤κ−2 the map z ↦2^{i}z induces an isomorphism of F^{r×r}
2
onto Γ_{i}/Γ_{i+1}, and Γ_{i}/Γ_{i+1}
is contained in the center of Γ/Γ_{i+1}.
(d) H is the subgroup of those elements of Γ whose action on J^{♯}/2^{κ}J is induced by
an isometry of J. It is an elementary abelian 2-group, isomorphic to the group of
isometries of J that act trivially on J^{♯}/2J; it is generated by at most r elements; and
H ∩Γ_{1} = {0}.

### 3.8

Within a fixed (Gram(B),T) label, equal-Gram bases differ by a unique isometry of J♯ and hence of J. If their reduced bases agree, the isometry is trivial by 2.3(a), as agreeing on the reduced basis gives (h−1)J♯⊆2^κJ⊆4J. This gives injective labels and unit normalization. A translate by a class g can meet a label only if the isometry between the corresponding bases realizes g on the quotient, as the bases generate it. By 2.5(d), this requires g∈H. Each g∈H permutes the bases within each Gram class and preserves f(B,T), so fixes Θ. This proves hiding.

Proof. Let (v_{i}) be the basis of J^{♯}that Lemma A.1 computes from (χ_{i}); its Gram–Schmidt
vectors have norm at most R^{1/2}. We have κ ≥6, by (3.2), and the vectors χ_{i} have norm at
most R^{1/2} ≤s_{∗}; hence Θ is defined. Let D(Y ) = ∏
_{j} D_{J}♯_{,s}(y_{j}) for Y ∈(J^{♯})^{ν}, in the notation
of Appendix A.2. By (3.1) the squared amplitudes of Θ are the conditional probabilities
D(Y )/D(Y), for Y ∈Y. For Y ∈Y let F(Y ) be the string of the three entries in (3.1),
and for other Y let F(Y ) = ⋆, a fixed string that is not of this form. By label injectivity and Lemma 3.3, F is injective on Y.
Step 1: recovery of Y from F(Y ). We define a function F ^{′} from strings to tuples; put
F ^{′}(⋆) = 0. For other strings let a ∈(J^{♯}/2^{κ}J)^{r} and T be the first and the last entry of the
string. For each j ≤ν and each i let α_{ij} ∈(−2^{κ−1}, 2^{κ−1}] be the number to which b(y, χ_{i})
is congruent modulo 2^{κ} for all y in the class ∑
_{l} a_{l}T_{lj}, and let y^{′}
_{j} be the vector of J_{Q} with
b(y^{′}
_{j}, χ_{i}) = α_{ij} for all i. If y^{′}
_{j} ∈J^{♯}for all j, the value of F ′ is (y^{′}
_{j})_{j}, and otherwise 0. If
Y ∈Y has |b(y_{j}, χ_{i})| < 2^{κ−1} for all i and j, then F ^{′}(F(Y )) = Y , as Y = B_{Y} T_{Y} .
Step 2: the circuit. Lemma A.11 applies to J^{♯}, the basis (v_{i}), the width s and d in place
of a^{2}, as s = (dR)^{1/2} and e^{−πd} ≤1/(24r). By ν applications with the error bound ε/ν,
and with a bound poly(β, d) for the total bit length of the data in place of β, the circuit
prepares a state within ε + 5rν e^{−πd} of ∑
_{Y} D(Y )^{1/2}|Y ⟩. Then the circuit computes F(Y )
into fresh qubits, and subtracts F ^{′}(F(Y )) from the register of Y . These operations map
∑
_{Y} D(Y )^{1/2}|Y ⟩⊗|0⟩to the unit vector
Ξ =
∑
_{Y} D(Y )^{1/2}|Y −F ′(F(Y ))⟩|F(Y )⟩.
Step 3: the error. Let Y^{′} be the set of tuples with |b(y_{j}, χ_{i})| < 2^{κ−1} for all i and j, and
δ = 1 −D(Y ∩Y^{′}). The coefficient of |F(Y )⟩in Θ is (D(Y )/D(Y))^{1/2} for Y ∈Y; the
first register of Ξ contains 0 in the terms with Y ∈Y ∩Y^{′}; and no coefficient is negative.
Therefore ⟨|0⟩⊗Θ, Ξ⟩≥D(Y ∩Y^{′}) D(Y)^{−1/2} ≥1 −δ, and ∥Ξ −|0⟩⊗Θ∥≤(2δ)^{1/2}. We
show that δ ≤(ν + r + rν) e^{−d}; as ν = 4rd and d ≥9 + 4 ln r, the term 5rν e^{−πd} is at
most (
√
3 −
√
2) (rν e^{−d})^{1/2}, and the assertion follows. In the following estimates the tuple
Y = (y_{j})_{j} has the distribution D.
• Norms. By Lemma A.2(b) for A = 1 and x = d, in the form of Remark A.3, and
because ^{s2}
_{π} (r + 2d) ≤s^{2}
_{∗}, we have ∥y_{j}∥> s_{∗}with probability at most e^{−d}.
• Rank. By Lemma A.6(a) for the width s/2 ≥R^{1/2}, ρ_{2/s}(J) ≤(1 + 2.01 e^{−πd/4})^{r} ≤(3/2),
as πd/4 ≥7 + ln r. Hence, by Lemma A.6(b), a sample lies in a given proper subspace
with probability at most (3/4). Divide the indices 1, . . . , ν into r blocks of 4d indices. If
the vectors y_{j} with indices in the blocks that precede a given block do not span J_{Q},
then, conditionally on these vectors, all vectors y_{j} with indices in the given block lie
in their span with probability at most ((3/4))^{4d} ≤e^{−d}. If Y does not span J_{Q}, then for
some block the vectors y_{j} with indices in the preceding blocks do not span J_{Q} and
those with indices in this block lie in their span.
• Inner products. By Lemma A.2(b) for the operator y ↦b(χ_{i}, y)χ_{i}, whose trace and
norm are at most R, and for x = d, we have
|b(y_{j}, χ_{i})| ≥s R^{1/2} 1 + (2d)^{1/2}
(2π)^{1/2}
= R d_{1/2} 1 + (2d)^{1/2}
(2π)^{1/2}
with probability at most e^{−d}; and the right-hand side is less than dR ≤2^{κ−1}, by (3.2),
as 1 + (2d)^{1/2} < (2πd)^{1/2}.

parent dependencies: 3.5, 3.3, foundations

parent contract: Proposition 3.8 (Preparation of the class state). Let the following be given:
• rational numbers R ≥2 and 0 < ε ≤
1
_{2}, and a full-rank set (χ_{i})_{i≤r} in J^{♯}with
∥χ_{i}∥^{2} ≤R; let G, (χ_{i}), R and ε have at most β bits in total;
• integers d ≥9 + 4 ln r and κ with
2^{κ} ≥2dR.
(3.2)
Put ν = 4rd, s^{2} = dR and s^{2}
_{∗}=
1
_{3}s^{2}(r + 2d), and let Θ be the class state for these
parameters. Then there is a unitary circuit that takes G and (χ_{i}) as input (Definition A.8
and Convention A.9), maps |0⟩to within
(3 (ν + r + rν) e^{−d})^{1/2} + ε
of Θ ⊗|0⟩, and can be constructed from r, β, R, d, κ and ε in poly(β, d, κ, log(1/ε)) steps.

parent proof:

Proof. Let (v_{i}) be the basis of J^{♯}that Lemma A.1 computes from (χ_{i}); its Gram–Schmidt
vectors have norm at most R^{1/2}. We have κ ≥6, by (3.2), and the vectors χ_{i} have norm at
most R^{1/2} ≤s_{∗}; hence Θ is defined. Let D(Y ) = ∏
_{j} D_{J}♯_{,s}(y_{j}) for Y ∈(J^{♯})^{ν}, in the notation
of Appendix A.2. By (3.1) the squared amplitudes of Θ are the conditional probabilities
D(Y )/D(Y), for Y ∈Y. For Y ∈Y let F(Y ) be the string of the three entries in (3.1),
and for other Y let F(Y ) = ⋆, a fixed string that is not of this form. By Theorem 3.5 and
Lemma 3.3, F is injective on Y.
Step 1: recovery of Y from F(Y ). We define a function F ^{′} from strings to tuples; put
F ^{′}(⋆) = 0. For other strings let a ∈(J^{♯}/2^{κ}J)^{r} and T be the first and the last entry of the
string. For each j ≤ν and each i let α_{ij} ∈(−2^{κ−1}, 2^{κ−1}] be the number to which b(y, χ_{i})
is congruent modulo 2^{κ} for all y in the class ∑
_{l} a_{l}T_{lj}, and let y^{′}
_{j} be the vector of J_{Q} with
b(y^{′}
_{j}, χ_{i}) = α_{ij} for all i. If y^{′}
_{j} ∈J^{♯}for all j, the value of F ′ is (y^{′}
_{j})_{j}, and otherwise 0. If
Y ∈Y has |b(y_{j}, χ_{i})| < 2^{κ−1} for all i and j, then F ^{′}(F(Y )) = Y , as Y = B_{Y} T_{Y} .
Step 2: the circuit. Lemma A.11 applies to J^{♯}, the basis (v_{i}), the width s and d in place
of a^{2}, as s = (dR)^{1/2} and e^{−πd} ≤1/(24r). By ν applications with the error bound ε/ν,
and with a bound poly(β, d) for the total bit length of the data in place of β, the circuit
prepares a state within ε + 5rν e^{−πd} of ∑
_{Y} D(Y )^{1/2}|Y ⟩. Then the circuit computes F(Y )
into fresh qubits, and subtracts F ^{′}(F(Y )) from the register of Y . These operations map
∑
_{Y} D(Y )^{1/2}|Y ⟩⊗|0⟩to the unit vector
Ξ =
∑
_{Y} D(Y )^{1/2}|Y −F ′(F(Y ))⟩|F(Y )⟩.
Step 3: the error. Let Y^{′} be the set of tuples with |b(y_{j}, χ_{i})| < 2^{κ−1} for all i and j, and
δ = 1 −D(Y ∩Y^{′}). The coefficient of |F(Y )⟩in Θ is (D(Y )/D(Y))^{1/2} for Y ∈Y; the
first register of Ξ contains 0 in the terms with Y ∈Y ∩Y^{′}; and no coefficient is negative.
Therefore ⟨|0⟩⊗Θ, Ξ⟩≥D(Y ∩Y^{′}) D(Y)^{−1/2} ≥1 −δ, and ∥Ξ −|0⟩⊗Θ∥≤(2δ)^{1/2}. We
show that δ ≤(ν + r + rν) e^{−d}; as ν = 4rd and d ≥9 + 4 ln r, the term 5rν e^{−πd} is at
most (
√
3 −
√
2) (rν e^{−d})^{1/2}, and the assertion follows. In the following estimates the tuple
Y = (y_{j})_{j} has the distribution D.
• Norms. By Lemma A.2(b) for A = 1 and x = d, in the form of Remark A.3, and
because ^{s2}
_{π} (r + 2d) ≤s^{2}
_{∗}, we have ∥y_{j}∥> s_{∗}with probability at most e^{−d}.
• Rank. By Lemma A.6(a) for the width s/2 ≥R^{1/2}, ρ_{2/s}(J) ≤(1 + 2.01 e^{−πd/4})^{r} ≤(3/2),
as πd/4 ≥7 + ln r. Hence, by Lemma A.6(b), a sample lies in a given proper subspace
with probability at most (3/4). Divide the indices 1, . . . , ν into r blocks of 4d indices. If
the vectors y_{j} with indices in the blocks that precede a given block do not span J_{Q},
then, conditionally on these vectors, all vectors y_{j} with indices in the given block lie
in their span with probability at most ((3/4))^{4d} ≤e^{−d}. If Y does not span J_{Q}, then for
some block the vectors y_{j} with indices in the preceding blocks do not span J_{Q} and
those with indices in this block lie in their span.
• Inner products. By Lemma A.2(b) for the operator y ↦b(χ_{i}, y)χ_{i}, whose trace and
norm are at most R, and for x = d, we have
|b(y_{j}, χ_{i})| ≥s R^{1/2} 1 + (2d)^{1/2}
(2π)^{1/2}
= R d_{1/2} 1 + (2d)^{1/2}
(2π)^{1/2}
with probability at most e^{−d}; and the right-hand side is less than dR ≤2^{κ−1}, by (3.2),
as 1 + (2d)^{1/2} < (2πd)^{1/2}.

reference dependencies: 3.5, 3.3, foundations

reference contract: Proposition 3.8 (Preparation of the class state). Let the following be given:
• rational numbers R ≥2 and 0 < ε ≤
1
_{2}, and a full-rank set (χ_{i})_{i≤r} in J^{♯}with
∥χ_{i}∥^{2} ≤R; let G, (χ_{i}), R and ε have at most β bits in total;
• integers d ≥9 + 4 ln r and κ with
2^{κ} ≥2dR.
(3.2)
Put ν = 4rd, s^{2} = dR and s^{2}
_{∗}=
1
_{3}s^{2}(r + 2d), and let Θ be the class state for these
parameters. Then there is a unitary circuit that takes G and (χ_{i}) as input (Definition A.8
and Convention A.9), maps |0⟩to within
(3 (ν + r + rν) e^{−d})^{1/2} + ε
of Θ ⊗|0⟩, and can be constructed from r, β, R, d, κ and ε in poly(β, d, κ, log(1/ε)) steps.

### 4.4

Write K = HΓᵢ₊₁ and let C = Γᵢ/Γᵢ₊₁ with binary matrix coordinates as in 2.5(c). Each Φⱼ lies in the Γᵢ₊₁-fixed space, which is Γ-invariant by normality. There the central binary group C acts, and the Hadamard steps resolve Φⱼ into components vⱼ,η in its character spaces: vⱼ,η = |C|⁻¹ Σ_z (−1)^(η·z) Δⱼ(2^i z)Φⱼ. Character orthogonality gives orthogonal projectors, which commute with the action of Γ by centrality.

For g outside HΓᵢ, each component has ⟨vⱼ,η, Δⱼ(g)vⱼ,η⟩ = 0: by the projector identity this is the character average of ⟨Φⱼ, Δⱼ(g ∗ 2^i z)Φⱼ⟩, all zero by hiding K. For g in HΓᵢ write g = k ∗ 2^i z₀ with k in K. Since Φⱼ is fixed by k and k commutes with the projectors, g acts on vⱼ,η by (−1)^(η·z₀).

In each branch labelled by (ηⱼ), the least binary dependence y exists because w = r²+1. It is computed by expressing the first dependent column in the independent preceding columns, with coefficient 1 on that column and zeros afterward. This is least because any relation with a later highest index has larger binary value. The branch is a tensor product of the vⱼ,ηⱼ, and Δ(g) acts on the nonempty set selected by y. Outside HΓᵢ its overlap with the original branch is zero by the component calculation. Inside HΓᵢ it fixes the branch because the selected characters multiply to 1. The action preserves the orthogonal labels, so the entire unit vector hides HΓᵢ. All steps are coherent, with the linear algebra performed reversibly by Convention A.9.

parent dependencies: 4.2

parent contract: Proposition 4.4 (Subgroup state conversion; following [II24, Lemma 2]). The state Φ
obtained in Construction 4.3 hides HΓ_{i} with respect to the representation ∆.

parent proof:

Construction 4.3 (Subgroup state conversion). Let 0 ≤i < k, and for j ≤w let Φ_{j} be a
state that hides HΓ_{i+1}, in a Γ-register with representation ∆_{j}. The following operations
are applied to Φ_{1} ⊗· · · ⊗Φ_{w}.
1. For each j, apply Hadamard gates to r^{2} fresh qubits, then the operation |z⟩|Ξ⟩↦
|z⟩∆_{j}(2^{i}z)|Ξ⟩, and again Hadamard gates to the r^{2} qubits; let η_{j} denote the contents
of these qubits.
2. Compute into w fresh qubits the vector y ≠ 0 of F^{w}
_{2} with ∑
_{j} y_{j}η_{j} = 0 for which the
integer ∑
_{j} y_{j}2^{j−1} is least.
The group Γ acts on all these qubits by the representation
∆(g) =
∑
_{y}|y⟩⟨y| ⊗
⊗
_{j: yj=1} ∆_{j}(g),
where the summand with index y acts as the identity on the registers j with y_{j} = 0 and on
the qubits that contain the η_{j}.

Proof. The η_{j} are r^{2} + 1 vectors in a space of dimension r^{2}; so y exists. The first operation
maps |0⟩⊗Φ_{j} to ∑
_{η}|η⟩⊗P_{η}Φ_{j}. Hence Φ = ∑
_{η}|η⟩|y(η)⟩⊗⊗
_{j} P_{ηj}Φ_{j}, where now η = (η_{j})_{j≤w}
runs through (F^{r×r}
2
)^{w}, and
⟨Φ, ∆(g)Φ⟩=
∑
η
∏
_{j: y(η)j=1}⟨P_{ηj}Φ_{j}, ∆_{j}(g)P_{ηj}Φ_{j}⟩
∏
_{j: y(η)j=0}∥P_{ηj}Φ_{j}∥^{2}.
By Lemma 4.2(b), each product over the j with y(η)_{j} = 1 vanishes for g ∉HΓ_{i}, as
y(η) ≠ 0.
Let g ∈HΓ_{i} = HΓ_{i+1}Γ_{i}, so that g ∈HΓ_{i+1} ∗2^{i}v for some v.
Then the
first product is (−1)^{η′·v} ∏
_{j: y(η)j=1}∥P_{ηj}Φ_{j}∥^{2} with η^{′} = ∑
_{j} y(η)_{j}η_{j} = 0; hence the sum is
∑
η
∏
_{j}∥P_{ηj}Φ_{j}∥^{2} = ∏
_{j}∥Φ_{j}∥^{2} = 1.
The operations in Construction 4.3 are unitary; neither the η_{j} nor y is measured.

reference dependencies: 4.2

reference contract: Proposition 4.4 (Subgroup state conversion; following [II24, Lemma 2]). The state Φ
obtained in Construction 4.3 hides HΓ_{i} with respect to the representation ∆.

### 4.11

To build a register at level i, take a full w-ary tree of depth k−i with Prep at the leaves and Construction 4.3 bottom-up at the internal nodes. The ideal leaf hides H=HΓ_k since Γ_k is trivial. Proposition 4.4 makes each ideal parent hide the next larger subgroup, giving HΓᵢ at the root. Each controlled action sends the same input g to children selected by the node's stored y and identity to the others, with temporary controls uncomputed by A.9. It acts at most once per node of a subtree, so a depth-d action costs O(w^d poly(Q)). Each tree level therefore contributes O(w^(k−i) poly(Q)) to preparation, including its conversion arithmetic. Denote the resulting unitary preparation by Uᵢ.

Use 4.7 with μ fresh Uᵢ registers and map F in each batch. In an ideal batch on n bits hiding K, the Gram factor for v,v′ is the indicator of F(v)⁻¹∗F(v′)∈K. If that is v+v′∈S for a subspace S, grouping pairs by their sum gives probability 2^(−n) Σ_{z∈S}(−1)^(o·z) for outcome o. This is uniform on S⊥. If dim S⊥≤r², the probability its μ samples miss spanning is at most 2^(r²−μ), since each of at most 2^(r²) hyperplanes contains all samples with probability 2^(−μ).

Algorithm 4.10 (following [IMS03, proof of Theorem 13]). For i=1 take F(z)=z on the binary matrix space. By reduction modulo 2 in 2.5, the test is the sum lying in S=H mod 2. Compute the samples' common annihilator by elimination and take its first r basis elements, padding with zeros. When the batch succeeds this list gives basis residues for H padded with zeros.

For i=2,…,k, for each list element g take F(a,z)=g^a∗2^(i−1)z. On a correct prefix g∈HΓᵢ₋₁. Modulo Γᵢ this subgroup is the direct product of the image of H and the central layer Γᵢ₋₁/Γᵢ, using H∩Γ₁={0} in 2.5. If z_g is g's binary layer coordinate, F has coordinate az_g+z and K=HΓᵢ is its zero-coordinate subgroup. Thus S={(0,0),(1,z_g)}. If the sample annihilator has a unique vector (1,z), found by elimination, update to g∗2^(i−1)z; otherwise use zero. A correct batch kills the layer and preserves the residue modulo 2. At i=k the elements lie in H and generate by injectivity modulo 2.

Both batch types have dim S⊥≤r². There are at most κ(r+1) batches, so their conditional errors sum to at most 1/16 by the chosen μ. The leaf count is at most μw^(k−1)(1+r/(w−1))≤N. Prepare all trees before sampling. Replacing the leaves by ideal states changes the combined state by at most Nε₁ by unitarity and telescoping, hence the final event probability by at most Nε₁ by A.10(c). Preparation and controlled action have polynomial cost in Q per leaf since k=O(Q) by the group product width. Elimination and the reversible controlled maps also take polynomial overhead by A.9.

parent dependencies: 4.6, 4.8, 4.9, foundations

parent contract: Theorem 4.11 (Generators of H). In the situation of Corollary 4.6, let
N = 2 µ w^{κ−2}.
(4.1)
Then Algorithm 4.10 can be carried out by a circuit of size at most N poly(Q) that contains
at most N applications of Prep. With probability at least 1 −(1/16) −Nε_{1} its output generates
H.

parent proof:

Algorithm 4.10 (Lifting; following [IMS03, proof of Theorem 13]). The algorithm uses
the circuits U_{1}, . . . , U_{k} of Corollary 4.6. Its output is a list of r elements of Γ.
1. Apply U_{1} to µ sets of fresh qubits, one after the other, and apply Fourier sampling to
each register with respect to the map of Lemma 4.9(a). Compute a basis of the space
of vectors orthogonal to all outcomes, and let L_{1} be the list of its first r members
(of all members, followed by entries 0 up to length r, if there are fewer than r), as
elements of Γ.
2. For i = 2, . . . , k: let L_{i} be the empty list; for each g ∈L_{i−1}, apply U_{i} to µ sets of
fresh qubits, and apply Fourier sampling to each register with respect to the map of
Lemma 4.9(b). If the space of vectors orthogonal to all outcomes contains exactly one
vector (1, z), append g ∗2^{i−1}z to L_{i}; otherwise append 0.
The output is L_{k}.

Proof. Step 1: the size of the circuit. As w −1 = r^{2}, the circuit Prep is applied at most
µ w^{k−1} +
∑
_{i≥2} rµ w^{k−i} ≤µ w^{k−1}(
1 +
r
w −1
)
≤N
times. By Corollary 4.6, the sizes of U_{i} and of the circuit for the controlled action are at
most k^{2}w^{k−i} poly(Q), and k ≤CQ, as a circuit for products in Γ computes r^{2}k bits; hence
the size of the circuit is at most N poly(Q).
Step 2: the approximation error. As the U_{i} act on fresh qubits and do not depend on
outcomes, we may assume that they are applied first. If the states that the U_{i} prepare are
replaced by the states of Corollary 4.6 that hide HΓ_{i}, then by Fact A.10(c) the probability
of an event changes by at most Nε_{1}.
Step 3: the output. After this replacement, each of the at most 1+r(k −1) ≤κ(r +1) spaces
S of Lemma 4.9 is found with probability at least 1 −1/(16κ(r + 1)), given that the spaces
on which it depends have been found, by Lemma 4.8 with D = r^{2}. Suppose that all of them
are found. By Lemma 4.9, L_{1} is a list of elements of HΓ_{1} whose nonzero residues modulo 2
form a basis of the space S of Lemma 4.9(a), and by induction L_{i} is a list of elements of
HΓ_{i} with the same residues modulo 2. Hence L_{k} consists of elements of H. It generates H,
because the reduction modulo 2 is injective on H.

reference dependencies: 4.6, 4.8, 4.9, foundations

reference contract: Theorem 4.11 (Generators of H). In the situation of Corollary 4.6, let
N = 2 µ w^{κ−2}.
(4.1)
Then Algorithm 4.10 can be carried out by a circuit of size at most N poly(Q) that contains
at most N applications of Prep. With probability at least 1 −(1/16) −Nε_{1} its output generates
H.

### 5.1

From R≥2, λ≥3, r≤2^(λ−3), and R≤2^(λ−2). Hence d=16λ²≥9+4 ln r and 2^(κ−2)≥dR/2>R.

Minimality of κ gives κ−2≤log(dR)≤λ+2+2log λ≤3λ for λ≥3, so κ≤4λ. Using r+1≤2^(λ−2) gives μ≤2^(2λ−6)+λ+log λ+5≤2^(2λ). Since w≤2^(2λ), we get log N≤1+2λ+6λ²≤7λ². Also 3(ν+r+rν)≤576r²λ², with base-two logarithm at most 10+4λ. Thus log(3(ν+r+rν)e^(−d))≤10+4λ−23λ²≤−8−14λ²≤−2log(16N).

For (c), λ=O(log(4m)), κ−2≤log(dR)≤2log m+2log log(4m)+O(1), and log w≤2log m+O(1). Their product is at most 4log²m+4log m log log(4m)+O(log(4m)). Since log μ=O(log(4m)), exponentiation gives the stated bound.

parent dependencies: params

parent contract: Lemma 5.1 (Bounds for the parameters).
(a) d ≥9 + 4 ln r, and 2^{κ−2} > R.
(b) log N ≤7λ^{2}, and
(3 (ν + r + rν) e^{−d})^{1/2} ≤1/(16N).
(c) If
m
≥
1 is an integer with r
≤
m + 1 and R
≤
145m^{2}, then N
≤
m^{4 log m+4 log log 4m} (4m)^{C} with an absolute constant C.

parent proof:

Proof. As R ≥2, we have λ ≥log 8r; so λ ≥3 and log r ≤λ −3. Moreover log R ≤λ −2.
(a) d ≥144 + 16(λ^{2} −9) ≥9 + 4 ln r; and 2^{κ−2} ≥(1/2)dR > R.
(b) By the choice of κ,
κ ≤log(4dR) ≤2 + (4 + 2 log λ) + (λ −2) = λ + 2 log λ + 4 ≤4λ.
Hence log(16κ(r+1)) ≤4+(2+log λ)+(λ−2) = λ+log λ+4, and µ ≤2^{2λ−6}+λ+log λ+5 ≤
2^{2λ}; and log w ≤2λ −5, as r^{2} + 1 ≤2r^{2}. Hence
log N ≤1 + 2λ + (λ + 2 log λ + 2) 2λ = 2λ^{2} + 4λ log λ + 6λ + 1 ≤7λ^{2},
as λ ≥3 and hence log λ ≤0.53 λ. As ν ≥r ≥1, 3 (ν + r + rν) ≤9rν = 36 r^{2}d = 576 r^{2}λ^{2},
so that log
(3(ν + r + rν)e^{−d}) ≤9.2 + 2 (λ −3) + 2 log λ −23λ^{2} ≤−8 −14λ^{2}; and half of
this is at most −log(16N).
(c) In this case log λ ≤log log 4m + C, κ −2 ≤log(dR) ≤2 log m + 2 log log 4m + C
and log w ≤2 log m + C; so (κ −2) log w ≤4 log^{2} m + 4 log m log log 4m + C log 4m, and
log µ ≤C log 4m.

reference dependencies: params

reference contract: Lemma 5.1 (Bounds for the parameters).
(a) d ≥9 + 4 ln r, and 2^{κ−2} > R.
(b) log N ≤7λ^{2}, and
(3 (ν + r + rν) e^{−d})^{1/2} ≤1/(16N).
(c) If
m
≥
1 is an integer with r
≤
m + 1 and R
≤
145m^{2}, then N
≤
m^{4 log m+4 log log 4m} (4m)^{C} with an absolute constant C.

### 5.2

Use Prep and the hiding contract from 3.8 with error parameter 1/(16N), where the transformed bit bound is polynomial in β. By 5.1(b) the preparation error is at most 1/(8N). The circuits required in 4.11 have Q = poly(β), since κ, d and log N have polynomial bit bounds and the action is modular arithmetic. Thus 4.11 obtains generators of H with probability at least 1−1/16−1/8 > 3/4.

For each returned matrix class x choose a representative X ∈ n. The integers −b(Xχᵢ,χⱼ) have residues modulo 2^(κ−1) independent of this choice, since b(J,J♯) ⊆ ℤ. Use centered representatives of all these pairings to determine p uniquely by linear algebra, and discard p unless p²=p=p† and pJ♯⊆J. For a genuine class −p₀, the true pairings b(p₀χᵢ,χⱼ) have absolute value at most R < 2^(κ−2) by 5.1(a), so this recovers p₀ exactly.

The retained projections commute by 2.3(c). Compute their occupied joint eigenspaces by starting with the rational ambient space and successively splitting each current space into its intersections with the next projection's kernel and image, deleting zero spaces. Drop the space with all eigenvalues zero. There are at most r nonzero spaces at each step. Each resulting orthogonal projection is a product of the retained projections or their complements, with at least one retained projection as a factor. Therefore it lies in n and belongs to B(J). Return the corresponding unimodular summands by 2.3(d), taking HNF bases of the projected dual lattice and sorting.

If the classes generate H, every member of B(J) is a symmetric difference of retained projections, by the reflection correspondence and injectivity in 2.5(d). Thus every projection in B(J) is a union of the computed nonzero label spaces, and the computed projections themselves lie in B(J). They are exactly its atoms. The joint spaces may be computed by stacking kernel constraints from the original retained projections, so rational elimination has polynomial bit cost without iterative growth of equation lengths. Recover each projector from an exact rational basis and its Gram inverse. Pad the lists of at most r entries with blanks and compute all classical operations reversibly by A.9. With parameters fixed by Table 5.1, this gives the required uniform family and size.

parent dependencies: 2.3, 2.5, 3.8, 4.6, 4.11, 5.1

parent contract: Theorem 5.2 (Unimodular summands). Let r ≥1 and β ≥r be integers, and R ≥2 a
rational number of at most β bits. There is a uniform circuit with parameters r, β and R
(Definition A.8), of size at most N(r, R) poly(β), with the following properties.
• Its input, of at most β bits, consists of the Gram matrix of an integral lattice J of
rank r and a full-rank set (χ_{i}) in J^{♯}with ∥χ_{i}∥^{2} ≤R.
• Every output is a sorted list of pairwise orthogonal nonzero unimodular summands of
J, each given by its HNF basis. With probability at least (3/4) the output is the list of all
indecomposable unimodular summands.

parent proof:

Proof. The circuit first executes Algorithm 4.10, where the circuit Prep of Corollary 4.6 is
that of Proposition 3.8 for ε = 1/(16N), with a bound poly(β) for the total bit length of
the input, R and ε in place of β. In the notation of Corollary 4.6 we have ε_{1} ≤1/(8N),
by Lemma 5.1(b), and Q = poly(β), as κ, d and log N are poly(β). By Theorem 4.11 the
output of Algorithm 4.10 generates H with probability at least 1 −(1/16) −(1/8) > (3/4). The circuit
then carries out Step 1 for each member x of this output, and after that Step 2.
Step 1: projections. Let X ∈n be a map whose matrix represents x. For all i and j the
number b(Xχ_{i}, χ_{j}) is an integer, as Xχ_{i} ∈J, and x determines it modulo 2^{κ−1}. Let n_{ij} be
the integer in (−2^{κ−2}, 2^{κ−2}] that is congruent to −b(Xχ_{i}, χ_{j}) modulo 2^{κ−1}, and p the linear
map with b(pχ_{i}, χ_{j}) = n_{ij} for all i and j. Test in exact arithmetic whether p ∈B(J), that
is, p^{2} = p = p^{†} and pJ^{♯}⊆J, and retain p if p ∈B(J). If x ∈H is the class of the matrix of
−p_{0} with p_{0} ∈B(J), then |b(p_{0}χ_{i}, χ_{j})| ≤∥χ_{i}∥∥χ_{j}∥≤R < 2^{κ−2}; so p = p_{0}.
Step 2: atoms. Let (q_{a}) be the family of projections that are retained. Begin with the empty
list; for each a in turn replace every entry p by those of pq_{a} and p −pq_{a} that are not zero,
and append q_{a}
∏
_{p}(1 −p), with the product over all entries, to the list if it is not zero. By
Proposition 2.3(c) and induction, the list consists of nonzero, pairwise orthogonal elements
of B(J), and the sums over its subfamilies are 0 and the elements that are obtained by
products and symmetric differences from the q_{a} already treated. The output is the sorted
list of the sublattices pJ^{♯}for the entries p of the final list, each given by its HNF basis. By
Proposition 2.3(d) they are pairwise orthogonal unimodular summands. If the output of
Algorithm 4.10 generates H, every element of B(J) is a symmetric difference of some of the
q_{a}, since products of the isometries correspond to symmetric differences; then the final list
consists of the atoms.
Step 3: uniformity. The parameters of Table 5.1 depend on r and R only; G and (χ_{i}) are
read from the input register. The numbers of executions, samples and list entries are fixed,
as lists are padded with entries 0, which are not counted as members of the output.

reference dependencies: 2.3, 2.5, 3.8, 4.6, 4.11, 5.1

reference contract: Theorem 5.2 (Unimodular summands). Let r ≥1 and β ≥r be integers, and R ≥2 a
rational number of at most β bits. There is a uniform circuit with parameters r, β and R
(Definition A.8), of size at most N(r, R) poly(β), with the following properties.
• Its input, of at most β bits, consists of the Gram matrix of an integral lattice J of
rank r and a full-rank set (χ_{i}) in J^{♯}with ∥χ_{i}∥^{2} ≤R.
• Every output is a sorted list of pairwise orthogonal nonzero unimodular summands of
J, each given by its HNF basis. With probability at least (3/4) the output is the list of all
indecomposable unimodular summands.

### 6.3

Two valid answers differ by a lattice vector of norm less than 1, hence are equal by integrality. Put q = ⌈48m^(3/2)⌉. Nearest-plane rounding [Bab86] in the basis (χᵢ/q) gives t′ with ∥t−t′∥ ≤ 12m√m/(2q) ≤ 1/8, since each orthogonal rounding error is at most half the corresponding Gram–Schmidt length. In particular qt′ ∈ Λ♯.

Take Λ′ to be the kernel on Λ of b(t′,·) modulo ℤ. Its quotient is a cyclic subgroup of (1/q)ℤ/ℤ. Compute a basis of Λ′ and representatives vⱼ by Smith form applied to the single congruence q b(t′,·) = 0 modulo q. For each representative put x = t′ + vⱼ, so x ∈ Λ′♯. Set θ to the unique element of [1/2,3/2) congruent to −b(x,x) modulo ℤ. Adjoin e₀ orthogonal to its rational span with squared norm θ, and form J = Λ′ ⊕ ℤ(x+e₀). The new Gram entries are integers by the choices of x and θ.

For 5.2 use the full-rank set consisting of d₀ = e₀/θ and dᵢ = χᵢ + (round(b(χᵢ,x))−b(χᵢ,x))d₀. Their pairings with x+e₀ are integers and their pairings with Λ′ are unchanged from 0 and χᵢ. Independence follows by projection onto Λ′ and the nonzero e₀ coordinate of d₀. Their squared norms are at most 2 for d₀ and 144m²+1/2 for the others, by orthogonality.

For each J run 5.2 independently ⌈log₂(1/ε)/2⌉ times with R=145m². For every rank-one result inspect both signs of its generator and keep those with e₀ coordinate 1. Subtract e₀ and add t−t′ to obtain candidates in t+Λ. Return the first of norm strictly less than 1/2, or ‘none’. If z is a valid answer, take the coset with z⁺ = z+t′−t ∈ x+Λ′. Then b(z⁺,z⁺) ≡ b(x,x) modulo ℤ, and ∥z⁺∥ < 5/8 implies 1−b(z⁺,z⁺) ∈ (39/64,1]. This is θ, so z⁺+e₀ is a unit vector. By 2.3(d) its rank-one summand is found on each successful run of 5.2 for that coset, with failure across all runs at most (1/4)^⌈log₂(1/ε)/2⌉ ≤ ε.

All rounding, congruence, Gram and output computations have polynomial bit cost by Convention A.9. In particular the coset representatives may be taken as the first at most q multiples of a lift of the Smith generator. Pad to q coset slots and use a common polynomial bound in β on transformed input lengths, so circuit parameters require only m, β and ε. The fixed number of calls is polynomial in β, and A.9 implements the arithmetic with polynomial overhead, giving the stated uniform size.

parent dependencies: 6.1, 2.3, 5.2

parent contract: Proposition 6.3 (Decoder). Let β ≥m ≥1 be integers, and 0 < ε ≤(1/2) a rational number
of at most β bits. There is a uniform circuit with parameters m, β and ε (Definition A.8)
and the following properties. Its input, of at most β bits, consists of the Gram matrix of an
integral form b on a lattice Λ of rank m, a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m,
and a target t ∈Λ_{Q}.
(a) Its size is at most N(m + 1, 145m^{2}) poly(β).
(b) Every output is an element z ∈t + Λ with ∥z∥< (1/2), or ‘none’. There is at most one
such z; if there is one, it is returned with probability at least 1 −ε.

parent proof:

Proof. Two such elements differ by a vector of Λ of norm less than 1, and the only such
vector is 0, as b is integral. We may assume that the coordinates of t lie in [0, 1).
Step 1: the lattices. Let q = ⌈48 m^{3/2}⌉, and let ˜χ_{i} be the Gram–Schmidt vectors of (χ_{i}).
• Let t^{′} be the point of ^{1}
q
⊕
_{i} Zχ_{i} with t −t^{′} = ^{1}
q
∑
_{i} a_{i} ˜χ_{i} and a_{i} ∈(−(1/2), (1/2)], which is
computed by the nearest plane algorithm [Bab86]. Then ∥t^{′}−t∥≤√m·12 m/(2q) ≤(1/8).
• Let Λ^{′} = {y ∈Λ : b(y, t^{′}) ∈Z}. As qt^{′} ∈Λ^{♯}, the map y ↦b(y, t^{′}) induces an
embedding of Λ/Λ^{′} into ^{1}
_{q}Z/Z; let v ∈Λ represent a generator of the cyclic group
Λ/Λ^{′}.
• For 0 ≤j < q let x_{j} = t^{′} −jv, and ϑ_{j} ∈[ (1/2), (3/2)) the number with b(x_{j}, x_{j}) + ϑ_{j} ∈Z.
• Let J_{j}, χ_{0} and χ^{′}
_{i} be the lattice and the vectors of Lemma 6.1 for Λ^{′} and (χ_{i}), with
x_{j} and ϑ_{j} in place of x_{0} and ϑ; the vectors χ_{0} and χ^{′}
_{i} depend on j.
For y ∈Λ^{′} the numbers b(y, t^{′}) and b(y, v) are integers; so x_{j} ∈Λ^{′♯}. Moreover Λ^{♯}⊆Λ^{′♯},
as Λ^{′} ⊆Λ. Hence Lemma 6.1 applies, and χ_{0}, χ^{′}
_{1}, . . . , χ^{′}
_{m} form a full-rank set in J^{♯}
_{j} whose
members have squared norm at most 144 m^{2} + (1/2) ≤145 m^{2}. We have t^{′} + Λ = ∪
_{j<q}(x_{j} + Λ^{′}).
These objects can be computed in polynomial time; hence there is an integer β^{′} ≥m + 1
with β^{′} = poly(β) that bounds their total bit length, for all t and j, and the bit length of
145 m^{2}.
Step 2: the circuit. For every j < q the circuit executes, ⌈(1/2) log(1/ε)⌉times, the circuit of
Theorem 5.2 for J_{j}, r = m + 1, β^{′} and R = 145 m^{2}. For every summand of rank one that
is returned and has a generator x + e_{0} with x ∈x_{j} + Λ^{′}, it computes z = x + t −t^{′}. The
output is the first of these z with ∥z∥< (1/2), or ‘none’ if there is no such z. The parameters
of the circuits depend on m, β and ε only; the circuits depend on the target and on the J_{j}
only through their inputs.
Step 3: correctness. Every z that is computed lies in x_{j} + Λ^{′} + t −t^{′} ⊆t + Λ. Conversely
let z ∈t + Λ with ∥z∥< (1/2). Then z^{+} = z + t^{′} −t lies in t^{′} + Λ, hence in x_{j} + Λ^{′} for
some j < q, and ∥z^{+}∥< (5/8); so 1 ≥1 −b(z^{+}, z^{+}) > (39/64). The number b(z^{+}, z^{+}) −b(x_{j}, x_{j})
is an integer, as z^{+} −x_{j} ∈Λ^{′} and x_{j} ∈Λ^{′♯}.
Hence 1 −b(z^{+}, z^{+}) differs from ϑ_{j} by
an integer; as both lie in [ (1/2), (3/2)), they are equal, and z^{+} + e_{0} is a vector of norm one in
x_{j} + e_{0} + Λ^{′} ⊆J_{j}, by Lemma 6.1(b). It generates an indecomposable unimodular summand
of J_{j} (Proposition 2.3(d)); by Theorem 5.2, the probability that none of the executions for
this j returns this summand is at most ((1/4))
1
^{2} ^{log(1/ε)} = ε.

reference dependencies: 6.1, 2.3, 5.2

reference contract: Proposition 6.3 (Decoder). Let β ≥m ≥1 be integers, and 0 < ε ≤(1/2) a rational number
of at most β bits. There is a uniform circuit with parameters m, β and ε (Definition A.8)
and the following properties. Its input, of at most β bits, consists of the Gram matrix of an
integral form b on a lattice Λ of rank m, a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m,
and a target t ∈Λ_{Q}.
(a) Its size is at most N(m + 1, 145m^{2}) poly(β).
(b) Every output is an element z ∈t + Λ with ∥z∥< (1/2), or ‘none’. There is at most one
such z; if there is one, it is returned with probability at least 1 −ε.

### 7.3

Use S=s²⟨·,·⟩ and center c/s² for Construction B.1. The S-dual consists of y/s² for y∈Λ*, with the same pairings against each eᵢ. The squared S-distance to c/s² is s⁻²⟨y−c,y−c⟩, so the width-one ideal state in this encoding is the required state.

On an input coset of Λ in L=(1/M)Λ from B.1, take its fractional-coordinate representative and use circuit 6.3 with error δ=ε²/16 and the supplied short advice. Its output is in L or is ‘none’. By 6.3, for each z in L of b-norm strictly less than 1/2 the probability of returning z on its coset is at least 1−δ. A.5 with base b, λ₀=1, form S and x=2 ln(8/ε) applies by (7.1), since S⁻¹b=s⁻²A. Thus the bad-input mass under the S-width-1/2 Gaussian on L is at most e^(−x), and the unnormalized width-one S-mass of Λ∖{0} is at most 2e^(−x).

Consequently δ_C≤δ+e^(−x), δ_Λ≤2e^(−x) in B.2. They satisfy its separate bounds, and 2δ_C+3δ_Λ≤ε²/4, giving error at most ε for the state and measurement. B.1 uses the decoder with deferred measurements and its inverse, so no unitary oracle for exact decoding is assumed. Its additional arithmetic, register widths and log M are polynomial in β because the transformed Gram matrix, center pairings and δ have polynomial bit length. Use NOT gates to write the fixed input and undo them afterward. B.1 and decoder uniformity preserve the N(m+1,145m²) poly(β) execution and construction bounds.

parent dependencies: 6.3, 7.1, 7.2, foundations

parent contract: Proposition 7.3 (Gaussian sampling given short dual vectors). Let the following be given,
of at most β bits in total: the Gram matrices of b and ⟨·, ·⟩on (e_{i}); a full-rank set in Λ^{♯}
of norm at most 12 m with respect to b; the numbers ⟨c, e_{i}⟩for a point c ∈Λ_{Q}; the square
s^{2} ∈Q of a number s > 0; and 0 < ε ≤(1/2). Suppose that
(Tr A)^{1/2} +
(4 ln(8/ε) ∥A∥
)^{1/2} ≤(2π)^{1/2}s.
(7.1)
Then there is a unitary circuit of size at most N(m+1, 145m^{2}) poly(β) that can be constructed
in at most N(m + 1, 145m^{2}) poly(β) steps and maps |0⟩to within ε of
∑
_{y∈Λ∗}D_{Λ^*,s,c}(y)^{1/2}|y⟩⊗|0⟩.
A measurement of the first register yields an element of Λ^{∗}, represented by integers of
poly(β) bits, whose distribution is within statistical distance ε of D_{Λ^*,s,c}.

parent proof:

Proof. By Lemma 7.1(b) we may assume that s = 1. Let δ = ε^{2}/2^{4} and L =
1
_{M} Λ, with the
number M of Construction B.1. Let C be the following circuit: for a coset of Λ in L with
representative t whose coordinates lie in [0, 1), it applies the decoder of Proposition 6.3, with
δ in place of ε, to the target t, and returns the output of the decoder, which is an element
of t + Λ ⊆L or ‘none’. We apply Construction B.1 to ⟨·, ·⟩, c, ε and C. The Gram matrix,
the numbers ⟨c, e_{i}⟩and ε in Construction B.1 have poly(β) bits, so that log M ≤poly(β),
and the number δ, the inputs of the decoder and the integers ⟨y, e_{i}⟩have poly(β) bits.
Let x = 2 ln(8/ε); by (7.1), Lemma 7.2 applies. In the notation of Proposition B.2,
P(z) ≥1 −δ for the z ∈L with b(z, z) < (1/4). Therefore δ_{C} ≤δ + e^{−x} by Lemma 7.2(a),
δ_{Λ} ≤2 e^{−x} by Lemma 7.2(b), and 2δ_{C} + 3δ_{Λ} ≤2δ + 8 e^{−x} = (1/4)ε^{2} ≤(1/16). The assertion follows
from Proposition B.2, for the circuit of Construction B.1 preceded by NOT gates that write
its input into fresh qubits and followed by the same gates.

reference dependencies: 6.3, 7.1, 7.2, foundations

reference contract: Proposition 7.3 (Gaussian sampling given short dual vectors). Let the following be given,
of at most β bits in total: the Gram matrices of b and ⟨·, ·⟩on (e_{i}); a full-rank set in Λ^{♯}
of norm at most 12 m with respect to b; the numbers ⟨c, e_{i}⟩for a point c ∈Λ_{Q}; the square
s^{2} ∈Q of a number s > 0; and 0 < ε ≤(1/2). Suppose that
(Tr A)^{1/2} +
(4 ln(8/ε) ∥A∥
)^{1/2} ≤(2π)^{1/2}s.
(7.1)
Then there is a unitary circuit of size at most N(m+1, 145m^{2}) poly(β) that can be constructed
in at most N(m + 1, 145m^{2}) poly(β) steps and maps |0⟩to within ε of
∑
_{y∈Λ∗}D_{Λ^*,s,c}(y)^{1/2}|y⟩⊗|0⟩.
A measurement of the first register yields an element of Λ^{∗}, represented by integers of
poly(β) bits, whose distribution is within statistical distance ε of D_{Λ^*,s,c}.

### 7.5

Initialize X to the dual of the input basis. Write ℓ for the maximum b-norm in X and ℓ₀ for its initial value. Return X when ℓ ≤ 12m. Otherwise let a = ⌈ℓ²/(144m²)⌉ and use the integral form b′ = ab. Its dual is Λ♯/a, and X/a has b′-norm at most 12m. We build independent vectors of b′-norm at most 6m in this dual as follows.

Let s² = ⌈(100/157)(√m+√17)²⌉, computable by exact algebraic comparison. Then √m+√17 ≤ √(2π)s/2, and 2ms² ≤ 36m², the latter by dividing by m² and bounding 1/√m by 1. Use 7.3 with both forms b′, center 0 and error 1/8; its width hypothesis follows from 4 ln 64 < 17 and the bound on s. Under the ideal distribution, A.2(b) with x=3 gives probability at most e^(−3) of exceeding s√(2m), since (√m+√6)² ≤ 4πm. For the nonzero primal mass apply A.5 with base b′, S=(s²/4)b′, λ₀=1 by integrality, and x=17/2. Its trace and norm condition is √m+√17 ≤ √(2π)s/2, so ρ_{2/s} ≤ 2e^(−17/2) on the nonzero primal vectors in total. Hence A.6(b) bounds the ideal probability of lying in any proper span by ½+e^(−17/2).

Select draws of norm at most s√(2m) that increase the current span, by exact arithmetic. Each fresh draw when the span is proper succeeds with conditional probability at least 1−(½+e^(−17/2))−e^(−3)−1/8 ≥ 3/10. For stage error η, use m blocks of 3⌈log₂(m/η)⌉ draws. If rank m is not reached, some block started with deficient rank and made no progress. The union bound is m(7/10)^(3⌈log₂(m/η)⌉) ≤ η, since 3 ln(10/7)>1. Return ‘failure’ on rank deficiency.

Multiply the selected vectors by a to form the next X. Its maximum b-norm is at most 6m√a ≤ ℓ/√2, using a ≤ 2ℓ²/(144m²) when ℓ>12m. Pick an integer L≥1 with ℓ₀² ≤ 2^L from the bit lengths of the squared norms in the initial basis. Then at most L stages suffice, so take η=ε/L, and sum the conditional stage failure probabilities.

Exact inversion of the Gram matrix gives initial vectors and L of polynomial bit length, with L itself polynomial in β. At later stages ℓ≤ℓ₀, so the integer dual coordinates b(y,eᵢ) of each retained y are at most ℓ₀∥eᵢ∥ in absolute value, and a, b′, X/a and the sampling data all have polynomial bit length. Here b′(y/a,eᵢ)=b(y,eᵢ), allowing exact rescaling in dual coordinates. Under 7.3 the registers likewise have polynomial bit length for every outcome. The number of stages and fresh samples is polynomial in β; 7.3 bounds the compilation and execution costs, and the number of used qubits is bounded by the circuit size plus polynomial-sized input registers. This gives N(m+1,145m²) poly(β) steps and qubits.

parent dependencies: 7.4

parent contract: Proposition 7.5 (Short dual vectors). There is a quantum algorithm that, given the Gram
matrix of an integral form b on Λ and 0 < ε ≤(1/2), of at most β bits in total, returns, in at
most N(m + 1, 145m^{2}) poly(β) steps and with at most N(m + 1, 145m^{2}) poly(β) qubits, a
full-rank set in Λ^{♯}of norm at most 12 m, of poly(β) bits, or, with probability at most ε,
‘failure’.

parent proof:

Proof. The algorithm computes full-rank sets X_{0}, X_{1}, . . . in Λ^{♯}, of norms ℓ_{0}, ℓ_{1}, . . . , until
ℓ_{i} ≤12 m; here X_{0} is the basis of Λ^{♯}dual to the given basis (e_{i}), with log ℓ_{0} ≤poly(β).
One iteration computes X_{i+1} from X_{i}.
Step 1: one iteration. Let ℓ= ℓ_{i} > 12 m, and let a be the least integer with a ≥ℓ^{2}/(12m)^{2}.
The form ab is integral on Λ. The dual of Λ with respect to ab is ^{1}
_{a}Λ^{♯}, and the norm of ^{1}
_{a}y
with respect to ab is ∥y∥/√a; so ^{1}
_{a}X_{i} is a full-rank set in this dual lattice, of norm at most
12 m with respect to ab. Apply the algorithm of Proposition 7.4 to ab and this set. If the
output is ‘failure’, the algorithm returns ‘failure’. Otherwise the output is a full-rank set in
1
_{a}Λ^{♯}of norm at most 6 m with respect to ab; its multiple by a is X_{i+1}, and ℓ_{i+1} ≤6 m√a.
As ℓ^{2}/(12m)^{2} > 1, we have a ≤2 ℓ^{2}/(12m)^{2}, and ℓ_{i+1} ≤ℓ_{i}/
√
2.
Step 2: the number of iterations. If ℓ_{0} ≤12 m, the algorithm returns X_{0}; otherwise there are
at most k = ⌈2 log ℓ_{0}⌉= poly(β) iterations, and the algorithm of Proposition 7.4 is applied
with ε/k in place of ε, so that the probability of ‘failure’ is at most ε. A vector y ∈Λ^{♯}of
norm at most ℓ_{0} is given by the integers b(y, e_{i}), of absolute value at most ℓ_{0}∥e_{i}∥; so all
inputs and outputs have poly(β) bits.

reference dependencies: 7.4

reference contract: Proposition 7.5 (Short dual vectors). There is a quantum algorithm that, given the Gram
matrix of an integral form b on Λ and 0 < ε ≤(1/2), of at most β bits in total, returns, in at
most N(m + 1, 145m^{2}) poly(β) steps and with at most N(m + 1, 145m^{2}) poly(β) qubits, a
full-rank set in Λ^{♯}of norm at most 12 m, of poly(β) bits, or, with probability at most ε,
‘failure’.

### runtime

The numbers of steps and the numbers of qubits of the algorithms in the following proofs
are at most
(N(m + 1, 145m^{2}) + N(m, 144m^{2})
) poly(β), where β ≥2 is an upper bound for
the bit length of the respective input; in Theorem 1.1, Theorem 1.4(a) and Corollary 1.5(a)
the expected number of steps is bounded in this way. Here we use that the full-rank set
returned by the algorithm of Proposition 7.5 has poly(β) bits. As m ≤β, Lemma 5.1(c)
shows that the product of this bound and the numbers of repetitions below is at most
T (m, β) if C_{T} is large enough.

### 1.1

The grid promise gives m mutually orthogonal unit axes whose projections sum to 1; by 2.3 these are all the atoms. Repeat 7.5 on the Gram matrix with ε=1/2 until success, obtaining polynomial-size short advice. Use 5.2 with R=144m² and an input bit bound enlarged to include the advice and R. Repeat until a list of m summands is returned. By 2.3 any such list occupies all m atoms individually, so generators from its HNF bases give orthonormal columns of an integral basis U. The calls are fresh by A.9; the two loops have success probabilities at least 1/2 and 3/4 per call, hence terminate almost surely with bounded expected repetitions. The resource bound follows from the common estimate (runtime), with qubits reused between calls.

parent dependencies: 1.4, 2.3, runtime, notation

parent contract: Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

parent proof:

Proof of Theorem 1.1. Let Λ be the given lattice. It is unimodular, and its indecomposable
summands are the m lattices Zu, where u runs through an orthonormal basis of Λ, by
Proposition 2.3(c) and (d). Apply the algorithm of Theorem 1.4(a), and repeat that of
Theorem 1.4(d) with ε = (1/2) until m summands of rank one are returned; the columns of U
are the coordinates of generators of these summands.

reference dependencies: 1.4, 2.3, runtime, notation

reference contract: Theorem 1.1 (Rotations of Z^{m}). There is a Las Vegas quantum algorithm that, given the
Gram matrix G ∈Z^{m×m}, of at most β bits, of a basis of a lattice isometric to Z^{m}, computes
a matrix U ∈GL_{m}(Z) such that U^{T}GU is the identity matrix. Its expected number of steps
and its number of qubits are at most T (m, β).

### 1.4

Use 7.3 with the rational form S(u,v)=b(u,Σv), center Σ⁻¹c and s=1. The operator A in the metric convention is Σ⁻¹, so Width gives its hypothesis. Under y ↦ Σ⁻¹y the b-dual maps bijectively to the S-dual and the pairings against every eᵢ agree. The S-squared distance from Σ⁻¹c is b(y−c,Σ⁻¹(y−c)), so the Gaussian weights agree. Return the sampler's pairings as the original dual coordinates. Exact rational arithmetic has polynomial bit cost, absorbed by the common resource bound.

parent dependencies: runtime, 7.5, 6.3, 7.3, 7.1, 5.2, 5.3, width

parent contract: Theorem 1.4 (Integral lattices). Let b be a positive definite integral form on a lattice Λ of
rank m ≥1, given by its Gram matrix on a basis, and let 0 < ε ≤(1/2) be a rational number.
In each part let β ≥2 bound the bit length of the input, and put T = T (m, β). In parts (b),
(c) and (d) the input contains a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m.
(a) (Short dual vectors) There is a Las Vegas quantum algorithm that computes a full-rank
set in Λ^{♯}of norm at most 12 m. Its expected number of steps and its number of qubits
are at most T .
(b) (Decoding up to distance (1/2)) There is a quantum algorithm that, given t ∈Λ_{Q} and ε,
returns, in at most T steps, a point v ∈Λ with ∥v −t∥< (1/2) or ‘none’. If such a point
exists, it is unique, and it is returned with probability at least 1 −ε.
(c) (Gaussian sampling) Let Σ be a positive definite operator on Λ_{R} that is symmetric
with respect to b and has a rational matrix, let c ∈Λ_{Q}, and suppose that
(Tr Σ^{−1})^{1/2} + (4 ln(8/ε) ∥Σ^{−1}∥)^{1/2} ≤(2π)^{1/2}.
(Width)
There is a quantum algorithm that, given Σ, c and ε, returns, in at most T steps
and with at most T qubits, an element of Λ^{♯}whose distribution is within statistical
distance ε of D_{Λ^♯,√Σ,c}.
(d) (Unimodular summands) There is a quantum algorithm that, given ε, returns, in at
most T steps and with at most T qubits, a list of pairwise orthogonal unimodular
summands of Λ. With probability at least 1 −ε the list consists of all indecomposable
unimodular summands of Λ.

parent proof:

Proof of Theorem 1.4. (a) Execute the algorithm of Proposition 7.5 with ε = (1/2) until its
output is not ‘failure’; the expected number of executions is at most two.
(b) Apply the decoder of Proposition 6.3; if it returns z, return t −z, and otherwise
‘none’.
(c) Apply Proposition 7.3 to the inner product ⟨y, y^{′}⟩= b(y, Σy^{′}), for which A = Σ^{−1},
to s = 1 and to the center Σ^{−1}c, with ⟨Σ^{−1}c, e_{i}⟩= b(c, e_{i}). A measurement yields integers
⟨y, e_{i}⟩; return the y^{′} ∈Λ^{♯}with b(y^{′}, e_{i}) = ⟨y, e_{i}⟩for all i. By Lemma 7.1(a) this vector
exists, and its distribution is within ε of D_{Λ^♯,√Σ,c}.
(d) Use Theorem 5.2 for J = Λ and R = 144 m^{2}, with the larger of β and the bit length
of R in place of β, and Corollary 5.3.

reference dependencies: runtime, 7.5, 6.3, 7.3, 7.1, 5.2, 5.3, width

reference contract: Theorem 1.4 (Integral lattices). Let b be a positive definite integral form on a lattice Λ of
rank m ≥1, given by its Gram matrix on a basis, and let 0 < ε ≤(1/2) be a rational number.
In each part let β ≥2 bound the bit length of the input, and put T = T (m, β). In parts (b),
(c) and (d) the input contains a full-rank set (χ_{i}) in Λ^{♯}of norm at most 12 m.
(a) (Short dual vectors) There is a Las Vegas quantum algorithm that computes a full-rank
set in Λ^{♯}of norm at most 12 m. Its expected number of steps and its number of qubits
are at most T .
(b) (Decoding up to distance (1/2)) There is a quantum algorithm that, given t ∈Λ_{Q} and ε,
returns, in at most T steps, a point v ∈Λ with ∥v −t∥< (1/2) or ‘none’. If such a point
exists, it is unique, and it is returned with probability at least 1 −ε.
(c) (Gaussian sampling) Let Σ be a positive definite operator on Λ_{R} that is symmetric
with respect to b and has a rational matrix, let c ∈Λ_{Q}, and suppose that
(Tr Σ^{−1})^{1/2} + (4 ln(8/ε) ∥Σ^{−1}∥)^{1/2} ≤(2π)^{1/2}.
(Width)
There is a quantum algorithm that, given Σ, c and ε, returns, in at most T steps
and with at most T qubits, an element of Λ^{♯}whose distribution is within statistical
distance ε of D_{Λ^♯,√Σ,c}.
(d) (Unimodular summands) There is a quantum algorithm that, given ε, returns, in at
most T steps and with at most T qubits, a list of pairwise orthogonal unimodular
summands of Λ. With probability at least 1 −ε the list consists of all indecomposable
unimodular summands of Λ.

### 1.5

On the Gram matrix alone run 7.5 with ε=1/2 until success and record its full-rank short set as χ. Its expected trial count is at most two and the advice has poly(β) bits. Given an admissible sampling input, use 1.4(c) with this set and return its dual integer coordinates, of polynomial bit length by 7.3. The bound there holds for each valid set, and fresh randomness and qubits by A.9 give the same bound conditioned on χ and all earlier executions. Polynomial inflation of the input bound and the expected trials for advice are covered by the common resource estimate.

parent dependencies: 1.4, runtime, width

parent contract: Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
following properties. Let b be a positive definite integral form on a lattice Λ of rank m ≥1
with basis (e_{i}), and let Σ, c and ε be as in Theorem 1.4(c); suppose that (Width) holds.
(a) Given the Gram matrix of b, of at most β bits, A_{0} computes an advice string χ of
poly(β) bits. The expected number of steps and the number of qubits are at most
T (m, β).
(b) Given the Gram matrix, Σ, c and ε, of at most β bits in total, and the output χ of
A_{0}, the algorithm A_{1} returns, in at most T (m, β) steps and with at most T (m, β)
qubits, an element y of Λ^{♯}, represented by the integers b(y, e_{i}), which have poly(β)
bits. Conditionally on χ and on all previous executions of A_{1}, the distribution of y is
within statistical distance ε of D_{Λ^♯,√Σ,c}.

parent proof:

Proof of Corollary 1.5. Let A_{0} be the algorithm of Theorem 1.4(a); the advice string is the
full-rank set that it returns. Let A_{1} be the algorithm of Theorem 1.4(c). The bound for
the distribution holds for every full-rank set of norm at most 12 m, and every execution
uses fresh random bits and qubits; hence it holds conditionally on χ and on all previous
executions.

reference dependencies: 1.4, runtime, width

reference contract: Corollary 1.5 (Gaussian sampler). There are quantum algorithms A_{0} and A_{1} with the
following properties. Let b be a positive definite integral form on a lattice Λ of rank m ≥1
with basis (e_{i}), and let Σ, c and ε be as in Theorem 1.4(c); suppose that (Width) holds.
(a) Given the Gram matrix of b, of at most β bits, A_{0} computes an advice string χ of
poly(β) bits. The expected number of steps and the number of qubits are at most
T (m, β).
(b) Given the Gram matrix, Σ, c and ε, of at most β bits in total, and the output χ of
A_{0}, the algorithm A_{1} returns, in at most T (m, β) steps and with at most T (m, β)
qubits, an element y of Λ^{♯}, represented by the integers b(y, e_{i}), which have poly(β)
bits. Conditionally on χ and on all previous executions of A_{1}, the distribution of y is
within statistical distance ε of D_{Λ^♯,√Σ,c}.

### Retired 2.1

parent statement: Proposition 2.1 (Minkowski’s lemma). Let L be a lattice, and h ∈O(L) with (h−1)L ⊆4L.
Then h = 1.

Proof. Suppose that h ≠ 1; let y ∈L be a vector of least norm with hy ≠ y, and write
(h −1) y = 4v with 0 ≠ v ∈L. As 4∥v∥≤∥hy∥+ ∥y∥= 2∥y∥, we have ∥v∥< ∥y∥, so
that hv = v. Hence b(y, v) = b(hy, hv) = b(y + 4v, v) = b(y, v) + 4 b(v, v) ≠ b(y, v), a
contradiction.

### Retired 3.5

parent statement: Theorem 3.5 (Stabilizer of the class state in Γ). The basis states |B mod 2^{κ}J, Gram(B), T⟩
for distinct pairs (B, T) are distinct, and Θ is a unit vector. The state Θ hides the subgroup
H of Γ (Definition 2.4) with respect to the representation ∆of Definition 3.4.

Proof. Let B and B^{′} be bases of J^{♯}with Gram(B) = Gram(B^{′}), and let x ∈Γ be such that
B^{′} ≡(1+2X)B modulo 2^{κ}J. The linear map h with hB = B^{′} is an isometry of J^{♯}, hence of
J, and it induces on J^{♯}/2^{κ}J the action of x; so x ∈H. If x = 0, then (h−1)J^{♯}⊆2^{κ}J ⊆4J^{♯},
and h = 1 by Proposition 2.1, so that B^{′} = B. This proves the first assertion; by the choice
of Z it follows that ∥Θ∥= 1.
If a basis state has a nonzero coefficient both in ∆(x)Θ and in Θ, then there are B and
B^{′} as above, and x ∈H; hence ⟨Θ, ∆(x)Θ⟩= 0 for x ∉H. If x ∈H, its action on J^{♯}/2^{κ}J
is induced by an isometry h of J. Then B ↦hB is a bijection of the set of bases of J^{♯}
that preserves Gram(B) and f(B, T), and ∆(x) maps the basis state of (B, T) to that of
(hB, T); so ∆(x)Θ = Θ.

### Retired 4.2

parent statement: Lemma 4.2 (Isotypic components). Let 0 ≤i < k, and let Φ be a state that hides
K = HΓ_{i+1} with respect to a unitary representation ∆of Γ. For η ∈F^{r×r}
2
let P_{η} =
2^{−r2} ∑
_{z}(−1)^{η·z}∆(2^{i}z).
(a) The P_{η}Φ are pairwise orthogonal, and their sum is Φ.
(b) For g ∈Γ the number ⟨P_{η}Φ, ∆(g)P_{η}Φ⟩is (−1)^{η·v}∥P_{η}Φ∥^{2} if g ∈K ∗2^{i}v with v ∈F^{r×r}
2
,
and 0 if g ∉HΓ_{i}.

Proof. Let H^{′} be the space of vectors that ∆(Γ_{i+1}) fixes; it contains Φ, as Γ_{i+1} ⊆K, and
as Γ_{i+1} is normal, ∆(Γ) maps H^{′} to itself and acts on it through Γ/Γ_{i+1}. By Lemma 2.5(c),
on H^{′} the operators ∆(2^{i}z) form a representation of F^{r×r}
2
, and all ∆(g) commute with them.
Therefore on H^{′} the P_{η} are pairwise orthogonal projections with sum 1, which commute
with ∆(Γ). Hence the number in (b) is
⟨Φ, ∆(g)P_{η}Φ⟩= 2^{−r2} ∑
_{z}(−1)^{η·z}⟨Φ, ∆(g ∗2^{i}z)Φ⟩.
A term vanishes unless g ∗2^{i}z ∈K, and this is possible only if g ∈KΓ_{i} = HΓ_{i}. Let
S = {z : 2^{i}z ∈K}, a subspace of F^{r×r}
2
. For g ∈K ∗2^{i}v we have g ∗2^{i}z ∈K if and only
if z ∈v + S; so the right-hand side is (−1)^{η·v}2^{−r2} ∑
_{z∈S}(−1)^{η·z}, and for g = 0, v = 0 it is
∥P_{η}Φ∥^{2}.

### Retired 4.6

parent statement: Corollary 4.6 (States that hide HΓ_{i}). Let Prep be a unitary circuit of size at most Q that
maps |0⟩to within ε_{1} of Θ ⊗|0⟩, and let Q also bound the sizes of circuits for the controlled
action of the register of Θ, for products in Γ, and for echelon forms of matrices over F_{2}
with at most µ rows and w columns. For 1 ≤i ≤k there is a unitary circuit U_{i} of size
at most (k −i + 1)^{2}w^{k−i} poly(Q), which contains w^{k−i} applications of Prep and maps |0⟩
to within w^{k−i}ε_{1} of a state that hides HΓ_{i} in a Γ-register. The controlled action of this
register can be carried out by a circuit of size at most (k −i + 1) w^{k−i} poly(Q).

Proof. The circuit U_{k} is Prep, with the controlled action of the register of Θ (Theorem 3.5).
For i < k, U_{i} applies U_{i+1} to w sets of fresh qubits, and then Construction 4.3, which maps
states that hide HΓ_{i+1} to a state that hides HΓ_{i} (Proposition 4.4). These operations are
unitary; so, if U_{i+1} maps |0⟩to within δ of a state that hides HΓ_{i+1}, then U_{i} maps |0⟩
to within wδ of a state that hides HΓ_{i}. Let p_{i} and a_{i} be bounds for the sizes of U_{i} and
of a circuit for the controlled action. In the controlled action for the representation ∆of
Construction 4.3, the element that acts on a register is computed into ancilla qubits, replaced
by the neutral element where y_{j} = 0, and uncomputed afterward; so a_{i} ≤w (a_{i+1} +poly(Q)),
and p_{i} ≤w (p_{i+1} + a_{i+1} + poly(Q)), and the assertions follow by induction.

### Retired 4.8

parent statement: Lemma 4.8 (Simon’s algorithm for arbitrary subspaces; following [Sim97, proof of Theo-
rem 3.2]). Let Φ be a state that hides a subgroup K of Γ with respect to the representation
∆on a Γ-register; let F : F^{n}
_{2} →Γ be a map and S a subspace of F^{n}
_{2}, of codimension at most
D, such that F(v)^{−1} ∗F(v^{′}) ∈K if and only if v +v^{′} ∈S. The outcome of Fourier sampling
with respect to F on a register in the state Φ is uniformly distributed on S^{⊥}. Let 0 < ε < 1;
for D + ⌈log(1/ε)⌉independent outcomes, the space of vectors that are orthogonal to all of
them is S with probability at least 1 −ε.

Proof. Before the measurement the state is ∑
_{o}|o⟩⊗2^{−n} ∑
_{v}(−1)^{o·v}∆(F(v))Φ.
Hence
the probability of the outcome o is 4^{−n} ∑
_{v,v}′(−1)^{o·(v+v′)}⟨Φ, ∆(F(v)^{−1} ∗F(v^{′}))Φ⟩=
2^{−n} ∑
_{z∈S}(−1)^{o·z}, which is 2^{−n}|S| for o ∈S^{⊥}, and 0 otherwise. The space S^{⊥}has fewer
than 2^{D} hyperplanes, and each of them contains all outcomes with probability at most
2^{−D−log(1/ε)}.

### Retired 4.9

parent statement: Lemma 4.9 (Lifting).
(a) Let S be the space of residues modulo 2 of elements of H, and F(z) = z for z ∈F^{r×r}
2
.
Then F(z)^{−1} ∗F(z^{′}) ∈HΓ_{1} if and only if z + z^{′} ∈S; the dimension of S is at most
r, and its codimension at most r^{2}.
(b) Let 2 ≤i ≤k and g ∈HΓ_{i−1}. There is exactly one z_{g} ∈F^{r×r}
2
with g ∗2^{i−1}z_{g} ∈HΓ_{i}.
Let F(a, z) = g^{a} ∗2^{i−1}z on F_{2} × F^{r×r}
2
, where g^{0} = 0 is the neutral element and
g^{1} = g; let K = HΓ_{i}, and let S = {0, (1, z_{g})}, a subspace of codimension r^{2}. Then
F(v)^{−1} ∗F(v^{′}) ∈K if and only if v + v^{′} ∈S.

Proof. (a) By Lemma 2.5(c), Γ/Γ_{1} ∼= F^{r×r}
2
by reduction modulo 2; and H is generated by
at most r elements of order at most two.
(b) Existence. Write g = h ∗γ with h ∈H and γ ∈Γ_{i−1}. Modulo Γ_{i}, γ is equal to 2^{i−1}z
for exactly one z, and 2^{i−1}z ∗2^{i−1}z ∈Γ_{i}. Hence g ∗2^{i−1}z ∈HΓ_{i}.
Uniqueness. We have HΓ_{i} ∩Γ_{i−1} = Γ_{i}: if h ∗γ ∈Γ_{i−1} with h ∈H and γ ∈Γ_{i}, then
h ∈H ∩Γ_{i−1} ⊆H ∩Γ_{1} = {0}. If g ∗2^{i−1}z and g ∗2^{i−1}z^{′} lie in HΓ_{i}, then
(2^{i−1}z)^{−1} ∗2^{i−1}z^{′} = (g ∗2^{i−1}z)^{−1} ∗(g ∗2^{i−1}z^{′}) ∈HΓ_{i} ∩Γ_{i−1} = Γ_{i},
so that z^{′} = z.
The map F. Elements of Γ_{i−1} commute with all elements of Γ modulo Γ_{i} ⊆K. Hence,
modulo Γ_{i},
F(a, z)^{−1} ∗F(a^{′}, z^{′}) =
{
2^{i−1}(z + z^{′})
if a = a^{′},
g^{±1} ∗2^{i−1}(z + z^{′})
if a ≠ a^{′}.
In the first case this element lies in K if and only if z = z^{′}; in the second case if and only if
z + z^{′} = z_{g}, as K is closed under inverses.

### Retired 5.3

parent statement: Corollary 5.3 (Reduction of the error probability). Let 0 < ε < 1. If the circuit of
Theorem 5.2 is executed ⌈(1/2) log(1/ε)⌉times independently, and a list with the largest number
of members is selected, then this list consists of all indecomposable unimodular summands
of J with probability at least 1 −ε.

Proof. By Proposition 2.3(d) the members of a list correspond to the sums over pairwise
disjoint nonempty sets of atoms; so a list has at most as many members as there are
atoms, and in case of equality its members correspond to the atoms. The probability
that no execution returns the list of all indecomposable unimodular summands is at most
((1/4))
1
^{2} ^{log(1/ε)} = ε.

### Retired 6.1

parent statement: Lemma 6.1 (Embedding; following [Kan87]). Let b be an integral form on a lattice Λ^{′} of
rank m, x_{0} ∈Λ^{′♯}, and ϑ > 0 a rational number with b(x_{0}, x_{0})+ϑ ∈Z. Extend b to Λ^{′}
_{Q} ⊕Qe_{0}
by b(e_{0}, Λ^{′}) = 0 and b(e_{0}, e_{0}) = ϑ, and put J = Λ^{′} ⊕Z(x_{0} + e_{0}).
(a) The form b is integral on J, a lattice of rank m + 1.
(b) The map x ↦x + e_{0} is a bijection of {x ∈x_{0} + Λ^{′} : b(x, x) = 1 −ϑ} onto the set of
vectors of norm one in the coset x_{0} + e_{0} + Λ^{′} of Λ^{′} in J.
(c) Let (χ_{i}) be a full-rank set in Λ^{′♯}, put χ_{0} = ϑ^{−1}e_{0}, and let n_{i} be an integer nearest to
b(χ_{i}, x_{0}). Then χ_{0} and the vectors χ^{′}
_{i} = χ_{i} + (n_{i} −b(χ_{i}, x_{0})) χ_{0} form a full-rank set in
J^{♯}; ∥χ_{0}∥^{2} = 1/ϑ, and ∥χ^{′}
_{i}∥^{2} ≤∥χ_{i}∥^{2} + 1/(4ϑ).

Proof. (a) The numbers b(y, x_{0} + e_{0}) = b(y, x_{0}), for y ∈Λ^{′}, and b(x_{0} + e_{0}, x_{0} + e_{0}) =
b(x_{0}, x_{0}) + ϑ are integers.
(b) The elements of x_{0} + e_{0} + Λ^{′} are the x + e_{0} with x ∈x_{0} + Λ^{′}, and b(x + e_{0}, x + e_{0}) =
b(x, x) + ϑ.
(c) For y ∈Λ^{′} and a ∈Z we have b(χ_{0}, y + a(x_{0} + e_{0})) = a, hence b(χ^{′}
_{i}, y + a(x_{0} + e_{0})) =
b(χ_{i}, y) + an_{i}, and both are integers. The component of χ^{′}
_{i} along e_{0} has norm at most
1
_{2}∥χ_{0}∥, and that in Λ^{′}
_{Q} is χ_{i}.

### Retired 7.1

parent statement: Lemma 7.1 (Change of the inner product).
(a) The map y^{′} ↦Ay^{′} is a bijection Λ^{♯}→Λ^{∗}with ⟨Ay^{′}, e_{i}⟩= b(y^{′}, e_{i}). For c^{′} ∈Λ_{R}, s > 0
and Σ = s^{2}A^{−1}, the image of the distribution D_{Λ^♯,√Σ,c′} under this map is the discrete
Gaussian D_{Λ^*,s,Ac′} of width s.
(b) If ⟨·, ·⟩is replaced by s^{2}⟨·, ·⟩, then A is replaced by s^{−2}A and Λ^{∗}by s^{−2}Λ^{∗}, and the
image of D_{Λ^*,s,c} under y ↦s^{−2}y is the discrete Gaussian of width 1 and center s^{−2}c
with respect to s^{2}⟨·, ·⟩. The integers that represent y with respect to ⟨·, ·⟩are those that
represent s^{−2}y with respect to s^{2}⟨·, ·⟩.

Proof. (a) As b(y^{′}, x) = ⟨Ay^{′}, x⟩for all x, we have Ay^{′} ∈Λ^{∗}if and only if y^{′} ∈Λ^{♯}. For
y = Ay^{′} and c = Ac^{′} we have ⟨y −c, y −c⟩= b
(y^{′} −c^{′}, A(y^{′} −c^{′})
), and Σ^{−1} = s^{−2}A.
(b) This is immediate.

### Retired 7.2

parent statement: Lemma 7.2 (Tail bound and Gaussian mass for an integral form). Let s > 0 and x ≥1
satisfy (Tr A)^{1/2} + (2x∥A∥)^{1/2} ≤(2π)^{1/2}s.
(a) If L is a Euclidean lattice (Appendix A.2) with L_{R} = Λ_{R} and z ∼D_{L,1/(2s)}, then
Pr[b(z, z) ≥(1/4)] ≤e^{−x}.
(b) ρ_{1/s}(Λ \ 0) ≤2 e^{−x}.

Proof. Let S = s^{2}⟨·, ·⟩. In the notation of Appendix A.2 we have Tr(S^{−1}b) = s^{−2} Tr A,
∥S^{−1}b∥= s^{−2}∥A∥, ρ_{S} = ρ_{1/s} and ρ_{4S} = ρ_{1/(2s)}. As b is integral, every y ∈Λ \ 0 satisfies
b(y, y) ≥1. Hence both assertions are those of Lemma A.5 for the Euclidean lattice (Λ, b),
the form S and λ_{0} = 1.

### Retired 7.4

parent statement: Proposition 7.4 (Dual vectors of norm at most 6 m). There is a quantum algorithm that,
given the Gram matrix of an integral form b on Λ, a full-rank set in Λ^{♯}of norm at most
12 m, and 0 < ε ≤(1/2), of at most β bits in total, returns a full-rank set in Λ^{♯}of norm at
most 6 m or, with probability at most ε, ‘failure’. Its number of steps and its number of
qubits are at most N(m + 1, 145m^{2}) poly(β).

Proof. Step 1: the algorithm. Let s > 0 be such that s^{2} is the least integer with s^{2} ≥
100
_{157}(√m +
√
17)^{2}; so s^{2} ≥^{2}
_{π}(√m +
√
17)^{2}. Apply Proposition 7.3 with ⟨·, ·⟩= b, so that
A = 1 and Λ^{∗}= Λ^{♯}, with this s, the center 0, and (1/8) in place of ε; condition (7.1) holds,
as 4 ln 64 ≤17.
Take m blocks of 3⌈log(m/ε)⌉≥3 ln(m/ε) samples.
A sample y is
selected if ∥y∥≤s
√
2m and y is linearly independent of the samples selected before; both
conditions are tested in exact arithmetic. If m samples are selected, they are returned;
otherwise the output is ‘failure’. The norm of the set that is returned is at most 6 m, as
2ms^{2} ≤^{200 m}
_{157} (√m +
√
17)^{2} + 2m ≤36 m^{2}.
Step 2: the probability. Let y ∼D_{Λ}♯_{,s}. By Lemma A.2(b) for A = 1 and x = 3, ∥y∥^{2} ≥
s^{2}(√m+
√
6)^{2}/(2π) with probability at most e^{−3}; and (√m+
√
6)^{2} ≤(1+
√
6)^{2}m ≤4πm. By
Lemma A.6(b), y lies in a given proper subspace with probability at most ^{1}
2
(1 + ρ_{2/s}(Λ \ 0)
);
and ρ_{2/s}(Λ \ 0) ≤2 e^{−17/2} < 0.001, by Lemma 7.2(b) with s/2 in place of s and x = (17/2) , as
√m +
√
17 ≤(2π)^{1/2}s/2. Hence, as long as fewer than m samples are selected, the next
sample is selected with probability at least 1 −(1/2) −0.001 −e^{−3} −(1/8) ≥(3/10), conditionally on
the preceding samples. If fewer than m samples are selected in total, there is a block that
begins with fewer than m selected samples and in which no sample is selected; the existence
of such a block has probability at most m ( (7/10))^{3 ln(m/ε)} ≤m (m/ε)^{−1.07} ≤ε.

## Mandatory obligation IDs

integrity-dependencies

proof-2_3

proof-2_5

proof-3_8

proof-4_4

proof-4_11

proof-5_1

proof-5_2

proof-6_3

proof-7_3

proof-7_5

proof-runtime

proof-1_1

proof-1_4

proof-1_5

use-2_3

use-2_5

use-3_8

use-4_4

use-4_11

use-5_1

use-5_2

use-6_3

use-7_3

use-7_5

use-runtime

use-1_1

use-1_4

use-1_5

retire-2_1

retire-3_5

retire-4_2

retire-4_6

retire-4_8

retire-4_9

retire-5_3

retire-6_1

retire-7_1

retire-7_2

retire-7_4

target-1_1

target-1_5
