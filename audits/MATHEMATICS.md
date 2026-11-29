# Q3575 independent proof review

**High confidence.** The proof is valid over Q for each integral slice of the stated box and answers the degree-one question. In the source, Theorem C gives exactly the three operator families used, and Theorem B gives generation on the 0–1 hypersimplex. [Libman–Miller, Theorems B and C](https://arxiv.org/html/2608.27438v1#S1.SS4)

Checked diagram in each grade r:

    hypersimplex coordinates (y_ij) --group sums--> box coordinates (x_i)
    harmonic polynomials V_source --diagonal S--> V_target
    V_target --linear lift L_r--> V_source, with S L_r = identity

The operators in the first line concern point coordinates; the restriction in the second line is compatible with differentiation because the pulled-back x_i symbol is Σ_j y_ij. Pullback is injective as a polynomial map, so it preserves nonzero top-degree parts. The containment of leading-part ideals follows from point images going into the target and does not need a reverse image claim. On the target side, the coordinate cap comes from the corresponding falling factorial, and vanishing of every derivative of order rℓ+1 is equivalent to total degree ≤rℓ in characteristic zero. The linear sum condition uses the top part of the affine slicing equation.

For the lift, regard each group as rm_i formal slots, divided into m_i clone classes of size r. The coefficient numerator counts choices of a slots with clone multiplicities k_j, and the denominator counts all choices, giving diagonal identity. Upon differentiation toward multiplicities k of total a−1, the coefficient numerator is the number of compatible extensions, rm_i−a+1, times the product at k. The identity (rm_i−a+1)/binom(rm_i,a)=a/binom(rm_i,a−1) is the required normalization and also covers a=rm_i. At the clone cap a term with k_j=r contributes zero. Hence the group derivative commutes with the lift even at the cap, and tensoring commutes with the sum of all derivatives. Source Theorem C applies at cap r and slice rℓ≤floor(rM/2). Surjectivity in each grade, plus the algebra map S itself, suffices; no product compatibility of L_r is needed. For upper slices use affine reflection on each dilation and observe that homogeneous top parts are changed only by a sign; endpoint lattice sets are singletons.

Packet replay checked 250 diagonal identities, 14,999 derivative coefficients and 1,010 direct graded dimension comparisons. These are diagnostic. The argument gives the unequal-cap result and the three-condition characterization on the lower half, with upper slices interpreted by reflection. Cohen–Macaulayness, the canonical module and arbitrary coefficient fields remain outside the claim.
