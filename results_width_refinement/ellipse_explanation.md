# Candidate F contour — only 2 residual dof; not for manuscript

The retained diagnostic uses the requested threshold

    q = p F_{p,nu;0.95} = 2 F_{2,2;0.95} = 38,

with four lattice points and two regression residual degrees of freedom.
`program/verification/ellipse_diagnostic.py` computes the paired slope
covariance from those points and uses it as a plug-in ellipse shape. The
48×24 plane-strain Case E affine map gives an illustrative range approximately
−0.55 to +0.93 V over this contour (`ellipse_38.csv`). This range is not a
measured or validated device interval and is not for the manuscript.

**Statistical qualification:** 2F(2,2) has the usual joint 95% interpretation
when the covariance shape is known and only a common scalar variance is
estimated independently with two degrees of freedom, or for two coefficients
of a single-response normal linear model. Here the two slopes come from two
paired lattice responses and their full 2×2 covariance shape is itself
estimated from the same two residual degrees of freedom. Treating this
estimated shape as fixed does not establish 95% coverage for the plug-in
contour. An exact unknown-multivariate-covariance construction is a different
statistical model; an F contour for two coefficients of one response should
not be silently substituted for it. Neither model's assumptions can be checked
reliably with these data. The sign of alpha3 remains undetermined by competing
fit windows.
