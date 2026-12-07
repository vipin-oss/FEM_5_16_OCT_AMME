# Free-block identity and sign conventions — unresolved pending Eklund SI

The code uses engineering strain and E = −grad(phi), with

    sigma = C (epsilon − alpha DeltaT) − e^T E
    D     = e epsilon + k E + p1 DeltaT.

For tetragonal axes x,y,z, the thermal strain vector is
[alpha1, alpha1, alpha3, 0, 0, 0] DeltaT and e's z row is
[e31, e31, e33, 0, 0, 0]. At E=0, the stress-free thermal
polarization coefficient is therefore

    p2_z = 2 e31 alpha1 + e33 alpha3;  p_total,z = p1_z + p2_z.

For the code's nominal inputs, e31 = −0.7 C/m², e33 = +6.7 C/m²,
alpha1 = +21.8e−6/K, alpha3 = −4.3e−6/K, and p1_z = −3.41e−4 C/m²K.
Thus p2_z = −5.933e−5 and p1_z+p2_z = −4.0033e−4 C/m²K.
The latter is the coefficient at E=0, not by itself the open-circuit D.
For the free, open-circuit block sigma=D=0, the code uses

    E = −(k + e C⁻¹ eᵀ)⁻¹ (p1 + e alpha) DeltaT,
    epsilon = alpha DeltaT + C⁻¹ eᵀ E.

`remaining_diagnostics.py` checks the resulting affine element state.
The algebra is internally consistent **under these signs and tensor
conventions**. Its correspondence to the source's definitions and physical
signs remains **UNRESOLVED until Eklund supplementary information is
available and checked**. It is not material validation.
