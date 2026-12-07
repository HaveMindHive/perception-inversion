# Track OA3: is 32 exp(pi/4 - 1/2) the Hasenfratz-Maggiore-Niedermayer O(4) prediction on the standard lattice?
# Inputs (recalled literature values, not taken from the OpenAI preprints):
#   HN 1990 general N: m / Lambda_MSbar = (8/e)^(1/(N-2)) / Gamma(1 + 1/(N-2))
#   standard nearest-neighbour action beta * sum sigma.sigma: Lambda_MSbar / Lambda_L = sqrt(32) exp(pi / (2(N-2)))
#   two-loop: b0 = (N-2)/(2 pi), b1 = (N-2)/(2 pi)^2, g^2 = 1/beta,
#   a Lambda_L = (b0 g^2)^(-b1/b0^2) exp(-1/(b0 g^2))  [1 + O(1/beta)]
# Run: nice -n 10 python3 hmn_constant_check.py
from math import e, exp, gamma, log, pi, sqrt

N = 4
b0, b1 = (N - 2) / (2 * pi), (N - 2) / (2 * pi) ** 2

m_over_LMS = (8 / e) ** (1 / (N - 2)) / gamma(1 + 1 / (N - 2))
LMS_over_LL = sqrt(32) * exp(pi / (2 * (N - 2)))
# a*Lambda_L = (b0/beta)^(-b1/b0^2) e^{-beta/b0} = (pi beta)^{1/2} e^{-pi beta} for N = 4
prefactor_LL = (1 / b0) ** (b1 / b0**2)          # coefficient of beta^{1/2}: sqrt(pi)
pred = m_over_LMS * LMS_over_LL * prefactor_LL     # m_lat ~ pred * sqrt(beta) e^{-pi beta}
openai = 32 * exp(pi / 4 - 0.5)

print(f"b1/b0^2 = {b1 / b0**2:.6f} (power of beta, want 1/2); 1/b0 = {1 / b0:.6f} (want pi)")
print(f"m/Lambda_MSbar (O(4))        = {m_over_LMS:.10f}   sqrt(32/(pi e)) = {sqrt(32 / (pi * e)):.10f}")
print(f"  [8/e = {8 / e:.10f} is the O(3) value, not O(4)]")
print(f"Lambda_MSbar/Lambda_L (O(4)) = {LMS_over_LL:.10f}")
print(f"HMN x lattice ratio x sqrt(pi) = {pred:.10f}")
print(f"OpenAI 32 e^(pi/4-1/2)         = {openai:.10f}   rel diff {abs(pred / openai - 1):.2e}")

# Internal consistency of the OpenAI exact paper (o4_exact p4-5): Brownian regulator mass 32 sqrt2 sqrt(b) e^{-pi b}
# with finite coupling shift beta - b = 1/4 - (1 + log 2)/(2 pi) + o(1).
for beta in (5.0, 20.0, 80.0):
    b = beta - (0.25 - (1 + log(2)) / (2 * pi))
    ratio = 32 * sqrt(2) * sqrt(b) * exp(-pi * b) / (sqrt(beta) * exp(-pi * beta))
    print(f"beta={beta:5.1f}: Brownian-shift prefactor = {ratio:.8f}  (-> {openai:.8f})")

# O(3) cross-check of the drift used in the O(3) paper: beta_N = H + (log L / 2 pi) N  <=> b0 = 1/(2 pi) for N = 3.
assert abs(b0 - 1 / pi) < 1e-15 and abs(b1 / b0**2 - 0.5) < 1e-15
assert abs(pred / openai - 1) < 1e-12
assert abs(32 * sqrt(2) * exp(-pi * ((1 + log(2)) / (2 * pi) - 0.25)) - openai) < 1e-9
print("all asserts pass")
