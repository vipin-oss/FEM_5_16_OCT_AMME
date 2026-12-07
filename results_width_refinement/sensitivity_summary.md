# Case E crossing sensitivity: conditional numerical diagnostic

Nominal alpha3 = -4.3 × 10^-6/K; alpha1 = 21.8 × 10^-6/K. The
four-point (298–343 K) linear OLS c-axis slope has residual-based SE
3.261 × 10^-6/K, conditional on that fit and fixed normalization; its
fitted slope is -4.344 × 10^-6/K, not exactly the rounded nominal value.
We vary nominal alpha3 by that SE while holding alpha1 and all other
parameters fixed. This is not a confidence interval for the local derivative.

Level-1 and level-2 nominal solves each have a sign change of the order of tens of W/h. Linear
interpolation between the nearest solved sign-changing widths is used only as
a numerical sensitivity diagnostic, **not a solved zero**: it suggests the
level-2 crossing is about 0.5 W/h higher than level 1. Both x/z and lateral
meshes changed, so this does not isolate any one direction or quantify
continuum error. Sample results and residuals are in crossing_sensitivity.csv
and width_*_level_2.csv.

For alpha3 minus one SE, level-1 solves are negative at W/h 80 and positive at
90; a local secant estimate is about 86, a shift of about +48 from the
level-1 nominal estimate. For alpha3 plus one SE, level-1 solves are negative
at 22 and positive at 23; a local secant estimate is about 23, a shift of about
-16. These are **interpolated estimates**, not directly solved zeroes, and
not probabilistic intervals. The voltage at fixed geometry is affine in alpha3
for this linear model: at W/h 40 the two perturbed solves average to the
nominal level-1 voltage to roundoff. The width-root itself is not assumed
linear in alpha3; each reported estimate uses its own solved width pair.
Sensitivity is conditional on the coarse mesh and chosen one-SE fit.
