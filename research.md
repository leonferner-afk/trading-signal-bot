# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-21, out-of-sample (OOS) from 2025-02-20. Setups invalidated at the next open (skipped): 1399.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +14.0%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.81 · OOS +12.4%/yr, Sharpe 0.74

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 79.7 | 87% | 21 | +0.23 | +7.7% | -78% | 0.39 | 0.50 | -5.0% | 0.01 | — |
| random picks, trend filter | 69.1 | 80% | 20 | +0.14 | +5.7% | -63% | 0.34 | 0.63 | -17.2% | -0.45 | — |
| RS leaders, trend filter | 73.9 | 68% | 22 | +0.35 | +18.4% | -56% | 0.68 | 0.85 | +8.9% | 0.42 | 47% |
| RS leaders near 52w high | 68.5 | 76% | 24 | +0.53 | +28.8% | -36% | 0.99 | 1.23 | +6.5% | 0.37 | 100% |
| signals score>=70, trend | 47.1 | 61% | 20 | +0.24 | +7.8% | -35% | 0.47 | 0.65 | -1.9% | 0.04 | 20% |
| signals score>=70, trend, RS top 20% | 41.3 | 49% | 22 | +0.53 | +18.7% | -33% | 0.88 | 1.03 | +10.0% | 0.55 | 88% |
| signals, trend, RS top 20% | 78.6 | 78% | 21 | +0.64 | +36.5% | -48% | 1.07 | 1.26 | +20.6% | 0.69 | 100% |
| signals, trend, RS top 20%, near 52w high | 75.0 | 78% | 22 | +0.52 | +26.7% | -35% | 0.94 | 1.11 | +23.4% | 0.78 | 97% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +18.4% / 0.68 | +14.8% / 0.58 | +9.7% / 0.45 |
| RS leaders near 52w high | +28.8% / 0.99 | +24.4% / 0.87 | +15.8% / 0.64 |
| signals score>=70, trend | +7.8% / 0.47 | +4.9% / 0.34 | +1.1% / 0.16 |
| signals score>=70, trend, RS top 20% | +18.7% / 0.88 | +16.1% / 0.78 | +12.4% / 0.64 |
| signals, trend, RS top 20% | +36.5% / 1.07 | +31.3% / 0.95 | +23.3% / 0.77 |
| signals, trend, RS top 20%, near 52w high | +26.7% / 0.94 | +21.6% / 0.80 | +14.2% / 0.59 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +15.6% | -47% | 0.79 | -0.33 |
| random picks, trend filter | +17.3% | -42% | 0.89 | 0.40 |
| RS leaders, trend filter | +24.8% | -28% | 1.11 | 0.40 |
| RS leaders near 52w high | +23.8% | -27% | 1.05 | 0.35 |
| signals score>=70, trend | +11.9% | -29% | 0.75 | 0.25 |
| signals score>=70, trend, RS top 20% | +16.0% | -27% | 0.96 | 0.54 |
| signals, trend, RS top 20% | +15.5% | -36% | 0.76 | 0.79 |
| signals, trend, RS top 20%, near 52w high | +16.9% | -26% | 0.81 | 0.61 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6468 | 16 | +0.233 | -1.11 | 0.81 | -0.333 (-4.17) | 3.2% | 1382 | +0.092 |
| breakout | fixed | SPY>200d & stock>200d | 5094 | 16 | +0.173 | -1.12 | -0.02 | -0.265 (-3.90) | 2.9% | 1077 | +0.118 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2115 | 17 | +0.345 | -1.08 | 0.85 | -0.202 (-1.89) | 5.3% | 479 | +0.454 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1720 | 18 | +0.391 | -1.08 | 0.94 | -0.118 (-1.07) | 4.2% | 359 | +0.672 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 731 | 22 | +0.441 | -1.00 | 1.90 | +0.004 (0.03) | 5.8% | 121 | +0.468 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 444 | 23 | +0.567 | -0.98 | 2.33 | +0.092 (0.46) | 7.7% | 81 | +0.581 |
| momentum | fixed | all | 5370 | 21 | +0.225 | -1.04 | 1.41 | -0.301 (-4.34) | 3.5% | 1175 | +0.080 |
| momentum | fixed | SPY>200d & stock>200d | 4718 | 21 | +0.261 | -1.04 | 1.42 | -0.125 (-2.03) | 3.4% | 1035 | +0.128 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1918 | 22 | +0.358 | -1.02 | 1.90 | -0.077 (-0.92) | 6.1% | 442 | +0.301 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1577 | 22 | +0.366 | -1.04 | 1.85 | -0.019 (-0.22) | 4.4% | 349 | +0.306 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.250 (0.92) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.314 (0.86) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8173 | 19 | +0.233 | -1.07 | 1.18 | -0.311 (-4.83) | 3.3% | 1764 | +0.168 |
| combined | fixed | SPY>200d & stock>200d | 6695 | 19 | +0.196 | -1.08 | 0.44 | -0.207 (-3.58) | 3.0% | 1436 | +0.176 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2796 | 20 | +0.380 | -1.05 | 1.62 | -0.109 (-1.32) | 5.4% | 638 | +0.546 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2296 | 20 | +0.389 | -1.05 | 1.64 | -0.032 (-0.41) | 4.2% | 486 | +0.671 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 809 | 22 | +0.459 | -0.98 | 1.68 | -0.013 (-0.10) | 6.4% | 145 | +0.455 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 491 | 23 | +0.573 | -0.96 | 2.04 | +0.038 (0.21) | 8.6% | 96 | +0.582 |
| baseline_random | fixed | all | 17712 | 25 | +0.311 | -1.02 | 4.66 | — (—) | 4.9% | 4231 | +0.195 |
| baseline_random | fixed | SPY>200d & stock>200d | 11100 | 23 | +0.296 | -1.03 | 2.87 | — (—) | 3.6% | 2478 | +0.174 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4643 | 21 | +0.294 | -1.03 | 2.75 | — (—) | 6.0% | 1113 | +0.184 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3149 | 22 | +0.365 | -1.04 | 2.51 | — (—) | 4.0% | 685 | +0.282 |
| breakout | wide | all | 5206 | 33 | +0.273 | -0.95 | 2.84 | -0.171 (-3.17) | 5.5% | 1099 | +0.321 |
| breakout | wide | SPY>200d & stock>200d | 4152 | 32 | +0.282 | -0.97 | 1.98 | -0.071 (-1.53) | 5.0% | 860 | +0.353 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1764 | 34 | +0.415 | -0.93 | 2.29 | -0.055 (-0.87) | 9.0% | 401 | +0.417 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1464 | 35 | +0.462 | -0.93 | 2.85 | +0.051 (0.78) | 7.4% | 307 | +0.424 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 703 | 33 | +0.380 | -0.91 | 2.28 | -0.002 (-0.02) | 9.0% | 118 | +0.315 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 422 | 33 | +0.473 | -0.89 | 2.72 | +0.097 (0.65) | 11.6% | 80 | +0.348 |
| momentum | wide | all | 4444 | 32 | +0.244 | -0.98 | 2.41 | -0.192 (-3.25) | 4.7% | 948 | +0.192 |
| momentum | wide | SPY>200d & stock>200d | 3924 | 32 | +0.285 | -0.98 | 2.49 | -0.034 (-0.67) | 4.6% | 843 | +0.224 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1610 | 33 | +0.344 | -0.96 | 2.23 | -0.059 (-0.94) | 7.9% | 369 | +0.310 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1355 | 33 | +0.327 | -0.97 | 2.05 | -0.023 (-0.38) | 5.7% | 295 | +0.329 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.278 | -0.90 | 1.05 | -0.039 (-0.22) | 14.4% | 35 | +0.618 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 32 | +0.455 | -0.87 | 1.29 | -0.015 (-0.06) | 19.8% | 24 | +0.722 |
| combined | wide | all | 6209 | 33 | +0.258 | -0.97 | 2.74 | -0.186 (-3.64) | 5.1% | 1317 | +0.274 |
| combined | wide | SPY>200d & stock>200d | 5150 | 32 | +0.279 | -0.98 | 2.03 | -0.073 (-1.81) | 4.8% | 1093 | +0.288 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2233 | 33 | +0.365 | -0.95 | 2.29 | -0.055 (-0.94) | 8.3% | 517 | +0.382 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1865 | 34 | +0.384 | -0.95 | 2.60 | +0.028 (0.49) | 6.6% | 397 | +0.395 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 766 | 33 | +0.367 | -0.91 | 1.89 | -0.035 (-0.37) | 9.0% | 138 | +0.369 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 455 | 33 | +0.453 | -0.89 | 2.23 | +0.017 (0.12) | 12.1% | 92 | +0.429 |
| baseline_random | wide | all | 12452 | 36 | +0.295 | -0.95 | 5.08 | — (—) | 6.0% | 2870 | +0.248 |
| baseline_random | wide | SPY>200d & stock>200d | 8152 | 33 | +0.276 | -0.97 | 3.14 | — (—) | 4.6% | 1773 | +0.190 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3449 | 32 | +0.286 | -0.97 | 3.11 | — (—) | 8.0% | 797 | +0.268 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2537 | 33 | +0.314 | -0.98 | 2.79 | — (—) | 5.2% | 537 | +0.327 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +14.0%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.81 · OOS +12.4%/yr, Sharpe 0.74

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 40.7 | 89% | 26 | +0.32 | +6.4% | -35% | 0.49 | 0.69 | -6.2% | -0.39 | — |
| random picks, trend filter | 32.6 | 77% | 26 | +0.35 | +9.9% | -21% | 0.78 | 0.89 | +6.4% | 0.54 | — |
| RS leaders, trend filter | 42.3 | 75% | 22 | +0.21 | +7.1% | -26% | 0.46 | 0.60 | -1.8% | 0.01 | 75% |
| RS leaders near 52w high | 41.0 | 75% | 20 | +0.10 | +4.1% | -27% | 0.30 | 0.47 | -6.2% | -0.22 | 45% |
| signals score>=70, trend | 15.0 | 35% | 22 | +0.20 | +2.2% | -16% | 0.28 | 0.37 | +4.1% | 0.48 | 17% |
| signals score>=70, trend, RS top 20% | 10.9 | 24% | 21 | +0.26 | +1.7% | -19% | 0.25 | 0.36 | +2.9% | 0.44 | 7% |
| signals, trend, RS top 20% | 41.4 | 78% | 21 | +0.27 | +5.9% | -30% | 0.43 | 0.50 | +7.4% | 0.51 | 65% |
| signals, trend, RS top 20%, near 52w high | 42.5 | 78% | 21 | +0.25 | +6.1% | -33% | 0.45 | 0.56 | +5.0% | 0.37 | 85% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +7.1% / 0.46 | +4.0% / 0.30 | -0.3% / 0.07 |
| RS leaders near 52w high | +4.1% / 0.30 | +1.0% / 0.14 | -3.5% / -0.10 |
| signals score>=70, trend | +2.2% / 0.28 | +0.9% / 0.14 | -1.1% / -0.07 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.25 | +0.6% / 0.12 | -0.8% / -0.06 |
| signals, trend, RS top 20% | +5.9% / 0.43 | +2.6% / 0.24 | -2.2% / -0.05 |
| signals, trend, RS top 20%, near 52w high | +6.1% / 0.45 | +2.8% / 0.25 | -2.0% / -0.05 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +8.2% | -20% | 0.63 | 0.58 |
| random picks, trend filter | +7.3% | -25% | 0.62 | 1.18 |
| RS leaders, trend filter | +6.9% | -21% | 0.47 | 0.13 |
| RS leaders near 52w high | +4.9% | -26% | 0.36 | 0.29 |
| signals score>=70, trend | +2.5% | -16% | 0.33 | 0.97 |
| signals score>=70, trend, RS top 20% | +3.0% | -17% | 0.43 | 0.84 |
| signals, trend, RS top 20% | +6.8% | -21% | 0.50 | 0.42 |
| signals, trend, RS top 20%, near 52w high | +6.4% | -27% | 0.49 | 0.60 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2273 | 16 | +0.011 | -1.17 | -0.89 | -0.507 (-4.52) | 0.2% | 437 | -0.101 |
| breakout | fixed | SPY>200d & stock>200d | 1857 | 16 | -0.071 | -1.18 | -1.17 | -0.356 (-3.35) | 0.1% | 358 | -0.124 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 757 | 18 | +0.210 | -1.12 | 0.92 | +0.017 (0.08) | 0.1% | 148 | +0.235 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 709 | 17 | +0.233 | -1.12 | 1.01 | +0.116 (0.56) | 0.1% | 144 | +0.279 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 157 | 21 | +0.157 | -1.02 | 0.79 | -0.125 (-0.46) | 0.0% | 25 | +0.568 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 20 | +0.169 | -1.01 | 0.75 | -0.089 (-0.27) | 0.0% | 14 | +0.599 |
| momentum | fixed | all | 2194 | 22 | +0.132 | -1.10 | 0.68 | -0.331 (-3.65) | 0.1% | 452 | +0.046 |
| momentum | fixed | SPY>200d & stock>200d | 1949 | 22 | +0.170 | -1.10 | 0.46 | -0.162 (-1.90) | 0.1% | 404 | +0.132 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 832 | 22 | +0.199 | -1.08 | -0.06 | -0.210 (-1.90) | 0.0% | 169 | +0.196 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 789 | 22 | +0.184 | -1.08 | -0.26 | -0.140 (-1.20) | 0.0% | 162 | +0.248 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.050 (-0.07) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | +0.092 (0.08) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3100 | 19 | +0.067 | -1.12 | -0.28 | -0.422 (-4.58) | 0.2% | 611 | -0.026 |
| combined | fixed | SPY>200d & stock>200d | 2637 | 19 | +0.034 | -1.13 | -0.70 | -0.269 (-3.17) | 0.1% | 515 | +0.013 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1126 | 20 | +0.167 | -1.08 | -0.17 | -0.188 (-1.83) | 0.0% | 219 | +0.109 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1066 | 20 | +0.160 | -1.09 | -0.15 | -0.096 (-0.95) | 0.0% | 212 | +0.152 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 171 | 21 | +0.171 | -1.02 | 0.88 | -0.111 (-0.43) | 0.0% | 30 | +0.287 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 21 | +0.249 | -1.00 | 1.02 | -0.003 (-0.01) | 0.0% | 16 | +0.383 |
| baseline_random | fixed | all | 7120 | 26 | +0.297 | -1.05 | 4.24 | — (—) | 0.6% | 1479 | +0.284 |
| baseline_random | fixed | SPY>200d & stock>200d | 4678 | 23 | +0.243 | -1.06 | 2.53 | — (—) | 0.2% | 936 | +0.223 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1891 | 23 | +0.255 | -1.07 | 1.83 | — (—) | 0.4% | 401 | +0.033 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1704 | 23 | +0.218 | -1.08 | 1.16 | — (—) | 0.1% | 339 | +0.135 |
| breakout | wide | all | 1932 | 33 | +0.160 | -1.00 | 1.20 | -0.233 (-3.07) | 0.3% | 361 | +0.203 |
| breakout | wide | SPY>200d & stock>200d | 1580 | 33 | +0.178 | -1.00 | 1.24 | -0.091 (-1.36) | 0.2% | 296 | +0.227 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 669 | 33 | +0.241 | -0.98 | 0.97 | -0.086 (-1.02) | 0.0% | 126 | +0.268 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 631 | 33 | +0.247 | -0.97 | 1.13 | -0.056 (-0.57) | 0.0% | 122 | +0.317 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 157 | 32 | +0.191 | -0.92 | 0.73 | -0.181 (-0.92) | 0.0% | 25 | +0.640 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 32 | +0.314 | -0.92 | 1.19 | -0.016 (-0.07) | 0.0% | 14 | +0.879 |
| momentum | wide | all | 1849 | 32 | +0.175 | -1.02 | 1.66 | -0.191 (-2.51) | 0.1% | 370 | +0.162 |
| momentum | wide | SPY>200d & stock>200d | 1646 | 33 | +0.221 | -1.02 | 1.81 | -0.031 (-0.50) | 0.1% | 337 | +0.208 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 716 | 34 | +0.241 | -0.99 | 1.09 | -0.079 (-1.11) | 0.0% | 147 | +0.147 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 679 | 34 | +0.249 | -0.99 | 1.26 | -0.029 (-0.36) | 0.0% | 142 | +0.194 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 35 | +0.080 | -0.94 | 0.44 | +0.066 (0.15) | 0.0% | 5 | -0.186 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 50 | +0.753 | -0.30 | 0.97 | +0.455 (0.65) | 0.0% | 2 | -0.382 |
| combined | wide | all | 2439 | 33 | +0.161 | -1.01 | 1.39 | -0.220 (-3.09) | 0.3% | 461 | +0.197 |
| combined | wide | SPY>200d & stock>200d | 2089 | 32 | +0.176 | -1.02 | 1.33 | -0.081 (-1.51) | 0.1% | 402 | +0.207 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 913 | 34 | +0.237 | -0.99 | 1.07 | -0.066 (-1.02) | 0.0% | 176 | +0.181 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 866 | 33 | +0.241 | -0.99 | 1.14 | -0.025 (-0.34) | 0.0% | 171 | +0.224 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 170 | 33 | +0.200 | -0.91 | 0.95 | -0.145 (-0.77) | 0.0% | 30 | +0.502 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 109 | 33 | +0.354 | -0.91 | 1.32 | +0.005 (0.02) | 0.0% | 16 | +0.721 |
| baseline_random | wide | all | 5206 | 37 | +0.275 | -0.97 | 4.36 | — (—) | 0.7% | 1051 | +0.292 |
| baseline_random | wide | SPY>200d & stock>200d | 3506 | 34 | +0.227 | -0.98 | 2.90 | — (—) | 0.2% | 682 | +0.204 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1484 | 34 | +0.249 | -0.99 | 2.22 | — (—) | 0.3% | 289 | +0.242 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1342 | 33 | +0.212 | -1.00 | 1.92 | — (—) | 0.1% | 251 | +0.267 |

## Momentum rotation — universe: all (from 2018-04-05, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +14.2% | -34% | 0.79 | 0.81 | +12.4% | 0.74 |
| equal-weight universe (no costs) | +25.3% | -42% | 0.98 | 1.04 | +18.0% | 0.77 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 44 | +24.2% | 111 | +26.0% | -81% | 0.68 | 0.62 | +44.6% | 0.86 | 50% | +25.0% / +23.7% | SE: +24.7%, Sharpe 0.66 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 14 | 92% | 36 | +21.0% | 79 | +30.2% | -71% | 0.73 | 0.84 | +6.6% | 0.43 | 75% | +28.9% / +26.9% | SE: +25.7%, Sharpe 0.68 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 22 | 80% | 39 | +5.8% | 46 | +9.8% | -74% | 0.44 | 0.64 | -26.8% | -0.22 | 0% | +8.0% / +5.3% | MARA: +6.1%, Sharpe 0.37 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 79% | 36 | +4.0% | 38 | +8.0% | -71% | 0.40 | 0.55 | -16.5% | -0.01 | 15% | +6.0% / +3.1% | CELH: +13.7%, Sharpe 0.50 |
| top5, in RS>=0.8, out RS<0.7 | 13 | 93% | 44 | +13.1% | 92 | +21.2% | -76% | 0.62 | 0.53 | +47.0% | 0.89 | 35% | +20.2% / +18.6% | SMCI: +17.8%, Sharpe 0.57 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 35 | +10.4% | 64 | +20.3% | -77% | 0.60 | 0.49 | +54.7% | 0.97 | 60% | +18.8% / +16.6% | VKTX: +14.7%, Sharpe 0.53 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 79% | 38 | +2.9% | 43 | +3.7% | -79% | 0.33 | 0.40 | -10.0% | 0.12 | 0% | +1.8% / -0.8% | TSLA: +9.8%, Sharpe 0.45 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 79% | 34 | +3.2% | 36 | +4.5% | -73% | 0.34 | 0.41 | -8.8% | 0.14 | 20% | +2.4% / -0.7% | CELH: +3.4%, Sharpe 0.32 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 42 | +22.2% | 107 | +30.9% | -70% | 0.78 | 0.91 | +11.1% | 0.49 | 65% | +29.9% / +28.5% | SE: +29.2%, Sharpe 0.75 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 36 | +14.9% | 74 | +27.9% | -62% | 0.73 | 0.88 | +4.2% | 0.40 | 70% | +26.7% / +24.8% | SE: +22.3%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 40 | +8.8% | 50 | +25.7% | -58% | 0.71 | 0.89 | -2.9% | 0.24 | 80% | +23.9% / +21.3% | APP: +18.9%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 38 | 79% | 37 | +7.2% | 42 | +23.6% | -67% | 0.68 | 0.84 | -0.2% | 0.29 | 80% | +21.7% / +18.8% | NIO: +24.7%, Sharpe 0.69 |
| top8, in RS>=0.8, out RS<0.7 | 20 | 92% | 49 | +18.8% | 93 | +32.4% | -59% | 0.78 | 0.82 | +29.4% | 0.72 | 80% | +31.3% / +29.6% | MARA: +26.9%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 35 | +16.1% | 63 | +26.5% | -72% | 0.69 | 0.69 | +29.9% | 0.73 | 85% | +25.0% / +22.7% | MARA: +19.7%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 35 | 79% | 41 | +7.3% | 46 | +17.6% | -55% | 0.57 | 0.70 | -3.6% | 0.21 | 45% | +15.7% / +13.0% | MARA: +18.2%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 42 | 79% | 35 | +9.7% | 38 | +25.2% | -64% | 0.68 | 0.78 | +2.6% | 0.33 | 85% | +22.9% / +19.6% | MARA: +21.4%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 33 | +21.8% | 99 | +29.4% | -63% | 0.76 | 0.83 | +26.0% | 0.68 | 95% | +28.4% / +27.0% | SE: +22.8%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, monthly | 11 | 93% | 48 | +55.2% | 159 | +42.0% | -58% | 0.92 | 0.92 | +58.6% | 1.01 | 95% | +41.2% / +40.2% | ENPH: +37.9%, Sharpe 0.88 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 50 | +27.5% | 129 | +34.7% | -47% | 0.92 | 1.07 | +24.5% | 0.67 | 100% | +33.8% / +32.5% | RKLB: +33.2%, Sharpe 0.90 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 43 | +31.8% | 110 | +42.9% | -66% | 0.89 | 0.97 | +24.8% | 0.67 | 100% | +41.4% / +39.9% | GME: +40.7%, Sharpe 0.92 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 17 | 93% | 44 | +27.5% | 108 | +33.2% | -62% | 0.80 | 0.88 | +23.3% | 0.65 | 90% | +31.7% / +30.2% | SE: +31.2%, Sharpe 0.77 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 34 | +9.7% | 28 | +43.8% | -60% | 0.94 | 1.12 | +3.0% | 0.33 | 100% | +39.8% / +34.2% | MARA: +33.1%, Sharpe 0.82 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 59 | 87% | 37 | +10.2% | 30 | +28.9% | -59% | 0.76 | 0.91 | +1.7% | 0.30 | 95% | +25.4% / +20.3% | MARA: +30.3%, Sharpe 0.78 |

## Momentum rotation — universe: largecap_2015 (from 2018-04-05, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +14.2% | -34% | 0.79 | 0.81 | +12.4% | 0.74 |
| equal-weight universe (no costs) | +14.7% | -37% | 0.84 | 0.80 | +15.2% | 1.07 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 53 | +9.9% | 116 | +16.9% | -36% | 0.74 | 0.75 | +18.7% | 0.71 | 95% | +16.1% / +14.8% | DVN: +13.4%, Sharpe 0.64 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 54 | +9.7% | 112 | +17.2% | -36% | 0.75 | 0.77 | +18.5% | 0.71 | 95% | +16.3% / +14.9% | DVN: +13.9%, Sharpe 0.66 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 50 | +3.3% | 48 | +11.9% | -26% | 0.62 | 0.77 | +2.0% | 0.21 | 100% | +10.1% / +7.4% | AVGO: +11.9%, Sharpe 0.65 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 50 | +3.3% | 48 | +12.0% | -26% | 0.62 | 0.78 | +2.1% | 0.21 | 95% | +10.1% / +7.4% | AVGO: +12.0%, Sharpe 0.65 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 49 | +5.3% | 84 | +12.5% | -36% | 0.58 | 0.65 | +10.7% | 0.48 | 100% | +11.4% / +9.7% | INTC: +11.0%, Sharpe 0.56 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 95% | 49 | +5.9% | 82 | +14.6% | -33% | 0.65 | 0.74 | +10.3% | 0.47 | 95% | +13.4% / +11.6% | INTC: +13.4%, Sharpe 0.64 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 47 | +2.6% | 42 | +10.2% | -29% | 0.55 | 0.74 | -0.6% | 0.12 | 95% | +8.2% / +5.2% | AVGO: +9.0%, Sharpe 0.52 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 47 | +2.6% | 42 | +10.2% | -29% | 0.55 | 0.74 | -0.8% | 0.11 | 100% | +8.1% / +5.1% | AVGO: +9.1%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 48 | +8.6% | 111 | +15.8% | -29% | 0.76 | 0.78 | +16.4% | 0.74 | 100% | +14.9% / +13.6% | DVN: +13.3%, Sharpe 0.68 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 17 | 93% | 48 | +7.4% | 106 | +14.5% | -29% | 0.72 | 0.73 | +14.9% | 0.69 | 100% | +13.7% / +12.3% | DVN: +11.8%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 79% | 47 | +2.8% | 50 | +9.1% | -28% | 0.56 | 0.66 | +3.2% | 0.25 | 90% | +7.4% / +4.9% | DVN: +8.4%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 32 | 79% | 47 | +2.8% | 50 | +9.1% | -27% | 0.56 | 0.66 | +3.1% | 0.25 | 80% | +7.4% / +4.9% | DVN: +8.5%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 48 | +4.7% | 81 | +12.9% | -26% | 0.66 | 0.72 | +10.0% | 0.52 | 100% | +11.7% / +9.9% | META: +9.8%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.8% | 79 | +12.6% | -29% | 0.65 | 0.71 | +9.4% | 0.50 | 100% | +11.3% / +9.5% | AVGO: +10.2%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 37 | 79% | 49 | +2.2% | 44 | +8.7% | -29% | 0.54 | 0.66 | +2.1% | 0.21 | 100% | +6.7% / +3.9% | AVGO: +8.0%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 37 | 79% | 49 | +2.2% | 43 | +8.6% | -29% | 0.54 | 0.66 | +2.0% | 0.20 | 95% | +6.7% / +3.8% | AVGO: +8.1%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 20 | 89% | 34 | +3.1% | 90 | +5.2% | -40% | 0.34 | 0.49 | -5.6% | -0.17 | 10% | +4.2% / +2.9% | GE: +3.6%, Sharpe 0.27 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 93% | 49 | +9.7% | 143 | +11.8% | -27% | 0.60 | 0.67 | +6.9% | 0.40 | 100% | +12.7% / +11.6% | DVN: +11.7%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 59 | +7.4% | 116 | +13.4% | -22% | 0.78 | 0.83 | +9.3% | 0.62 | 100% | +12.6% / +11.3% | GE: +10.8%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 45 | +6.8% | 105 | +12.3% | -30% | 0.64 | 0.63 | +14.5% | 0.66 | 80% | +11.4% / +10.0% | DVN: +10.4%, Sharpe 0.57 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 17 | 94% | 46 | +7.6% | 107 | +14.1% | -29% | 0.70 | 0.70 | +15.8% | 0.71 | 100% | +13.2% / +11.9% | DVN: +12.1%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 37 | +0.9% | 28 | +6.7% | -25% | 0.45 | 0.64 | -5.1% | -0.18 | 40% | +3.6% / -0.8% | DVN: +5.3%, Sharpe 0.38 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 33 | 90% | 46 | +2.7% | 54 | +10.6% | -24% | 0.63 | 0.73 | +3.2% | 0.26 | 95% | +8.8% / +6.2% | AVGO: +10.1%, Sharpe 0.60 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.75 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.77 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.77 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.78 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.65 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.74 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.74 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.74 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.78 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.72 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.71 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.49 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.83 | without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.63 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.70 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.64 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -4% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +10% |
| equal-weight group | -4% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +18% |
| top5, in RS>=0.8, out RS<0.5 | +8% | +14% | +12% | +22% | +0% | +11% | +37% | +15% | +34% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | +8% | +14% | +12% | +22% | -0% | +14% | +36% | +14% | +34% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +12% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +12% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | +5% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +30% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | +5% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +30% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +12% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +12% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -1% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +18% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -1% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +14% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +9% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -0% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +9% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | -1% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +20% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -1% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +19% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +7% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +9% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +7% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +9% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -9% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | -2% |
| top8, in RS>=0.8, out RS<0.5, monthly | -4% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +15% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +8% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +5% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -1% | +8% | +4% | +29% | -0% | +19% | +17% | +10% | +24% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -3% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +20% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | +2% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -10% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | +4% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | -0% |

## Rockets (from 2017-01-18, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.4%/yr, max DD -34%, Sharpe 0.83 · train+val +15.0%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1922 | 53 | +4.3% | +1.6% | 4.3% | -51% | +4.1% | -0.42% (-0.66) | -0.34% (n=566) | +5.2% | -40% | 0.35 | +11.7% / 0.63 | -19.8% | +9.3% | +5.2% |
| EPS surprise>0%, reaction>=10% | 936 | 52 | +5.8% | +1.4% | 6.2% | -51% | +4.1% | +0.94% (0.94) | +1.38% (n=131) | +19.5% | -41% | 0.84 | +23.0% / 0.98 | +9.7% | +9.3% | +20.7% |
| EPS surprise>10%, reaction>=5% | 1273 | 53 | +4.7% | +1.5% | 5.0% | -51% | +4.1% | +0.36% (0.43) | -0.50% (n=271) | +11.3% | -45% | 0.57 | +21.4% / 0.94 | -9.6% | +9.3% | +11.7% |
| EPS surprise>10%, reaction>=10% | 721 | 52 | +6.0% | +1.2% | 6.2% | -51% | +4.1% | +1.69% (1.40) | +1.65% (n=73) | +15.4% | -48% | 0.69 | +25.9% / 1.03 | -15.6% | +9.3% | +12.4% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 242 | 56 | +8.7% | +3.0% | 7.0% | -36% | +4.1% | +3.83% (1.82) | +3.65% (n=15) | +18.9% | -24% | 0.96 | +25.6% / 1.26 | +1.1% | +9.3% | +13.0% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 171 | 56 | +8.7% | +2.7% | 8.2% | -36% | +4.1% | +1.82% (0.78) | —% (n=4) | +14.7% | -24% | 0.88 | +19.6% / 1.15 | +3.0% | +9.3% | +9.5% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 245 | 42 | +3.6% | -3.5% | 3.7% | -21% | +4.1% | -1.75% (-1.08) | +1.62% (n=15) | +8.3% | -16% | 0.73 | +11.2% / 0.94 | -0.7% | +9.3% | +4.5% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 245 | 50 | +6.9% | -0.1% | 4.9% | -29% | +4.1% | +2.92% (1.52) | +2.98% (n=15) | +16.1% | -18% | 1.00 | +20.3% / 1.21 | +4.0% | +9.3% | +11.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 242 | 58 | +6.0% | +4.7% | 0.4% | -36% | +4.1% | +2.50% (1.43) | +4.07% (n=15) | +12.1% | -23% | 0.77 | +17.7% / 1.09 | -0.9% | +9.3% | +10.2% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 242 | 56 | +6.7% | +3.0% | 10.3% | -36% | +4.1% | +2.61% (1.40) | +5.43% (n=15) | +14.5% | -24% | 0.84 | +20.1% / 1.12 | +0.3% | +9.3% | +11.0% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 245 | 50 | +5.0% | -0.1% | 0.4% | -29% | +4.1% | +1.81% (1.07) | +3.31% (n=15) | +11.4% | -17% | 0.87 | +15.4% / 1.13 | -0.3% | +9.3% | +9.1% |
| EPS surprise>0%, reaction>=10%, max 5 days | 958 | 50 | +0.1% | -0.1% | 0.1% | -29% | +4.1% | -3.86% (-3.54) | -1.99% (n=135) | -0.6% | -32% | 0.01 | +3.7% / 0.38 | -13.8% | +9.3% | -1.7% |
| EPS surprise>0%, reaction>=10%, max 10 days | 955 | 54 | +0.8% | +1.0% | 0.6% | -51% | +4.1% | -2.94% (-2.72) | -1.06% (n=133) | +8.6% | -24% | 0.59 | +10.8% / 0.74 | +2.0% | +9.3% | +5.2% |
| EPS surprise>0%, reaction>=10%, max 20 days | 950 | 54 | +1.8% | +1.3% | 0.8% | -51% | +4.1% | -2.31% (-2.63) | +0.46% (n=133) | +9.6% | -24% | 0.59 | +12.2% / 0.73 | +2.4% | +9.3% | +8.2% |
| jump>=8%, trail 15% | 992 | 45 | +3.8% | -2.7% | 5.1% | -52% | +2.1% | -0.23% (-0.22) | -1.46% (n=114) | +12.9% | -48% | 0.55 | +22.0% / 0.79 | -14.3% | +16.9% | +6.6% |
| jump>=8%, trail 25% | 982 | 51 | +5.3% | +0.6% | 6.7% | -61% | +2.8% | +0.40% (0.34) | -1.36% (n=114) | +14.6% | -69% | 0.58 | +21.8% / 0.77 | -2.4% | +18.0% | +10.7% |
| jump>=15%, trail 15% | 537 | 42 | +4.4% | -5.1% | 6.7% | -52% | +2.1% | -0.81% (-0.58) | -4.65% (n=24) | +16.1% | -37% | 0.65 | +20.2% / 0.75 | +6.9% | +16.9% | +9.9% |
| jump>=15%, trail 25% | 532 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.51% (0.28) | -4.85% (n=24) | +13.0% | -58% | 0.53 | +18.7% / 0.67 | +2.4% | +18.0% | +5.1% |

### More risk? Live rule `EPS surprise>0%, reaction>=10%`, different sizing (owner's question 2026-12-08)

Same trades and costs; only slot size, number of slots and borrowing change. Random order = 20 runs where the day's rockets get slots in random order (how much is luck).

| sizing | trades | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR / DD | random order CAGR p10 / median / p90 | random worst DD | wiped out |
|---|---|---|---|---|---|---|---|---|---|
| 10 x 10% (now) | 398 | +19.5% | -41% | 0.84 | +23.0% / 0.98 | +9.7% / -35% | +17.1% / +19.6% / +21.1% | -45% | 0/20 |
| 5 x 20% | 212 | +27.1% | -41% | 0.99 | +31.8% / 1.14 | -7.9% / -47% | +17.4% / +22.0% / +26.5% | -50% | 0/20 |
| 3 x 33% | 128 | +25.8% | -52% | 0.87 | +30.5% / 1.00 | -5.4% / -52% | +14.1% / +18.3% / +22.2% | -66% | 0/20 |
| 10 x 15%, 1.5x borrowed (6%/yr) | 398 | +24.4% | -58% | 0.78 | +30.4% / 0.92 | +7.2% / -48% | +20.8% / +25.2% / +27.9% | -59% | 0/20 |
| 10 x 20%, 2x borrowed (6%/yr) | 398 | +25.2% | -72% | 0.71 | +33.9% / 0.85 | -2.0% / -60% | +21.6% / +26.7% / +30.4% | -74% | 0/20 |

### Lessons: what separated good and bad trades (live rule `EPS surprise>0%, reaction>=10%`, 936 trades)

Win rate 52%, winners avg +25.8%, losers avg -16.2%, avg hold 50.4 sessions. Exits: time 607 (+16.6%), trail 329 (-14.2%).

Confirmed = differs from the rest in the same direction in train+val and OOS, |t| >= 2 (train+val), >= 30 trades in each. Fixed before the run.

| feature | bucket | train+val n / avg / rest / t | OOS n / avg / rest / t | confirmed | filter on 5 x 20% |
|---|---|---|---|---|---|
| EPS surprise % | low (< 16.1) | 235 / +3.0% / +8.4% / -2.16 | 99 / +9.4% / -1.5% / 2.62 | ❌ | — |
| EPS surprise % | middle | 235 / +9.0% / +5.5% / 1.29 | 72 / +0.1% / +4.6% / -1.10 | ❌ | — |
| EPS surprise % | high (>= 46.8) | 236 / +7.9% / +6.0% / 0.76 | 59 / -3.5% / +5.5% / -2.11 | ❌ | — |
| 2-day reaction | low (< 0.131) | 235 / +3.5% / +8.2% / -2.09 | 63 / +4.8% / +2.6% / 0.47 | ❌ | — |
| 2-day reaction | middle | 235 / +6.5% / +6.7% / -0.10 | 84 / +1.0% / +4.4% / -0.88 | ❌ | — |
| 2-day reaction | high (>= 0.2) | 236 / +9.9% / +5.0% / 1.68 | 83 / +4.2% / +2.6% / 0.34 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | low (< 0.00331) | 235 / +3.7% / +8.1% / -1.92 | 75 / +3.0% / +3.3% / -0.08 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | middle | 235 / +8.2% / +5.9% / 0.92 | 55 / +1.6% / +3.7% / -0.49 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | high (>= 0.0342) | 236 / +8.0% / +6.0% / 0.74 | 100 / +4.2% / +2.4% / 0.42 | ❌ | — |
| overnight gap into the buy | low (< -0.00651) | 235 / +5.9% / +7.0% / -0.40 | 83 / +3.4% / +3.0% / 0.08 | ❌ | — |
| overnight gap into the buy | middle | 235 / +7.0% / +6.5% / 0.25 | 68 / +0.9% / +4.2% / -0.72 | ❌ | — |
| overnight gap into the buy | high (>= 0.00424) | 236 / +7.0% / +6.5% / 0.21 | 79 / +4.9% / +2.3% / 0.66 | ❌ | — |
| volume vs 20-day average | low (< 3.53) | 235 / +4.5% / +7.7% / -1.26 | 122 / +3.5% / +2.8% / 0.19 | ❌ | — |
| volume vs 20-day average | middle | 235 / +5.9% / +7.0% / -0.48 | 79 / +1.4% / +4.1% / -0.71 | ❌ | — |
| volume vs 20-day average | high (>= 5.6) | 236 / +9.5% / +5.2% / 1.48 | 29 / +6.5% / +2.7% / 0.43 | ❌ | — |
| 6-month return before the report | low (< -7) | 224 / +5.2% / +7.3% / -0.85 | 85 / +3.2% / +3.2% / 0.01 | ❌ | — |
| 6-month return before the report | middle | 223 / +7.9% / +6.1% / 0.74 | 62 / +3.9% / +2.9% / 0.19 | ❌ | — |
| 6-month return before the report | high (>= 25.1) | 224 / +7.1% / +6.5% / 0.23 | 83 / +2.6% / +3.5% / -0.21 | ❌ | — |
| 6-month relative strength percentile | low (< 0.57) | 224 / +6.5% / +6.8% / -0.12 | 82 / +2.7% / +3.4% / -0.17 | ❌ | — |
| 6-month relative strength percentile | middle | 224 / +4.8% / +7.5% / -1.21 | 72 / +3.2% / +3.2% / 0.00 | ❌ | — |
| 6-month relative strength percentile | high (>= 0.891) | 224 / +9.2% / +5.5% / 1.22 | 76 / +3.7% / +3.0% / 0.17 | ❌ | — |
| share price ($) | low (< 37.5) | 235 / +10.9% / +4.5% / 2.26 | 54 / -8.4% / +6.7% / -3.62 | ❌ | — |
| share price ($) | middle | 235 / +7.5% / +6.3% / 0.45 | 54 / +10.2% / +1.1% / 1.60 | ❌ | — |
| share price ($) | high (>= 99.5) | 236 / +1.6% / +9.2% / -3.47 | 122 / +5.2% / +0.9% / 1.07 | ❌ | — |
| market regime | SPY above its 200-day average | 518 / +7.6% / +4.2% / 1.20 | 213 / +1.5% / +23.9% / -2.19 | ❌ | — |
| market regime | SPY below its 200-day average | 157 / +3.7% / +7.5% / -1.20 | 17 / +23.9% / +1.5% / 2.19 | ❌ | — |

Pre-registered gates: excess vs random entries t >= 2 (train+val); portfolio beats SPY on train+val CAGR and Sharpe; positive excess among 2015 large caps; CAGR without the 3 best stocks >= SPY's; max drawdown >= -50%.

**Chosen: none — no rocket variant passed every gate**

| variant | passes | failed gates |
|---|---|---|
| EPS surprise>0%, reaction>=5% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| EPS surprise>0%, reaction>=10% | ❌ | beats_random_entries_same_stocks |
| EPS surprise>10%, reaction>=5% | ❌ | beats_random_entries_same_stocks, holds_in_2015_largecaps, without_top3_beats_spy |
| EPS surprise>10%, reaction>=10% | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | ❌ | beats_random_entries_same_stocks, holds_in_2015_largecaps, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | ❌ | beats_random_entries_same_stocks, without_top3_beats_spy |
| EPS surprise>0%, reaction>=10%, max 5 days | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| EPS surprise>0%, reaction>=10%, max 10 days | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| EPS surprise>0%, reaction>=10%, max 20 days | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, without_top3_beats_spy |
| jump>=8%, trail 15% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| jump>=8%, trail 25% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy, drawdown_tolerable |
| jump>=15%, trail 15% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| jump>=15%, trail 25% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy, drawdown_tolerable |

## Mean R by year (all universe, fixed exit)

| group | policy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| combined | all | +0.40 | -0.43 | +0.30 | +1.06 | +0.02 | -0.44 | +0.54 | +0.42 | +0.23 | -0.12 |
| combined | SPY>200d & stock>200d | +0.48 | -0.41 | +0.03 | +0.92 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.11 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.68 | -0.14 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.03 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.83 | +0.01 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.48 | +0.81 | +0.25 |
| combined | score>=70 & SPY>200d & stock>200d | +0.56 | +0.65 | +0.45 | +1.14 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.16 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.13 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.14 |
| baseline_random | all | +0.99 | +0.15 | +0.51 | +0.91 | +0.19 | -0.24 | +0.59 | +0.45 | +0.23 | +0.06 |
| baseline_random | SPY>200d & stock>200d | +1.10 | -0.03 | +0.39 | +0.96 | +0.21 | -0.78 | +0.33 | +0.43 | +0.21 | -0.04 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.20 | +0.25 | +0.31 | +1.32 | -0.25 | -0.64 | +0.48 | +0.53 | +0.39 | -0.19 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.95 | +0.34 | +0.50 | +1.22 | -0.24 | -0.57 | +0.56 | +0.61 | +0.49 | -0.09 |