# Conditional joint ellipse: assumption-dependent, not for manuscript

The four-point paired OLS fit estimates a full 2×2 residual covariance from
nu = n − 2 = 2 residual degrees of freedom. Under independent multivariate
normal paired errors, fixed temperatures, a common covariance and fixed
normalization, the exact finite-sample Hotelling construction for a
2-component regression slope, using that estimated covariance, is

    q = p nu/(nu − p + 1) F_{p,nu−p+1;0.95}
      = 4 F_{2,1;0.95} ≈ 798,  p = 2, nu = 2.

Thus 798 is the **squared Mahalanobis threshold**, with semiaxis multiplier
sqrt(q) ≈ 28.25. This is why the remote script used 798: it chose the
full-unknown-covariance Hotelling distribution, not the 2 F(2,2) construction.
Its use was not justified by sufficient evidence that these assumptions hold.

The user's 2 F_{2,2;0.95} = 38 is a different construction, applicable for
example when the covariance shape is known and only an independent common
scale is estimated with two degrees of freedom. 798 is approximately the
99.75th percentile of *that* 2 F(2,2) distribution; it is the 95th percentile
under the distinct Hotelling F(2,1) construction above. These reference
models must not be interchanged. The four paired residuals are far too few to
check distributional and covariance assumptions reliably; normalized lattice
measurements also have stated uncertainties and possible systematic errors.

The remote affine plane-strain Case E map ranged approximately −3.2 to +3.58 V
on the Hotelling ellipse. **Assumption-dependent, not for manuscript**: neither
this ellipse nor this voltage range is a measured device interval, physical
validation, or probability of polarity. It excludes other material and model
uncertainties, extends well beyond observed data, and should not be used as a
manuscript claim without independent statistical and physical justification.
Local alpha3 sign remains undetermined by the competing fit windows.
