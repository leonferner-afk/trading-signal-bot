# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-15, out-of-sample (OOS) from 2025-02-14. Setups invalidated at the next open (skipped): 1223.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +13.9%/yr, max DD -34%, Sharpe 0.78 · train+val Sharpe 0.81 · OOS +11.4%/yr, Sharpe 0.69

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 77.8 | 88% | 22 | +0.27 | +14.5% | -52% | 0.62 | 0.70 | +7.6% | 0.39 | — |
| random picks, trend filter | 65.8 | 80% | 21 | +0.28 | +8.1% | -54% | 0.44 | 0.71 | -11.7% | -0.43 | — |
| RS leaders, trend filter | 74.1 | 68% | 23 | +0.45 | +23.4% | -44% | 0.82 | 1.06 | -6.8% | 0.01 | 95% |
| RS leaders near 52w high | 65.8 | 76% | 22 | +0.37 | +19.5% | -47% | 0.74 | 0.95 | -3.0% | 0.09 | 97% |
| signals score>=70, trend | 47.1 | 61% | 20 | +0.24 | +7.8% | -35% | 0.47 | 0.66 | -3.5% | -0.08 | 15% |
| signals score>=70, trend, RS top 20% | 41.3 | 49% | 22 | +0.53 | +18.7% | -33% | 0.88 | 1.07 | +8.3% | 0.44 | 85% |
| signals, trend, RS top 20% | 76.7 | 78% | 22 | +0.68 | +35.1% | -48% | 1.04 | 1.22 | +15.5% | 0.55 | 100% |
| signals, trend, RS top 20%, near 52w high | 76.3 | 78% | 21 | +0.46 | +24.8% | -35% | 0.89 | 1.03 | +17.6% | 0.63 | 100% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +23.4% / 0.82 | +19.6% / 0.72 | +14.3% / 0.58 |
| RS leaders near 52w high | +19.5% / 0.74 | +16.1% / 0.64 | +10.3% / 0.47 |
| signals score>=70, trend | +7.8% / 0.47 | +4.9% / 0.34 | +1.1% / 0.15 |
| signals score>=70, trend, RS top 20% | +18.7% / 0.88 | +16.1% / 0.78 | +12.4% / 0.64 |
| signals, trend, RS top 20% | +35.1% / 1.04 | +30.0% / 0.93 | +22.3% / 0.75 |
| signals, trend, RS top 20%, near 52w high | +24.8% / 0.89 | +19.6% / 0.75 | +12.1% / 0.53 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +6.1% | -58% | 0.38 | -0.35 |
| random picks, trend filter | +12.1% | -41% | 0.67 | -0.11 |
| RS leaders, trend filter | +20.2% | -32% | 0.95 | 0.13 |
| RS leaders near 52w high | +12.8% | -33% | 0.63 | -0.08 |
| signals score>=70, trend | +11.8% | -28% | 0.75 | 0.12 |
| signals score>=70, trend, RS top 20% | +15.9% | -27% | 0.95 | 0.43 |
| signals, trend, RS top 20% | +16.3% | -36% | 0.79 | 0.57 |
| signals, trend, RS top 20%, near 52w high | +17.7% | -24% | 0.85 | 0.40 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6460 | 16 | +0.243 | -1.11 | 0.86 | -0.323 (-4.12) | 3.2% | 1384 | +0.070 |
| breakout | fixed | SPY>200d & stock>200d | 5100 | 16 | +0.180 | -1.12 | 0.04 | -0.232 (-3.33) | 2.9% | 1091 | +0.093 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2118 | 17 | +0.360 | -1.08 | 1.00 | -0.194 (-1.76) | 5.3% | 486 | +0.426 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1723 | 18 | +0.409 | -1.08 | 1.08 | -0.072 (-0.63) | 4.2% | 365 | +0.640 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 730 | 22 | +0.443 | -1.00 | 1.91 | +0.033 (0.22) | 5.8% | 122 | +0.460 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 444 | 23 | +0.567 | -0.98 | 2.33 | +0.080 (0.40) | 7.7% | 81 | +0.580 |
| momentum | fixed | all | 5364 | 21 | +0.222 | -1.04 | 1.36 | -0.301 (-4.21) | 3.5% | 1176 | +0.066 |
| momentum | fixed | SPY>200d & stock>200d | 4715 | 21 | +0.258 | -1.04 | 1.32 | -0.112 (-1.77) | 3.4% | 1037 | +0.117 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1918 | 22 | +0.351 | -1.03 | 1.79 | -0.105 (-1.29) | 6.1% | 440 | +0.293 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1579 | 22 | +0.356 | -1.04 | 1.73 | -0.022 (-0.26) | 4.4% | 348 | +0.276 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.268 (0.97) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.268 (0.77) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8165 | 18 | +0.237 | -1.08 | 1.18 | -0.307 (-4.72) | 3.3% | 1759 | +0.153 |
| combined | fixed | SPY>200d & stock>200d | 6702 | 18 | +0.195 | -1.08 | 0.40 | -0.189 (-3.23) | 3.0% | 1442 | +0.162 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2798 | 20 | +0.385 | -1.05 | 1.61 | -0.124 (-1.51) | 5.4% | 639 | +0.535 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2300 | 20 | +0.395 | -1.05 | 1.66 | -0.016 (-0.20) | 4.2% | 488 | +0.642 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 808 | 22 | +0.461 | -0.98 | 1.69 | +0.011 (0.08) | 6.4% | 146 | +0.449 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 491 | 23 | +0.573 | -0.96 | 2.04 | +0.024 (0.13) | 8.6% | 96 | +0.581 |
| baseline_random | fixed | all | 17971 | 24 | +0.297 | -1.02 | 4.50 | — (—) | 4.9% | 4073 | +0.258 |
| baseline_random | fixed | SPY>200d & stock>200d | 11249 | 22 | +0.266 | -1.05 | 2.62 | — (—) | 3.6% | 2462 | +0.180 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4610 | 22 | +0.288 | -1.04 | 2.88 | — (—) | 5.9% | 1102 | +0.206 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3132 | 22 | +0.351 | -1.06 | 2.27 | — (—) | 3.9% | 686 | +0.268 |
| breakout | wide | all | 5201 | 33 | +0.274 | -0.96 | 2.82 | -0.143 (-2.70) | 5.5% | 1100 | +0.299 |
| breakout | wide | SPY>200d & stock>200d | 4160 | 32 | +0.281 | -0.97 | 1.91 | -0.065 (-1.23) | 5.0% | 872 | +0.320 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1766 | 34 | +0.416 | -0.93 | 2.28 | -0.085 (-1.23) | 9.0% | 406 | +0.388 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1466 | 35 | +0.462 | -0.93 | 2.81 | +0.063 (0.96) | 7.4% | 311 | +0.390 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 702 | 33 | +0.380 | -0.91 | 2.26 | +0.009 (0.08) | 9.0% | 119 | +0.296 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 422 | 33 | +0.472 | -0.89 | 2.69 | +0.049 (0.32) | 11.6% | 80 | +0.342 |
| momentum | wide | all | 4446 | 32 | +0.238 | -0.98 | 2.31 | -0.170 (-2.98) | 4.7% | 952 | +0.168 |
| momentum | wide | SPY>200d & stock>200d | 3926 | 32 | +0.280 | -0.98 | 2.40 | -0.038 (-0.70) | 4.6% | 845 | +0.205 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1611 | 32 | +0.336 | -0.96 | 2.12 | -0.119 (-1.77) | 7.8% | 367 | +0.287 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1357 | 32 | +0.317 | -0.97 | 1.92 | -0.041 (-0.63) | 5.6% | 294 | +0.297 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.268 | -0.90 | 1.01 | -0.045 (-0.25) | 14.4% | 35 | +0.579 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 31 | +0.450 | -0.87 | 1.28 | -0.033 (-0.14) | 19.8% | 24 | +0.706 |
| combined | wide | all | 6206 | 33 | +0.255 | -0.97 | 2.68 | -0.161 (-3.23) | 5.1% | 1316 | +0.254 |
| combined | wide | SPY>200d & stock>200d | 5157 | 32 | +0.275 | -0.98 | 1.95 | -0.067 (-1.43) | 4.8% | 1099 | +0.265 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2235 | 33 | +0.358 | -0.95 | 2.12 | -0.117 (-1.88) | 8.2% | 517 | +0.359 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1868 | 33 | +0.375 | -0.95 | 2.46 | +0.011 (0.19) | 6.5% | 398 | +0.365 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 765 | 32 | +0.365 | -0.91 | 1.85 | -0.026 (-0.26) | 9.0% | 139 | +0.343 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 455 | 33 | +0.451 | -0.89 | 2.20 | -0.030 (-0.22) | 12.1% | 92 | +0.419 |
| baseline_random | wide | all | 12540 | 35 | +0.278 | -0.96 | 4.68 | — (—) | 6.1% | 2788 | +0.265 |
| baseline_random | wide | SPY>200d & stock>200d | 8183 | 33 | +0.260 | -0.98 | 3.07 | — (—) | 4.7% | 1790 | +0.198 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3463 | 32 | +0.290 | -0.98 | 3.32 | — (—) | 7.9% | 812 | +0.252 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2537 | 33 | +0.327 | -0.99 | 2.61 | — (—) | 5.2% | 554 | +0.297 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +13.9%/yr, max DD -34%, Sharpe 0.78 · train+val Sharpe 0.81 · OOS +11.4%/yr, Sharpe 0.69

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 47.0 | 88% | 25 | +0.28 | +5.1% | -19% | 0.40 | 0.52 | -2.5% | -0.06 | — |
| random picks, trend filter | 36.9 | 77% | 22 | +0.18 | +4.4% | -27% | 0.40 | 0.56 | -4.5% | -0.22 | — |
| RS leaders, trend filter | 43.2 | 75% | 21 | +0.11 | +4.0% | -30% | 0.30 | 0.30 | +4.4% | 0.31 | 50% |
| RS leaders near 52w high | 42.0 | 75% | 22 | +0.16 | +6.0% | -24% | 0.40 | 0.45 | +2.3% | 0.22 | 85% |
| signals score>=70, trend | 14.8 | 35% | 22 | +0.21 | +2.3% | -16% | 0.29 | 0.36 | +4.1% | 0.48 | 17% |
| signals score>=70, trend, RS top 20% | 10.9 | 24% | 21 | +0.26 | +1.7% | -19% | 0.25 | 0.34 | +2.9% | 0.44 | 10% |
| signals, trend, RS top 20% | 41.5 | 78% | 20 | +0.25 | +5.5% | -30% | 0.41 | 0.48 | +5.2% | 0.39 | 60% |
| signals, trend, RS top 20%, near 52w high | 42.6 | 78% | 20 | +0.23 | +5.7% | -33% | 0.43 | 0.55 | +3.0% | 0.26 | 78% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +4.0% / 0.30 | +0.9% / 0.14 | -3.7% / -0.10 |
| RS leaders near 52w high | +6.0% / 0.40 | +2.7% / 0.24 | -2.5% / -0.04 |
| signals score>=70, trend | +2.3% / 0.29 | +1.0% / 0.15 | -1.0% / -0.06 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.25 | +0.6% / 0.12 | -0.8% / -0.06 |
| signals, trend, RS top 20% | +5.5% / 0.41 | +2.2% / 0.21 | -2.6% / -0.08 |
| signals, trend, RS top 20%, near 52w high | +5.7% / 0.43 | +2.4% / 0.23 | -2.4% / -0.07 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +4.3% | -25% | 0.36 | 0.32 |
| random picks, trend filter | +5.8% | -25% | 0.50 | 0.21 |
| RS leaders, trend filter | +11.5% | -21% | 0.72 | 0.29 |
| RS leaders near 52w high | +7.9% | -19% | 0.54 | -0.01 |
| signals score>=70, trend | +2.3% | -16% | 0.31 | 0.82 |
| signals score>=70, trend, RS top 20% | +2.9% | -17% | 0.41 | 0.77 |
| signals, trend, RS top 20% | +6.0% | -21% | 0.45 | 0.30 |
| signals, trend, RS top 20%, near 52w high | +6.0% | -27% | 0.46 | 0.51 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2271 | 16 | +0.011 | -1.17 | -0.92 | -0.468 (-4.00) | 0.2% | 434 | -0.125 |
| breakout | fixed | SPY>200d & stock>200d | 1858 | 16 | -0.068 | -1.18 | -1.17 | -0.306 (-2.93) | 0.1% | 359 | -0.140 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 760 | 18 | +0.200 | -1.12 | 0.90 | -0.009 (-0.04) | 0.1% | 149 | +0.226 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 712 | 17 | +0.222 | -1.12 | 0.99 | +0.028 (0.13) | 0.1% | 144 | +0.273 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 156 | 21 | +0.165 | -1.02 | 0.79 | -0.052 (-0.18) | 0.0% | 25 | +0.568 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 20 | +0.169 | -1.01 | 0.75 | -0.135 (-0.40) | 0.0% | 14 | +0.599 |
| momentum | fixed | all | 2191 | 21 | +0.125 | -1.10 | 0.62 | -0.292 (-3.01) | 0.1% | 452 | +0.010 |
| momentum | fixed | SPY>200d & stock>200d | 1947 | 22 | +0.164 | -1.10 | 0.38 | -0.117 (-1.29) | 0.1% | 404 | +0.100 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 835 | 22 | +0.183 | -1.08 | -0.24 | -0.247 (-2.16) | 0.0% | 170 | +0.129 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 792 | 22 | +0.168 | -1.08 | -0.39 | -0.242 (-2.12) | 0.0% | 164 | +0.175 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.069 (-0.10) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | -0.068 (-0.06) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3098 | 19 | +0.059 | -1.12 | -0.37 | -0.388 (-4.07) | 0.2% | 605 | -0.054 |
| combined | fixed | SPY>200d & stock>200d | 2639 | 19 | +0.027 | -1.13 | -0.80 | -0.231 (-2.73) | 0.1% | 513 | -0.008 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1130 | 20 | +0.155 | -1.09 | -0.27 | -0.220 (-2.03) | 0.0% | 220 | +0.068 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1070 | 19 | +0.147 | -1.09 | -0.20 | -0.188 (-1.79) | 0.0% | 213 | +0.109 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 170 | 21 | +0.178 | -1.02 | 0.88 | -0.035 (-0.13) | 0.0% | 30 | +0.287 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 21 | +0.249 | -1.00 | 1.02 | -0.038 (-0.12) | 0.0% | 16 | +0.383 |
| baseline_random | fixed | all | 7333 | 25 | +0.254 | -1.06 | 3.84 | — (—) | 0.7% | 1408 | +0.361 |
| baseline_random | fixed | SPY>200d & stock>200d | 4760 | 23 | +0.204 | -1.08 | 2.18 | — (—) | 0.2% | 923 | +0.220 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1896 | 23 | +0.226 | -1.10 | 1.95 | — (—) | 0.2% | 395 | +0.093 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1680 | 24 | +0.245 | -1.10 | 1.85 | — (—) | 0.1% | 339 | +0.177 |
| breakout | wide | all | 1932 | 33 | +0.154 | -1.00 | 1.11 | -0.231 (-3.27) | 0.3% | 358 | +0.173 |
| breakout | wide | SPY>200d & stock>200d | 1583 | 32 | +0.172 | -1.01 | 1.12 | -0.086 (-1.24) | 0.2% | 297 | +0.195 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 671 | 33 | +0.231 | -0.98 | 0.87 | -0.090 (-1.02) | 0.0% | 127 | +0.236 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 633 | 33 | +0.237 | -0.97 | 1.03 | -0.050 (-0.53) | 0.0% | 122 | +0.291 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 156 | 33 | +0.192 | -0.91 | 0.79 | -0.120 (-0.60) | 0.0% | 25 | +0.596 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 32 | +0.309 | -0.92 | 1.16 | -0.048 (-0.21) | 0.0% | 14 | +0.843 |
| momentum | wide | all | 1850 | 32 | +0.165 | -1.02 | 1.54 | -0.192 (-2.65) | 0.1% | 371 | +0.121 |
| momentum | wide | SPY>200d & stock>200d | 1646 | 32 | +0.211 | -1.02 | 1.69 | -0.028 (-0.43) | 0.1% | 336 | +0.177 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 718 | 33 | +0.227 | -0.99 | 0.89 | -0.082 (-1.07) | 0.0% | 147 | +0.095 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 681 | 33 | +0.235 | -0.99 | 1.14 | -0.023 (-0.27) | 0.0% | 143 | +0.137 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 29 | -0.001 | -0.94 | 0.32 | +0.019 (0.05) | 0.0% | 5 | -0.461 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 38 | +0.704 | -0.50 | 0.90 | +0.088 (0.13) | 0.0% | 2 | -0.578 |
| combined | wide | all | 2440 | 32 | +0.152 | -1.01 | 1.28 | -0.220 (-3.33) | 0.3% | 458 | +0.165 |
| combined | wide | SPY>200d & stock>200d | 2090 | 32 | +0.169 | -1.02 | 1.22 | -0.078 (-1.35) | 0.1% | 400 | +0.180 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 916 | 33 | +0.224 | -0.99 | 0.87 | -0.071 (-1.01) | 0.0% | 177 | +0.134 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 869 | 33 | +0.228 | -0.99 | 1.01 | -0.022 (-0.31) | 0.0% | 172 | +0.177 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 169 | 33 | +0.193 | -0.91 | 0.98 | -0.088 (-0.47) | 0.0% | 30 | +0.419 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 109 | 32 | +0.346 | -0.91 | 1.28 | -0.037 (-0.16) | 0.0% | 16 | +0.666 |
| baseline_random | wide | all | 5245 | 36 | +0.259 | -0.97 | 4.53 | — (—) | 0.9% | 1007 | +0.339 |
| baseline_random | wide | SPY>200d & stock>200d | 3520 | 34 | +0.215 | -1.00 | 2.89 | — (—) | 0.2% | 691 | +0.232 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1499 | 34 | +0.235 | -1.01 | 2.22 | — (—) | 0.1% | 300 | +0.148 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1363 | 33 | +0.216 | -1.01 | 1.78 | — (—) | 0.1% | 266 | +0.171 |

## Momentum rotation — universe: all (from 2018-03-29, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +14.1% | -34% | 0.79 | 0.81 | +11.4% | 0.69 |
| equal-weight universe (no costs) | +25.4% | -42% | 0.98 | 1.04 | +17.6% | 0.75 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 43 | +24.2% | 112 | +25.9% | -81% | 0.68 | 0.64 | +42.3% | 0.84 | 60% | +25.0% / +23.7% | SE: +24.7%, Sharpe 0.66 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 14 | 92% | 36 | +22.6% | 81 | +32.9% | -67% | 0.77 | 0.89 | +0.1% | 0.34 | 90% | +31.7% / +29.8% | SE: +25.6%, Sharpe 0.68 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 22 | 80% | 38 | +5.8% | 46 | +9.8% | -74% | 0.44 | 0.65 | -27.7% | -0.24 | 15% | +8.1% / +5.4% | MARA: +6.2%, Sharpe 0.37 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 80% | 35 | +4.0% | 38 | +8.1% | -71% | 0.41 | 0.56 | -20.1% | -0.08 | 10% | +6.1% / +3.2% | CELH: +13.8%, Sharpe 0.50 |
| top5, in RS>=0.8, out RS<0.7 | 13 | 93% | 44 | +13.1% | 93 | +21.2% | -76% | 0.62 | 0.54 | +42.6% | 0.84 | 40% | +20.1% / +18.5% | SMCI: +17.7%, Sharpe 0.57 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 35 | +10.6% | 65 | +20.3% | -77% | 0.60 | 0.51 | +47.8% | 0.91 | 45% | +18.8% / +16.6% | VKTX: +12.7%, Sharpe 0.50 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 79% | 38 | +2.9% | 43 | +3.7% | -79% | 0.34 | 0.41 | -11.0% | 0.11 | 5% | +1.9% / -0.8% | TSLA: +9.8%, Sharpe 0.45 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 79% | 34 | +3.2% | 36 | +4.5% | -73% | 0.34 | 0.43 | -12.5% | 0.07 | 10% | +2.5% / -0.6% | CELH: +3.4%, Sharpe 0.32 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 40 | +21.5% | 105 | +28.8% | -69% | 0.75 | 0.87 | +4.4% | 0.39 | 55% | +27.9% / +26.6% | SE: +27.8%, Sharpe 0.73 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 35 | +15.2% | 74 | +26.5% | -62% | 0.70 | 0.85 | -2.4% | 0.31 | 50% | +25.2% / +23.3% | SE: +22.0%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 40 | +8.7% | 50 | +25.5% | -58% | 0.70 | 0.88 | -7.7% | 0.16 | 80% | +23.7% / +21.1% | APP: +18.8%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 38 | 79% | 36 | +7.0% | 42 | +23.1% | -67% | 0.67 | 0.82 | -5.3% | 0.20 | 70% | +21.2% / +18.3% | NIO: +24.2%, Sharpe 0.68 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 50 | +21.5% | 95 | +27.7% | -58% | 0.73 | 0.75 | +23.6% | 0.65 | 45% | +26.6% / +24.9% | MARA: +28.9%, Sharpe 0.74 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 34 | +16.1% | 64 | +25.6% | -72% | 0.68 | 0.69 | +24.8% | 0.66 | 60% | +24.1% / +21.9% | MARA: +18.9%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 35 | 79% | 41 | +7.3% | 47 | +17.7% | -55% | 0.57 | 0.70 | -7.0% | 0.15 | 30% | +15.8% / +13.1% | MARA: +18.3%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 42 | 79% | 35 | +9.6% | 38 | +24.9% | -64% | 0.67 | 0.78 | -1.3% | 0.26 | 85% | +22.7% / +19.3% | MARA: +21.2%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 33 | +20.5% | 96 | +28.3% | -64% | 0.75 | 0.83 | +20.9% | 0.62 | 85% | +27.3% / +25.9% | SE: +22.0%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 96% | 44 | +50.5% | 152 | +39.9% | -63% | 0.88 | 0.90 | +45.4% | 0.88 | 90% | +36.5% / +35.4% | ENPH: +38.2%, Sharpe 0.89 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 50 | +27.2% | 128 | +34.8% | -47% | 0.92 | 1.08 | +18.5% | 0.58 | 100% | +34.0% / +32.7% | RKLB: +33.2%, Sharpe 0.90 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 42 | +31.9% | 110 | +42.4% | -66% | 0.88 | 0.97 | +16.1% | 0.55 | 100% | +41.0% / +39.6% | GME: +40.3%, Sharpe 0.91 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 17 | 93% | 42 | +26.8% | 107 | +32.8% | -62% | 0.79 | 0.88 | +15.9% | 0.56 | 80% | +31.3% / +29.8% | SE: +30.6%, Sharpe 0.76 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +43.9% | -60% | 0.94 | 1.13 | -1.9% | 0.24 | 100% | +40.0% / +34.3% | MARA: +33.3%, Sharpe 0.82 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 59 | 87% | 37 | +10.2% | 30 | +29.2% | -59% | 0.76 | 0.94 | -4.0% | 0.20 | 85% | +25.6% / +20.5% | MARA: +30.5%, Sharpe 0.79 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-29, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +14.1% | -34% | 0.79 | 0.81 | +11.4% | 0.69 |
| equal-weight universe (no costs) | +14.5% | -37% | 0.83 | 0.80 | +14.4% | 1.02 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 51 | +9.6% | 115 | +16.5% | -36% | 0.72 | 0.73 | +19.2% | 0.73 | 100% | +15.7% / +14.4% | DVN: +13.1%, Sharpe 0.62 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 53 | +9.5% | 111 | +16.8% | -36% | 0.74 | 0.75 | +19.0% | 0.72 | 100% | +15.9% / +14.6% | DVN: +13.6%, Sharpe 0.64 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 50 | +3.2% | 48 | +11.7% | -26% | 0.61 | 0.75 | +2.6% | 0.23 | 95% | +9.9% / +7.2% | AVGO: +11.8%, Sharpe 0.64 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 50 | +3.2% | 48 | +11.8% | -26% | 0.62 | 0.75 | +2.7% | 0.23 | 95% | +10.0% / +7.3% | AVGO: +11.8%, Sharpe 0.64 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +5.3% | 84 | +12.2% | -36% | 0.57 | 0.64 | +7.6% | 0.39 | 100% | +11.0% / +9.3% | INTC: +10.5%, Sharpe 0.54 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 94% | 48 | +5.8% | 82 | +14.3% | -33% | 0.64 | 0.73 | +7.3% | 0.38 | 100% | +13.1% / +11.3% | INTC: +12.9%, Sharpe 0.62 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 47 | +2.6% | 43 | +10.0% | -29% | 0.55 | 0.73 | -2.4% | 0.05 | 90% | +8.0% / +5.1% | AVGO: +8.9%, Sharpe 0.51 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 47 | +2.5% | 42 | +10.0% | -29% | 0.54 | 0.73 | -2.6% | 0.04 | 95% | +7.9% / +5.0% | AVGO: +8.9%, Sharpe 0.51 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 48 | +8.6% | 110 | +15.8% | -29% | 0.76 | 0.78 | +15.8% | 0.72 | 100% | +14.9% / +13.6% | DVN: +13.5%, Sharpe 0.68 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 18 | 93% | 48 | +7.4% | 104 | +14.6% | -29% | 0.72 | 0.73 | +15.2% | 0.70 | 95% | +13.7% / +12.3% | DVN: +12.0%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 79% | 47 | +2.8% | 50 | +9.2% | -28% | 0.56 | 0.65 | +3.2% | 0.26 | 75% | +7.5% / +5.0% | DVN: +8.8%, Sharpe 0.55 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 32 | 79% | 46 | +2.8% | 50 | +9.2% | -28% | 0.56 | 0.66 | +3.1% | 0.25 | 80% | +7.5% / +5.0% | DVN: +8.8%, Sharpe 0.55 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.9% | 82 | +13.1% | -26% | 0.67 | 0.74 | +7.9% | 0.44 | 100% | +11.9% / +10.1% | INTC: +11.8%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.9% | 80 | +12.8% | -30% | 0.66 | 0.73 | +7.3% | 0.42 | 100% | +11.6% / +9.7% | AVGO: +10.4%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 37 | 80% | 50 | +2.3% | 44 | +9.1% | -29% | 0.56 | 0.68 | +1.2% | 0.16 | 100% | +7.2% / +4.4% | AVGO: +8.5%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 37 | 80% | 50 | +2.3% | 44 | +9.1% | -29% | 0.56 | 0.68 | +1.1% | 0.15 | 100% | +7.1% / +4.3% | AVGO: +8.5%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 20 | 89% | 33 | +3.2% | 90 | +5.3% | -40% | 0.35 | 0.51 | -7.0% | -0.24 | 15% | +4.4% / +3.0% | GE: +3.7%, Sharpe 0.28 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 94% | 51 | +10.6% | 146 | +13.1% | -26% | 0.64 | 0.73 | +6.3% | 0.37 | 95% | +14.0% / +12.9% | DVN: +12.9%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 59 | +7.4% | 115 | +13.6% | -23% | 0.79 | 0.84 | +8.7% | 0.59 | 100% | +12.7% / +11.5% | GE: +10.9%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 46 | +7.0% | 105 | +12.3% | -30% | 0.64 | 0.63 | +14.0% | 0.65 | 85% | +11.4% / +10.0% | DVN: +10.5%, Sharpe 0.57 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 46 | +7.6% | 105 | +14.2% | -28% | 0.70 | 0.70 | +15.8% | 0.71 | 100% | +13.2% / +11.9% | DVN: +12.0%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 37 | +0.9% | 28 | +6.4% | -25% | 0.43 | 0.64 | -7.2% | -0.29 | 35% | +3.4% / -1.1% | DVN: +5.1%, Sharpe 0.37 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 33 | 90% | 46 | +2.8% | 54 | +10.5% | -23% | 0.62 | 0.73 | +1.9% | 0.19 | 95% | +8.7% / +6.1% | AVGO: +10.0%, Sharpe 0.60 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.75 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.75 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.75 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.78 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.65 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.74 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.51 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.84 | without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.63 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.70 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.64 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -4% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +8% |
| equal-weight group | -4% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +15% |
| top5, in RS>=0.8, out RS<0.5 | +6% | +14% | +12% | +22% | +0% | +11% | +37% | +15% | +33% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | +6% | +14% | +12% | +22% | -0% | +14% | +36% | +14% | +33% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +10% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +10% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | +4% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +28% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | +4% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +28% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +11% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +11% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -0% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +17% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -0% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +14% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +10% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -0% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +10% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | +2% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +17% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | +2% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +17% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +11% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +9% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +11% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +9% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -8% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | -2% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +14% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +10% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +4% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | +2% | +7% | +4% | +29% | -0% | +19% | +17% | +10% | +22% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -2% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +19% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | +2% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -11% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | +5% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | -1% |

## Rockets (from 2017-01-11, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.2%/yr, max DD -34%, Sharpe 0.82 · train+val +14.9%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1922 | 53 | +4.3% | +1.6% | 4.3% | -51% | +4.1% | -0.50% (-0.79) | -0.28% (n=568) | +6.2% | -41% | 0.38 | +12.4% / 0.65 | -22.3% | +24.7% | +6.2% |
| EPS surprise>0%, reaction>=10% | 937 | 53 | +5.8% | +1.5% | 6.1% | -51% | +4.1% | +0.85% (0.85) | +1.43% (n=132) | +19.6% | -40% | 0.85 | +23.4% / 0.99 | -4.8% | +24.7% | +20.7% |
| EPS surprise>10%, reaction>=5% | 1281 | 53 | +4.7% | +1.6% | 5.1% | -51% | +4.1% | +0.19% (0.24) | -0.47% (n=273) | +11.7% | -44% | 0.58 | +21.0% / 0.93 | -17.8% | +24.7% | +10.1% |
| EPS surprise>10%, reaction>=10% | 727 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.46% (1.23) | +1.63% (n=74) | +14.9% | -45% | 0.67 | +26.1% / 1.04 | -22.4% | +24.7% | +13.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 236 | 58 | +9.1% | +3.9% | 7.2% | -34% | +4.1% | +3.80% (1.83) | +3.42% (n=15) | +19.0% | -25% | 0.96 | +25.9% / 1.26 | -3.9% | +24.7% | +12.8% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 167 | 59 | +9.4% | +4.5% | 8.4% | -33% | +4.1% | +1.70% (0.72) | —% (n=4) | +15.3% | -21% | 0.92 | +19.4% / 1.16 | +2.5% | +24.7% | +10.7% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 239 | 43 | +3.4% | -3.3% | 3.4% | -21% | +4.1% | -1.95% (-1.20) | +1.40% (n=15) | +7.4% | -20% | 0.66 | +11.0% / 0.93 | -5.1% | +24.7% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 239 | 51 | +6.8% | +0.0% | 4.6% | -28% | +4.1% | +2.52% (1.30) | +2.76% (n=15) | +14.8% | -17% | 0.93 | +19.4% / 1.16 | -0.8% | +24.7% | +10.2% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 236 | 60 | +6.8% | +5.6% | 0.4% | -34% | +4.1% | +2.47% (1.40) | +3.85% (n=15) | +14.6% | -22% | 0.91 | +19.7% / 1.19 | -0.6% | +24.7% | +12.2% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 236 | 58 | +7.3% | +3.9% | 10.2% | -34% | +4.1% | +2.55% (1.36) | +5.20% (n=15) | +15.6% | -25% | 0.89 | +20.9% / 1.15 | -2.1% | +24.7% | +12.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 239 | 51 | +5.5% | +0.0% | 0.4% | -28% | +4.1% | +1.54% (0.91) | +3.09% (n=15) | +12.0% | -17% | 0.91 | +15.8% / 1.15 | -0.2% | +24.7% | +9.7% |
| EPS surprise>0%, reaction>=10%, max 5 days | 957 | 50 | +0.2% | -0.1% | 0.1% | -29% | +4.1% | -3.87% (-3.51) | -2.04% (n=134) | -0.5% | -32% | 0.02 | +4.2% / 0.43 | -18.5% | +24.7% | -1.5% |
| EPS surprise>0%, reaction>=10%, max 10 days | 954 | 54 | +0.7% | +1.1% | 0.6% | -51% | +4.1% | -3.00% (-2.76) | -1.03% (n=134) | +7.2% | -28% | 0.50 | +9.5% / 0.67 | -3.0% | +24.7% | +4.0% |
| EPS surprise>0%, reaction>=10%, max 20 days | 950 | 54 | +1.7% | +1.2% | 0.8% | -51% | +4.1% | -2.38% (-2.70) | +0.47% (n=134) | +8.8% | -24% | 0.55 | +12.1% / 0.71 | -6.1% | +24.7% | +7.4% |
| jump>=8%, trail 15% | 989 | 45 | +3.8% | -2.7% | 5.2% | -52% | +2.1% | -0.28% (-0.26) | -1.34% (n=114) | +13.2% | -48% | 0.56 | +22.6% / 0.81 | -15.3% | +23.7% | +6.9% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.32% (0.27) | -1.24% (n=114) | +14.8% | -69% | 0.59 | +22.6% / 0.79 | -4.4% | +18.2% | +10.9% |
| jump>=15%, trail 15% | 534 | 42 | +4.5% | -4.9% | 6.7% | -52% | +2.1% | -0.90% (-0.63) | -4.41% (n=24) | +16.6% | -37% | 0.66 | +20.1% / 0.75 | +5.9% | +23.7% | +10.3% |
| jump>=15%, trail 25% | 531 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.49% (0.27) | -4.68% (n=24) | +13.4% | -58% | 0.54 | +18.7% / 0.67 | +0.3% | +18.2% | +5.4% |

### More risk? Live rule `EPS surprise>0%, reaction>=10%`, different sizing (owner's question 2026-12-08)

Same trades and costs; only slot size, number of slots and borrowing change. Random order = 20 runs where the day's rockets get slots in random order (how much is luck).

| sizing | trades | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR / DD | random order CAGR p10 / median / p90 | random worst DD | wiped out |
|---|---|---|---|---|---|---|---|---|---|
| 10 x 10% (now) | 399 | +19.6% | -40% | 0.85 | +23.4% / 0.99 | -4.8% / -35% | +17.5% / +19.6% / +21.6% | -44% | 0/20 |
| 5 x 20% | 212 | +27.5% | -41% | 1.00 | +32.8% / 1.17 | -10.3% / -47% | +16.8% / +23.4% / +30.1% | -49% | 0/20 |
| 3 x 33% | 128 | +25.7% | -52% | 0.86 | +30.5% / 0.99 | -9.0% / -46% | +15.4% / +18.9% / +24.8% | -62% | 0/20 |
| 10 x 15%, 1.5x borrowed (6%/yr) | 399 | +24.6% | -57% | 0.78 | +30.7% / 0.93 | -12.2% / -48% | +22.1% / +23.6% / +27.9% | -61% | 0/20 |
| 10 x 20%, 2x borrowed (6%/yr) | 399 | +24.8% | -71% | 0.70 | +34.6% / 0.87 | -24.1% / -60% | +21.1% / +24.9% / +27.9% | -74% | 0/20 |

### Lessons: what separated good and bad trades (live rule `EPS surprise>0%, reaction>=10%`, 937 trades)

Win rate 53%, winners avg +25.6%, losers avg -16.2%, avg hold 50.4 sessions. Exits: time 607 (+16.7%), trail 330 (-14.3%).

Confirmed = differs from the rest in the same direction in train+val and OOS, |t| >= 2 (train+val), >= 30 trades in each. Fixed before the run.

| feature | bucket | train+val n / avg / rest / t | OOS n / avg / rest / t | confirmed | filter on 5 x 20% |
|---|---|---|---|---|---|
| EPS surprise % | low (< 16.2) | 235 / +2.9% / +8.7% / -2.35 | 99 / +9.2% / -1.8% / 2.65 | ❌ | — |
| EPS surprise % | middle | 235 / +9.1% / +5.6% / 1.28 | 77 / -1.0% / +4.8% / -1.48 | ❌ | — |
| EPS surprise % | high (>= 46) | 235 / +8.3% / +6.0% / 0.96 | 56 / -2.9% / +4.8% / -1.76 | ❌ | — |
| 2-day reaction | low (< 0.131) | 235 / +4.0% / +8.1% / -1.86 | 63 / +4.6% / +2.3% / 0.50 | ❌ | — |
| 2-day reaction | middle | 235 / +6.6% / +6.8% / -0.11 | 84 / +0.5% / +4.3% / -0.98 | ❌ | — |
| 2-day reaction | high (>= 0.198) | 235 / +9.7% / +5.3% / 1.52 | 85 / +4.0% / +2.2% / 0.40 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | low (< 0.00407) | 235 / +4.8% / +7.7% / -1.22 | 78 / +2.6% / +3.1% / -0.14 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | middle | 235 / +7.1% / +6.6% / 0.20 | 55 / +5.3% / +2.1% / 0.58 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | high (>= 0.0346) | 235 / +8.3% / +6.0% / 0.86 | 99 / +1.8% / +3.7% / -0.45 | ❌ | — |
| overnight gap into the buy | low (< -0.00663) | 235 / +5.0% / +7.6% / -0.98 | 81 / +3.7% / +2.5% / 0.29 | ❌ | — |
| overnight gap into the buy | middle | 235 / +7.9% / +6.2% / 0.73 | 71 / +0.2% / +4.1% / -0.86 | ❌ | — |
| overnight gap into the buy | high (>= 0.00416) | 235 / +7.4% / +6.5% / 0.35 | 80 / +4.4% / +2.1% / 0.57 | ❌ | — |
| volume vs 20-day average | low (< 3.53) | 235 / +4.1% / +8.1% / -1.61 | 122 / +2.5% / +3.4% / -0.23 | ❌ | — |
| volume vs 20-day average | middle | 235 / +6.3% / +7.0% / -0.32 | 82 / +2.1% / +3.4% / -0.33 | ❌ | — |
| volume vs 20-day average | high (>= 5.61) | 235 / +9.9% / +5.2% / 1.65 | 28 / +7.3% / +2.3% / 0.55 | ❌ | — |
| 6-month return before the report | low (< -8.16) | 223 / +5.2% / +7.5% / -0.94 | 82 / +2.5% / +3.1% / -0.15 | ❌ | — |
| 6-month return before the report | middle | 223 / +8.0% / +6.2% / 0.74 | 66 / +4.8% / +2.2% / 0.52 | ❌ | — |
| 6-month return before the report | high (>= 24.1) | 223 / +7.5% / +6.4% / 0.37 | 84 / +1.8% / +3.5% / -0.40 | ❌ | — |
| 6-month relative strength percentile | low (< 0.562) | 223 / +6.4% / +6.9% / -0.23 | 82 / +2.6% / +3.1% / -0.12 | ❌ | — |
| 6-month relative strength percentile | middle | 223 / +5.3% / +7.4% / -0.94 | 74 / +2.8% / +3.0% / -0.05 | ❌ | — |
| 6-month relative strength percentile | high (>= 0.889) | 224 / +9.2% / +5.7% / 1.16 | 76 / +3.4% / +2.7% / 0.17 | ❌ | — |
| share price ($) | low (< 37.1) | 235 / +10.7% / +4.8% / 2.09 | 53 / -8.2% / +6.2% / -3.41 | ❌ | — |
| share price ($) | middle | 235 / +7.6% / +6.3% / 0.50 | 55 / +8.7% / +1.1% / 1.34 | ❌ | — |
| share price ($) | high (>= 98.4) | 235 / +2.0% / +9.2% / -3.32 | 124 / +5.1% / +0.4% / 1.14 | ❌ | — |
| market regime | SPY above its 200-day average | 514 / +7.7% / +4.3% / 1.21 | 215 / +1.2% / +23.9% / -2.22 | ❌ | — |
| market regime | SPY below its 200-day average | 161 / +3.9% / +7.6% / -1.18 | 17 / +23.9% / +1.2% / 2.22 | ❌ | — |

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
| combined | all | +0.30 | -0.43 | +0.34 | +1.09 | +0.03 | -0.44 | +0.54 | +0.42 | +0.23 | -0.14 |
| combined | SPY>200d & stock>200d | +0.38 | -0.41 | +0.08 | +0.92 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.12 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.57 | -0.15 | +0.42 | +1.45 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.00 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.69 | +0.01 | +0.54 | +1.34 | -0.52 | -0.07 | +0.39 | +0.47 | +0.81 | +0.21 |
| combined | score>=70 & SPY>200d & stock>200d | +0.56 | +0.65 | +0.45 | +1.15 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.16 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.13 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.14 |
| baseline_random | all | +0.87 | +0.03 | +0.60 | +0.81 | +0.14 | -0.29 | +0.55 | +0.45 | +0.33 | +0.09 |
| baseline_random | SPY>200d & stock>200d | +0.96 | -0.28 | +0.43 | +1.09 | +0.13 | -0.78 | +0.30 | +0.40 | +0.20 | -0.01 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.08 | +0.02 | +0.53 | +1.37 | -0.28 | -0.80 | +0.47 | +0.51 | +0.37 | -0.12 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.81 | +0.18 | +0.64 | +1.20 | -0.27 | -0.73 | +0.55 | +0.61 | +0.58 | -0.18 |