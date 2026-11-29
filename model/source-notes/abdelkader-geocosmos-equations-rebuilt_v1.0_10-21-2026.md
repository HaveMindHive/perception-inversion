# Abdelkader (1983), "A Geocosmos", Speculations in Science and Technology 6(1):81-89
## Equations rebuilt from the page scans, each verified numerically

Verification script: `verify-geocosmos-equations_v1.0_10-21-2026.py` (all PASS).
Notation: Earth radius a; outside point (X,Y,Z), radius R (the Copernican universe C);
inside image (x,y,z), radius r (the Geocosmos G); origin-sphere radius rho << a.
Received 20 Aug 1981. Published Vol. 6 No. 1, 1983. Reviewer comment printed after the references.

## Equation map (numbers inferred from the text cross-references)

| # | Page | Content | Status |
|---|------|---------|--------|
| 1 | 82 | x = a²X/R², y = a²Y/R², z = a²Z/R² | read, verified |
| 2 | 82 | inverse: X = a²x/r², etc. | read, verified |
| 3 | 82 | **rR = a²** | read, verified |
| 4 | 82 | **(r-rho)R = a(a-rho)** | read, verified |
| 5 | 82 | x = a(a-rho)X/R² + rho X/R (same for y, z) | read, verified |
| 6 | 82 | inverse: X = a(a-rho)x / (r(r-rho)) | read, verified |
| 7 | 83 | sphere: (X-X0)²+(Y-Y0)²+(Z-Z0)² = c², with a+c <= |X0| | read |
| 8 | 83 | image sphere centre kX0, radius kc, k(|X0|²-c²) = a² | read, verified |
| 9 | 83 | r = rho + nF ± [n²F² - n a(a-rho)]^½, n(|X0|²-c²) = a(a-rho) | read, verified |
| 10 | 83 | rho=0: r = kF ± [k²F² - k a²]^½ | read, verified |
| 11 | 84 | straight line (X-X1)/(X2-X1) = (Y-Y1)/(Y2-Y1) = (Z-Z1)/(Z2-Z1) | number clipped; fixed by "apply (6) to (11)" |
| 12 | 84 | image circle: Σ(x/r²-x1/r1²) = η(y/r²-y1/r1²) = ζ(z/r²-z1/r1²) | number clipped; verified |
| 13 | 84 | Σ = (x2/r2²-x1/r1²)^-1, η, ζ likewise | number inferred from p.85 "given by (13)" |
| (13') | 84-85 | modified-map version of 12 with Σ1, η1, ζ1 | unnumbered in the scan |
| 14 | 85 | r = rho + σ(η1 sin φ - Σ1 cos φ), σ(η1y1 - Σ1x1) = r1(r1-rho) | read, verified |
| 15 | 85 | rho=0: r = τ(η sin φ - Σ cos φ), τ(ηy1 - Σx1) = r1² | read, verified |
| 16 | 85 | s · r(r-rho)/(a(a-rho)) | read, see note |

The "equations 11-13" that Griffin cites for the light behavior are the line-to-circle set: 11 (line), 12 (circle), 13 (the Σ, η, ζ constants).

## Recovered from clipped lines

- **p.84, Moon size.** The scan cuts off the upper bound. Recomputed from (8), the Moon's image diameter is about **1,069 m at perigee, 955 m mean, 858 m at apogee**. That matches the printed lower bound, 860 m, so the clipped upper figure is about 1,070 m.
- **p.84, Sun size.** Printed 2.6 and 2.4 m. Recomputed: **2.61 m (perihelion) and 2.44 m (aphelion)**.
- **p.82, origin-sphere.** The scan has 4πρ² = 31 416 km² for ρ = 50 km, which matches. The 127 cm Earth gives a 1 cm origin-sphere.
- **p.86, vision-sphere.** The text says the image of the half-space beyond the horizon plane is a sphere of diameter a. This is correct: the tangent plane at distance a inverts to a sphere of diameter a²/a = a.
- **p.87:** 23h 56m 4s is the printed sidereal day. The Sun period is 24h and the Moon's about 24h 58m.
- **Clipped line ends on pp. 82, 84, 86, 87, 88.** The sentences are fully recoverable from context. No equation content is lost. Only the equation numbers (1), (2), (3), (6), (11), (12) at the right margin of p.82 and p.84 are cut off, and those are fixed by the cross-references above.

## Findings beyond the paper

1. **Eq. (16) is anisotropic once rho > 0.** For the modified map the radial scale factor is (r-rho)²/(a(a-rho)), and the tangential one is r(r-rho)/(a(a-rho)). The printed (16) is the tangential factor. At rho = 0 both equal (r/a)², so the classical statement "speed s(r/a)²" is exact. For r >> rho the two agree to under 2%, which is why the paper calls it approximate. At r = 2·rho the radial speed is half the tangential one.
2. **Light speed goes to zero at the origin-sphere** in both factors, which is the "light from the neighborhood of the origin-sphere takes very long to reach the Earth" claim.
3. **The mapping is conformal at rho = 0** (angle magnitudes preserved, sense reversed, as the paper says on p.84). For rho > 0 it is radially rescaled, so angles still hold but lengths are direction-dependent.
4. **Reviewer's point:** if scale changes happen across cosmological regions, they would also occur when drilling through the Earth, so the drilling test is not falsifiable. This is the same reciprocity point as Gardner's.
