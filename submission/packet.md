# Lattice proof golf · bound review packet

All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.

Protected seed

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

notation | Running time, inputs and circuit conventions | uses fixed foundations

params | Table 5.1 · parameter choices | uses fixed foundations

5.1 | Lemma 5.1 (Bounds for the parameters) | uses params

lattices | Definitions 1.2–1.3 · lattices and discrete Gaussians | uses fixed foundations

6.1 | Lemma 6.1 (Embedding; following [Kan87]) | uses lattices

J | §2 · notation for the integral lattice | uses lattices

2.1 | Proposition 2.1 (Minkowski’s lemma) | uses J

2.2 | Definition 2.2 · projections | uses fixed foundations

2.3 | Proposition 2.3 (Isometries that act trivially on J♯/2J) | uses 2.1, 2.2, J

2.4 | Definition 2.4 · the finite group | uses 2.2, J

2.5 | Lemma 2.5 (Properties of Γ) | uses 2.3, 2.4

3.1 | Definitions 3.1–3.2 · hiding and Hermite form | uses fixed foundations

3.4 | Definition 3.4 · the class state | uses 3.1, 2.4

3.5 | Theorem 3.5 (Stabilizer of the class state in Γ) | uses 2.1, 2.5, 3.4

3.3 | Lemma 3.3 (Hermite normal form of a tuple; compare [DvW22, proof of Lemma 3.1]) | uses 3.1

foundations | Fixed appendix prerequisites | uses fixed foundations

3.8 | Proposition 3.8 (Preparation of the class state) | uses 3.5, 3.3, foundations

4.1 | Section 4 parameters and Definition 4.1 | uses 2.4

4.2 | Lemma 4.2 (Isotypic components) | uses 2.5, 3.1, 4.1

4.4 | Construction 4.3 and Proposition 4.4 · subgroup state conversion | uses 4.2

4.6 | Corollary 4.6 (States that hide HΓi) | uses 3.5, 4.4, 4.1

4.7 | Definition 4.7 · Fourier sampling | uses fixed foundations

4.8 | Lemma 4.8 (Simon’s algorithm for arbitrary subspaces) | uses 4.7, 3.1

4.9 | Lemma 4.9 (Lifting) | uses 2.5, 4.1

4.11 | Algorithm 4.10 and Theorem 4.11 · generators of H | uses 4.6, 4.8, 4.9, foundations

5.2 | Theorem 5.2 (Unimodular summands) | uses 2.3, 2.5, 3.8, 4.6, 4.11, 5.1

6.3 | Proposition 6.3 (Decoder) | uses 6.1, 2.3, 5.2

metric | §7.1 · inner product and coordinates | uses lattices

7.1 | Lemma 7.1 (Change of the inner product) | uses metric

7.2 | Lemma 7.2 (Tail bound and Gaussian mass for an integral form) | uses metric, foundations

7.3 | Proposition 7.3 (Gaussian sampling given short dual vectors) | uses 6.3, 7.1, 7.2, foundations

7.4 | Proposition 7.4 (Dual vectors of norm at most 6 m) | uses 7.3, 7.2, foundations

7.5 | Proposition 7.5 (Short dual vectors) | uses 7.4

runtime | §7.3 · common resource bound | uses notation, 5.1, 7.5

5.3 | Corollary 5.3 (Reduction of the error probability) | uses 5.2, 2.3

width | Input hypotheses of Theorem 1.4(c) and (Width) | uses lattices, notation

1.4 | Theorem 1.4 (Integral lattices) | uses runtime, 7.5, 6.3, 7.3, 7.1, 5.2, 5.3, width

1.1 | Theorem 1.1 (Rotations of ℤᵐ) | uses 1.4, 2.3, runtime, notation

1.5 | Corollary 1.5 (Gaussian sampler) | uses 1.4, runtime, width

## Mandatory obligation IDs

baseline:source
