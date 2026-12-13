# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-08, out-of-sample (OOS) from 2025-02-07. Setups invalidated at the next open (skipped): 1223.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +13.4%/yr, max DD -34%, Sharpe 0.76 · train+val Sharpe 0.8 · OOS +10.3%/yr, Sharpe 0.64

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 73.9 | 87% | 21 | +0.20 | +8.6% | -56% | 0.42 | 0.71 | -3.4% | 0.07 | — |
| random picks, trend filter | 70.6 | 79% | 18 | +0.10 | -2.6% | -64% | 0.02 | 0.19 | -11.9% | -0.29 | — |
| RS leaders, trend filter | 74.2 | 68% | 23 | +0.44 | +23.1% | -44% | 0.81 | 1.03 | -8.6% | -0.05 | 100% |
| RS leaders near 52w high | 65.5 | 76% | 23 | +0.41 | +20.4% | -47% | 0.77 | 0.93 | -1.3% | 0.15 | 100% |
| signals score>=70, trend | 47.4 | 61% | 20 | +0.23 | +7.7% | -35% | 0.46 | 0.65 | -6.5% | -0.19 | 10% |
| signals score>=70, trend, RS top 20% | 41.5 | 49% | 22 | +0.52 | +18.6% | -33% | 0.88 | 1.03 | +6.5% | 0.39 | 90% |
| signals, trend, RS top 20% | 76.7 | 78% | 22 | +0.69 | +36.4% | -48% | 1.06 | 1.23 | +12.1% | 0.47 | 100% |
| signals, trend, RS top 20%, near 52w high | 74.1 | 79% | 22 | +0.51 | +27.2% | -34% | 0.96 | 1.13 | +12.8% | 0.53 | 100% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +23.1% / 0.81 | +19.4% / 0.71 | +14.1% / 0.57 |
| RS leaders near 52w high | +20.4% / 0.77 | +17.0% / 0.67 | +11.2% / 0.50 |
| signals score>=70, trend | +7.7% / 0.46 | +4.8% / 0.33 | +0.9% / 0.15 |
| signals score>=70, trend, RS top 20% | +18.6% / 0.88 | +16.0% / 0.78 | +12.2% / 0.63 |
| signals, trend, RS top 20% | +36.4% / 1.06 | +30.9% / 0.94 | +23.2% / 0.77 |
| signals, trend, RS top 20%, near 52w high | +27.2% / 0.96 | +22.1% / 0.82 | +14.8% / 0.61 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +20.5% | -45% | 0.99 | 1.24 |
| random picks, trend filter | +8.7% | -44% | 0.52 | -0.36 |
| RS leaders, trend filter | +20.6% | -32% | 0.96 | -0.10 |
| RS leaders near 52w high | +14.0% | -33% | 0.68 | 0.02 |
| signals score>=70, trend | +12.1% | -28% | 0.76 | 0.12 |
| signals score>=70, trend, RS top 20% | +16.0% | -27% | 0.96 | 0.40 |
| signals, trend, RS top 20% | +18.6% | -36% | 0.87 | 0.59 |
| signals, trend, RS top 20%, near 52w high | +18.1% | -26% | 0.86 | 0.46 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6459 | 16 | +0.241 | -1.11 | 0.83 | -0.319 (-4.05) | 3.2% | 1403 | +0.057 |
| breakout | fixed | SPY>200d & stock>200d | 5105 | 16 | +0.179 | -1.12 | 0.01 | -0.236 (-3.37) | 2.9% | 1109 | +0.076 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2121 | 17 | +0.358 | -1.08 | 0.96 | -0.204 (-1.89) | 5.3% | 494 | +0.407 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1726 | 18 | +0.398 | -1.08 | 1.00 | -0.093 (-0.82) | 4.2% | 372 | +0.619 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 733 | 22 | +0.438 | -1.00 | 1.94 | +0.035 (0.23) | 5.7% | 128 | +0.391 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 446 | 23 | +0.562 | -0.98 | 2.37 | +0.085 (0.43) | 7.6% | 86 | +0.495 |
| momentum | fixed | all | 5368 | 21 | +0.225 | -1.04 | 1.40 | -0.290 (-4.06) | 3.5% | 1181 | +0.069 |
| momentum | fixed | SPY>200d & stock>200d | 4720 | 21 | +0.262 | -1.04 | 1.45 | -0.102 (-1.62) | 3.4% | 1046 | +0.119 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1918 | 22 | +0.348 | -1.02 | 1.82 | -0.105 (-1.29) | 6.1% | 443 | +0.285 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1579 | 22 | +0.353 | -1.04 | 1.73 | -0.028 (-0.32) | 4.4% | 351 | +0.266 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.272 (0.99) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.287 (0.82) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8163 | 19 | +0.239 | -1.07 | 1.19 | -0.297 (-4.55) | 3.3% | 1775 | +0.149 |
| combined | fixed | SPY>200d & stock>200d | 6705 | 19 | +0.197 | -1.08 | 0.45 | -0.186 (-3.15) | 3.0% | 1458 | +0.154 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2797 | 20 | +0.384 | -1.04 | 1.61 | -0.129 (-1.58) | 5.4% | 647 | +0.518 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2299 | 20 | +0.392 | -1.05 | 1.62 | -0.028 (-0.35) | 4.2% | 495 | +0.624 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 811 | 22 | +0.456 | -0.98 | 1.72 | +0.013 (0.10) | 6.4% | 152 | +0.391 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 493 | 23 | +0.569 | -0.96 | 2.08 | +0.029 (0.16) | 8.5% | 101 | +0.508 |
| baseline_random | fixed | all | 17914 | 24 | +0.299 | -1.03 | 4.41 | — (—) | 4.9% | 4056 | +0.234 |
| baseline_random | fixed | SPY>200d & stock>200d | 11229 | 23 | +0.275 | -1.05 | 2.63 | — (—) | 3.5% | 2488 | +0.166 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4602 | 22 | +0.295 | -1.04 | 2.92 | — (—) | 5.9% | 1115 | +0.194 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3124 | 23 | +0.363 | -1.06 | 2.35 | — (—) | 3.9% | 691 | +0.264 |
| breakout | wide | all | 5200 | 33 | +0.274 | -0.95 | 2.79 | -0.139 (-2.63) | 5.5% | 1114 | +0.280 |
| breakout | wide | SPY>200d & stock>200d | 4163 | 32 | +0.283 | -0.97 | 1.88 | -0.063 (-1.19) | 5.0% | 884 | +0.305 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1770 | 34 | +0.414 | -0.93 | 2.21 | -0.090 (-1.29) | 9.0% | 412 | +0.360 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1470 | 35 | +0.457 | -0.93 | 2.71 | +0.050 (0.76) | 7.3% | 316 | +0.363 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 704 | 33 | +0.385 | -0.91 | 2.29 | +0.016 (0.15) | 8.9% | 124 | +0.267 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 423 | 34 | +0.484 | -0.89 | 2.75 | +0.062 (0.41) | 11.6% | 84 | +0.292 |
| momentum | wide | all | 4450 | 32 | +0.239 | -0.98 | 2.32 | -0.164 (-2.86) | 4.7% | 957 | +0.165 |
| momentum | wide | SPY>200d & stock>200d | 3930 | 32 | +0.281 | -0.98 | 2.43 | -0.033 (-0.60) | 4.6% | 853 | +0.200 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1611 | 32 | +0.332 | -0.96 | 2.09 | -0.118 (-1.76) | 7.8% | 370 | +0.270 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1357 | 32 | +0.313 | -0.97 | 1.88 | -0.047 (-0.74) | 5.6% | 296 | +0.286 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.267 | -0.90 | 1.00 | -0.045 (-0.25) | 14.4% | 35 | +0.575 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 31 | +0.442 | -0.87 | 1.25 | -0.030 (-0.12) | 19.8% | 24 | +0.679 |
| combined | wide | all | 6207 | 33 | +0.258 | -0.97 | 2.69 | -0.155 (-3.07) | 5.1% | 1332 | +0.239 |
| combined | wide | SPY>200d & stock>200d | 5161 | 32 | +0.278 | -0.98 | 1.97 | -0.062 (-1.30) | 4.8% | 1113 | +0.252 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2236 | 33 | +0.359 | -0.95 | 2.14 | -0.113 (-1.82) | 8.2% | 524 | +0.334 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1869 | 34 | +0.377 | -0.95 | 2.44 | +0.006 (0.10) | 6.5% | 403 | +0.344 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 767 | 32 | +0.370 | -0.90 | 1.87 | -0.021 (-0.21) | 9.0% | 144 | +0.315 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 456 | 33 | +0.461 | -0.89 | 2.24 | -0.021 (-0.15) | 12.1% | 96 | +0.366 |
| baseline_random | wide | all | 12510 | 35 | +0.279 | -0.96 | 4.58 | — (—) | 6.1% | 2779 | +0.242 |
| baseline_random | wide | SPY>200d & stock>200d | 8178 | 33 | +0.265 | -0.98 | 3.03 | — (—) | 4.7% | 1810 | +0.183 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3463 | 32 | +0.294 | -0.98 | 3.28 | — (—) | 7.9% | 823 | +0.231 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2534 | 33 | +0.337 | -0.98 | 2.61 | — (—) | 5.2% | 560 | +0.285 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +13.4%/yr, max DD -34%, Sharpe 0.76 · train+val Sharpe 0.8 · OOS +10.3%/yr, Sharpe 0.64

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 40.2 | 89% | 26 | +0.33 | +8.7% | -20% | 0.62 | 0.40 | +30.0% | 1.76 | — |
| random picks, trend filter | 34.6 | 77% | 25 | +0.33 | +7.9% | -21% | 0.62 | 0.53 | +13.8% | 0.95 | — |
| RS leaders, trend filter | 43.3 | 75% | 21 | +0.12 | +4.3% | -30% | 0.31 | 0.31 | +4.5% | 0.34 | 53% |
| RS leaders near 52w high | 43.5 | 75% | 21 | +0.11 | +5.1% | -26% | 0.35 | 0.40 | +1.7% | 0.21 | 60% |
| signals score>=70, trend | 15.0 | 35% | 22 | +0.21 | +2.3% | -16% | 0.29 | 0.33 | +3.7% | 0.43 | 23% |
| signals score>=70, trend, RS top 20% | 10.9 | 24% | 21 | +0.26 | +1.7% | -19% | 0.26 | 0.32 | +3.2% | 0.49 | 0% |
| signals, trend, RS top 20% | 40.8 | 78% | 21 | +0.31 | +5.9% | -30% | 0.44 | 0.51 | +4.8% | 0.36 | 55% |
| signals, trend, RS top 20%, near 52w high | 41.9 | 78% | 21 | +0.29 | +6.3% | -33% | 0.47 | 0.57 | +3.4% | 0.29 | 88% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +4.3% / 0.31 | +1.2% / 0.15 | -3.5% / -0.09 |
| RS leaders near 52w high | +5.1% / 0.35 | +1.8% / 0.18 | -3.5% / -0.10 |
| signals score>=70, trend | +2.3% / 0.29 | +0.9% / 0.14 | -1.1% / -0.07 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.26 | +0.7% / 0.13 | -0.8% / -0.05 |
| signals, trend, RS top 20% | +5.9% / 0.44 | +2.6% / 0.24 | -2.1% / -0.05 |
| signals, trend, RS top 20%, near 52w high | +6.3% / 0.47 | +3.0% / 0.27 | -1.8% / -0.04 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +5.0% | -21% | 0.40 | -0.31 |
| random picks, trend filter | +1.2% | -28% | 0.16 | 0.55 |
| RS leaders, trend filter | +11.7% | -21% | 0.73 | 0.30 |
| RS leaders near 52w high | +8.1% | -18% | 0.55 | -0.01 |
| signals score>=70, trend | +2.3% | -16% | 0.31 | 0.88 |
| signals score>=70, trend, RS top 20% | +2.9% | -17% | 0.41 | 0.75 |
| signals, trend, RS top 20% | +6.3% | -21% | 0.48 | 0.30 |
| signals, trend, RS top 20%, near 52w high | +5.9% | -27% | 0.46 | 0.50 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2269 | 16 | +0.014 | -1.16 | -0.92 | -0.447 (-3.78) | 0.2% | 438 | -0.128 |
| breakout | fixed | SPY>200d & stock>200d | 1859 | 16 | -0.064 | -1.18 | -1.08 | -0.305 (-2.90) | 0.1% | 364 | -0.128 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 759 | 18 | +0.219 | -1.12 | 0.98 | -0.003 (-0.02) | 0.1% | 151 | +0.240 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 711 | 18 | +0.242 | -1.12 | 1.07 | +0.032 (0.15) | 0.1% | 146 | +0.287 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 157 | 21 | +0.161 | -1.02 | 0.82 | -0.056 (-0.20) | 0.0% | 26 | +0.521 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 20 | +0.175 | -1.00 | 0.78 | -0.161 (-0.48) | 0.0% | 14 | +0.643 |
| momentum | fixed | all | 2192 | 22 | +0.134 | -1.10 | 0.67 | -0.266 (-2.77) | 0.1% | 453 | +0.036 |
| momentum | fixed | SPY>200d & stock>200d | 1947 | 22 | +0.174 | -1.10 | 0.53 | -0.115 (-1.27) | 0.1% | 406 | +0.127 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 835 | 22 | +0.191 | -1.07 | -0.19 | -0.256 (-2.20) | 0.0% | 170 | +0.157 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 792 | 22 | +0.176 | -1.08 | -0.35 | -0.254 (-2.17) | 0.0% | 164 | +0.207 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.086 (-0.13) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | -0.071 (-0.06) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3097 | 19 | +0.070 | -1.12 | -0.29 | -0.359 (-3.77) | 0.2% | 609 | -0.040 |
| combined | fixed | SPY>200d & stock>200d | 2639 | 19 | +0.039 | -1.13 | -0.64 | -0.226 (-2.66) | 0.1% | 517 | +0.012 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1130 | 20 | +0.178 | -1.08 | -0.12 | -0.214 (-1.96) | 0.0% | 220 | +0.104 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1070 | 20 | +0.172 | -1.09 | -0.05 | -0.184 (-1.71) | 0.0% | 213 | +0.148 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 171 | 21 | +0.174 | -1.02 | 0.92 | -0.042 (-0.16) | 0.0% | 31 | +0.256 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 21 | +0.255 | -0.99 | 1.05 | -0.063 (-0.19) | 0.0% | 16 | +0.421 |
| baseline_random | fixed | all | 7300 | 25 | +0.264 | -1.06 | 3.61 | — (—) | 0.7% | 1399 | +0.355 |
| baseline_random | fixed | SPY>200d & stock>200d | 4752 | 23 | +0.222 | -1.08 | 2.21 | — (—) | 0.2% | 933 | +0.221 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1893 | 24 | +0.245 | -1.09 | 1.99 | — (—) | 0.2% | 397 | +0.123 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1677 | 24 | +0.265 | -1.09 | 1.90 | — (—) | 0.1% | 341 | +0.212 |
| breakout | wide | all | 1931 | 33 | +0.158 | -1.00 | 1.10 | -0.226 (-3.19) | 0.3% | 362 | +0.171 |
| breakout | wide | SPY>200d & stock>200d | 1584 | 33 | +0.177 | -1.00 | 1.16 | -0.084 (-1.22) | 0.2% | 301 | +0.205 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 671 | 33 | +0.239 | -0.98 | 0.93 | -0.083 (-0.95) | 0.0% | 128 | +0.227 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 633 | 33 | +0.245 | -0.97 | 1.08 | -0.044 (-0.47) | 0.0% | 123 | +0.281 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 157 | 32 | +0.187 | -0.92 | 0.70 | -0.144 (-0.72) | 0.0% | 26 | +0.614 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 32 | +0.311 | -0.92 | 1.18 | -0.053 (-0.23) | 0.0% | 14 | +0.863 |
| momentum | wide | all | 1852 | 32 | +0.168 | -1.02 | 1.54 | -0.186 (-2.59) | 0.1% | 372 | +0.139 |
| momentum | wide | SPY>200d & stock>200d | 1647 | 33 | +0.216 | -1.02 | 1.75 | -0.029 (-0.44) | 0.1% | 338 | +0.196 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 718 | 33 | +0.230 | -0.99 | 0.97 | -0.084 (-1.08) | 0.0% | 148 | +0.098 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 681 | 33 | +0.238 | -0.99 | 1.22 | -0.024 (-0.28) | 0.0% | 144 | +0.141 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 29 | -0.009 | -0.91 | 0.26 | -0.024 (-0.06) | 0.0% | 5 | -0.486 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 38 | +0.625 | -0.81 | 0.79 | +0.007 (0.01) | 0.0% | 2 | -0.893 |
| combined | wide | all | 2442 | 33 | +0.160 | -1.01 | 1.33 | -0.209 (-3.13) | 0.3% | 463 | +0.169 |
| combined | wide | SPY>200d & stock>200d | 2093 | 32 | +0.178 | -1.02 | 1.32 | -0.074 (-1.29) | 0.1% | 404 | +0.194 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 917 | 33 | +0.241 | -0.99 | 1.11 | -0.057 (-0.81) | 0.0% | 178 | +0.135 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 870 | 33 | +0.246 | -0.99 | 1.25 | -0.007 (-0.10) | 0.0% | 173 | +0.179 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 170 | 32 | +0.188 | -0.91 | 0.88 | -0.113 (-0.60) | 0.0% | 31 | +0.437 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 109 | 32 | +0.343 | -0.91 | 1.28 | -0.049 (-0.22) | 0.0% | 16 | +0.644 |
| baseline_random | wide | all | 5223 | 36 | +0.269 | -0.96 | 4.33 | — (—) | 1.0% | 999 | +0.333 |
| baseline_random | wide | SPY>200d & stock>200d | 3515 | 34 | +0.227 | -0.99 | 2.93 | — (—) | 0.2% | 697 | +0.233 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1497 | 34 | +0.245 | -1.00 | 2.21 | — (—) | 0.1% | 302 | +0.161 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1361 | 33 | +0.227 | -1.01 | 1.76 | — (—) | 0.1% | 268 | +0.182 |

## Momentum rotation — universe: all (from 2018-03-22, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.77 | 0.81 | +10.3% | 0.64 |
| equal-weight universe (no costs) | +24.5% | -42% | 0.96 | 1.03 | +16.0% | 0.70 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 42 | +19.8% | 112 | +18.1% | -80% | 0.57 | 0.49 | +42.7% | 0.84 | 30% | +17.2% / +15.9% | SE: +22.1%, Sharpe 0.63 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 15 | 92% | 35 | +20.4% | 78 | +27.6% | -71% | 0.70 | 0.78 | +8.9% | 0.47 | 80% | +26.4% / +24.5% | SE: +23.4%, Sharpe 0.65 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 22 | 80% | 38 | +5.4% | 46 | +8.5% | -74% | 0.42 | 0.62 | -26.7% | -0.21 | 15% | +6.8% / +4.2% | MARA: +4.9%, Sharpe 0.35 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 27 | 80% | 35 | +3.7% | 38 | +6.8% | -71% | 0.38 | 0.53 | -19.3% | -0.06 | 10% | +4.8% / +1.9% | CELH: +12.5%, Sharpe 0.48 |
| top5, in RS>=0.8, out RS<0.7 | 12 | 93% | 43 | +12.9% | 94 | +18.9% | -76% | 0.59 | 0.50 | +43.6% | 0.85 | 45% | +17.8% / +16.2% | SMCI: +15.4%, Sharpe 0.54 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 35 | +10.3% | 64 | +18.3% | -77% | 0.58 | 0.48 | +45.3% | 0.88 | 40% | +16.8% / +14.6% | VKTX: +11.8%, Sharpe 0.48 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 79% | 37 | +2.5% | 43 | +2.5% | -79% | 0.31 | 0.38 | -11.0% | 0.11 | 5% | +0.7% / -2.0% | TSLA: +8.5%, Sharpe 0.43 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 79% | 34 | +3.0% | 36 | +3.3% | -73% | 0.32 | 0.40 | -12.2% | 0.08 | 0% | +1.2% / -1.8% | CELH: +2.2%, Sharpe 0.30 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 40 | +21.2% | 106 | +26.4% | -69% | 0.71 | 0.80 | +11.8% | 0.50 | 60% | +25.5% / +24.1% | SE: +25.2%, Sharpe 0.69 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 35 | +14.3% | 73 | +24.0% | -62% | 0.67 | 0.78 | +4.3% | 0.41 | 60% | +22.8% / +20.9% | SE: +19.8%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 39 | +8.4% | 50 | +24.1% | -58% | 0.68 | 0.81 | +2.5% | 0.34 | 60% | +22.4% / +19.8% | APP: +17.5%, Sharpe 0.57 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 38 | 80% | 36 | +6.8% | 42 | +22.3% | -67% | 0.65 | 0.77 | +3.8% | 0.36 | 60% | +20.3% / +17.5% | NIO: +23.4%, Sharpe 0.67 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 49 | +20.9% | 95 | +25.9% | -58% | 0.70 | 0.71 | +26.4% | 0.69 | 50% | +24.8% / +23.2% | MARA: +26.9%, Sharpe 0.71 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 34 | +15.5% | 63 | +23.8% | -72% | 0.65 | 0.65 | +26.9% | 0.69 | 55% | +22.3% / +20.1% | MARA: +17.1%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 35 | 79% | 40 | +6.9% | 47 | +16.2% | -55% | 0.55 | 0.66 | -3.4% | 0.22 | 45% | +14.3% / +11.6% | MARA: +16.7%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 42 | 80% | 34 | +9.3% | 38 | +23.6% | -64% | 0.65 | 0.75 | +2.1% | 0.32 | 80% | +21.3% / +18.0% | MARA: +19.9%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 34 | +20.1% | 96 | +26.8% | -64% | 0.72 | 0.79 | +21.1% | 0.62 | 85% | +25.8% / +24.4% | SE: +20.5%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 95% | 44 | +50.5% | 152 | +39.2% | -63% | 0.87 | 0.89 | +45.4% | 0.88 | 85% | +35.6% / +34.5% | ENPH: +37.3%, Sharpe 0.88 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 47 | +26.5% | 127 | +31.5% | -47% | 0.86 | 0.99 | +23.8% | 0.66 | 100% | +30.6% / +29.3% | RKLB: +30.2%, Sharpe 0.85 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 92% | 41 | +31.1% | 110 | +38.5% | -66% | 0.83 | 0.89 | +23.7% | 0.65 | 100% | +37.5% / +35.6% | GME: +36.6%, Sharpe 0.86 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 16 | 93% | 41 | +24.8% | 108 | +30.7% | -58% | 0.77 | 0.86 | +17.4% | 0.58 | 65% | +29.8% / +28.5% | SE: +28.1%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +43.3% | -60% | 0.93 | 1.10 | +3.1% | 0.33 | 100% | +39.4% / +33.8% | MARA: +32.7%, Sharpe 0.81 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 58 | 87% | 37 | +10.3% | 30 | +29.1% | -59% | 0.76 | 0.91 | +1.9% | 0.31 | 90% | +25.6% / +20.5% | MARA: +30.4%, Sharpe 0.78 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-22, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.77 | 0.81 | +10.3% | 0.64 |
| equal-weight universe (no costs) | +14.4% | -37% | 0.82 | 0.79 | +14.6% | 1.04 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 49 | +8.9% | 116 | +14.6% | -36% | 0.66 | 0.63 | +20.4% | 0.76 | 90% | +13.8% / +12.5% | DVN: +11.8%, Sharpe 0.57 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 52 | +8.9% | 112 | +15.2% | -36% | 0.68 | 0.66 | +20.2% | 0.76 | 90% | +14.3% / +13.0% | DVN: +12.3%, Sharpe 0.59 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 49 | +3.1% | 48 | +11.0% | -26% | 0.58 | 0.69 | +4.0% | 0.28 | 90% | +9.2% / +6.6% | AVGO: +11.1%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 50 | +3.1% | 48 | +11.1% | -26% | 0.58 | 0.69 | +4.1% | 0.28 | 85% | +9.3% / +6.6% | AVGO: +11.1%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +5.0% | 84 | +11.5% | -36% | 0.55 | 0.59 | +9.2% | 0.43 | 90% | +10.4% / +8.7% | INTC: +9.9%, Sharpe 0.52 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 94% | 48 | +5.6% | 82 | +13.6% | -33% | 0.61 | 0.68 | +8.9% | 0.43 | 100% | +12.4% / +10.7% | INTC: +12.4%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 47 | +2.4% | 43 | +9.3% | -29% | 0.51 | 0.67 | -1.4% | 0.09 | 90% | +7.3% / +4.4% | AVGO: +8.1%, Sharpe 0.47 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 47 | +2.4% | 42 | +9.2% | -29% | 0.51 | 0.67 | -1.6% | 0.08 | 95% | +7.2% / +4.3% | AVGO: +8.2%, Sharpe 0.47 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 48 | +8.4% | 111 | +15.2% | -29% | 0.73 | 0.73 | +17.1% | 0.77 | 100% | +14.3% / +13.0% | DVN: +12.9%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 17 | 94% | 48 | +7.2% | 105 | +14.0% | -29% | 0.69 | 0.68 | +15.8% | 0.73 | 100% | +13.1% / +11.8% | DVN: +11.5%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 46 | +2.6% | 50 | +8.4% | -28% | 0.52 | 0.59 | +4.4% | 0.31 | 80% | +6.8% / +4.3% | DVN: +8.0%, Sharpe 0.51 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 33 | 80% | 46 | +2.6% | 50 | +8.5% | -27% | 0.52 | 0.59 | +4.3% | 0.31 | 75% | +6.8% / +4.3% | DVN: +8.0%, Sharpe 0.51 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.6% | 82 | +12.3% | -26% | 0.63 | 0.68 | +9.4% | 0.50 | 95% | +11.1% / +9.3% | META: +9.4%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.6% | 79 | +12.0% | -29% | 0.62 | 0.67 | +8.8% | 0.48 | 95% | +10.7% / +8.9% | AVGO: +9.6%, Sharpe 0.53 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 37 | 80% | 49 | +2.1% | 44 | +8.3% | -29% | 0.52 | 0.61 | +2.5% | 0.23 | 95% | +6.4% / +3.6% | AVGO: +7.7%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 37 | 80% | 49 | +2.1% | 44 | +8.2% | -29% | 0.52 | 0.61 | +2.4% | 0.22 | 100% | +6.3% / +3.5% | AVGO: +7.7%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 19 | 89% | 34 | +3.2% | 92 | +4.8% | -40% | 0.33 | 0.46 | -5.9% | -0.18 | 10% | +3.9% / +2.5% | GE: +3.2%, Sharpe 0.25 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 94% | 51 | +10.6% | 146 | +13.1% | -26% | 0.64 | 0.72 | +7.5% | 0.41 | 95% | +13.9% / +12.9% | DVN: +12.9%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 58 | +7.0% | 115 | +12.6% | -23% | 0.73 | 0.77 | +8.9% | 0.60 | 100% | +11.8% / +10.5% | GE: +10.0%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 45 | +6.5% | 104 | +11.4% | -30% | 0.60 | 0.58 | +15.0% | 0.68 | 85% | +10.5% / +9.1% | DVN: +9.6%, Sharpe 0.53 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 45 | +7.2% | 105 | +13.4% | -28% | 0.67 | 0.65 | +16.9% | 0.75 | 100% | +12.4% / +11.1% | DVN: +11.3%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 37 | +0.9% | 28 | +6.1% | -25% | 0.41 | 0.59 | -5.1% | -0.18 | 45% | +3.0% / -1.5% | DVN: +4.7%, Sharpe 0.35 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 33 | 90% | 46 | +2.6% | 54 | +9.7% | -24% | 0.58 | 0.69 | +1.8% | 0.19 | 85% | +8.0% / +5.4% | AVGO: +9.3%, Sharpe 0.56 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.69 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.69 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.59 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.73 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.59 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.59 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.46 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.72 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.77 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.58 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.65 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.59 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.69 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -4% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +4% |
| equal-weight group | -3% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +14% |
| top5, in RS>=0.8, out RS<0.5 | -2% | +7% | +13% | +21% | +0% | +11% | +37% | +15% | +32% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | -2% | +8% | +14% | +22% | -0% | +14% | +36% | +14% | +32% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +4% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +4% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | -2% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +29% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | -2% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +29% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +5% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +5% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -4% | +7% | +17% | +28% | +0% | +23% | +27% | +22% | +17% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -4% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +13% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +3% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -0% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +3% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | -4% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +18% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -4% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +17% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +4% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +9% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +4% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +9% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -13% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | -2% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +14% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +4% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +4% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -6% | +8% | +4% | +29% | -0% | +19% | +17% | +10% | +22% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -7% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +19% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | -3% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -9% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | +0% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | -2% |

## Rockets (from 2017-01-04, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +13.9%/yr, max DD -34%, Sharpe 0.80 · train+val +14.8%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1921 | 53 | +4.3% | +1.6% | 4.3% | -51% | +4.1% | -0.53% (-0.84) | -0.29% (n=568) | +6.1% | -41% | 0.38 | +12.3% / 0.64 | -15.4% | +19.1% | +6.1% |
| EPS surprise>0%, reaction>=10% | 937 | 53 | +5.8% | +1.5% | 6.1% | -51% | +4.1% | +0.79% (0.79) | +1.43% (n=132) | +19.6% | -40% | 0.85 | +23.0% / 0.98 | -9.3% | +19.1% | +20.7% |
| EPS surprise>10%, reaction>=5% | 1280 | 53 | +4.7% | +1.6% | 5.1% | -51% | +4.1% | +0.17% (0.21) | -0.47% (n=273) | +11.4% | -44% | 0.57 | +20.9% / 0.92 | -24.2% | +19.1% | +9.6% |
| EPS surprise>10%, reaction>=10% | 727 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.45% (1.21) | +1.63% (n=74) | +14.9% | -45% | 0.67 | +25.9% / 1.03 | -22.5% | +19.1% | +13.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 236 | 58 | +9.1% | +3.9% | 7.2% | -34% | +4.1% | +3.87% (1.86) | +3.42% (n=15) | +19.0% | -25% | 0.96 | +25.4% / 1.24 | -5.4% | +19.1% | +12.8% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 167 | 59 | +9.4% | +4.5% | 8.4% | -33% | +4.1% | +1.78% (0.76) | —% (n=4) | +15.3% | -21% | 0.92 | +18.9% / 1.13 | +0.9% | +19.1% | +10.7% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 239 | 43 | +3.4% | -3.3% | 3.4% | -21% | +4.1% | -1.87% (-1.15) | +1.40% (n=15) | +7.4% | -20% | 0.66 | +10.9% / 0.92 | -5.8% | +19.1% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 238 | 51 | +6.9% | +0.1% | 4.6% | -28% | +4.1% | +2.54% (1.31) | +2.76% (n=15) | +14.9% | -17% | 0.93 | +19.3% / 1.16 | -0.9% | +19.1% | +10.3% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 236 | 60 | +6.8% | +5.6% | 0.4% | -34% | +4.1% | +2.54% (1.44) | +3.85% (n=15) | +14.6% | -22% | 0.91 | +19.6% / 1.19 | -2.1% | +19.1% | +12.2% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 236 | 58 | +7.3% | +3.9% | 10.2% | -34% | +4.1% | +2.62% (1.40) | +5.20% (n=15) | +15.6% | -25% | 0.89 | +20.4% / 1.13 | -3.6% | +19.1% | +12.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 238 | 51 | +5.5% | +0.1% | 0.4% | -28% | +4.1% | +1.57% (0.93) | +3.09% (n=15) | +12.1% | -17% | 0.92 | +15.7% / 1.15 | -0.3% | +19.1% | +9.8% |
| EPS surprise>0%, reaction>=10%, max 5 days | 954 | 50 | +0.2% | -0.0% | 0.1% | -29% | +4.1% | -3.78% (-3.35) | -2.04% (n=134) | -0.4% | -31% | 0.03 | +4.1% / 0.41 | -17.9% | +19.1% | -1.4% |
| EPS surprise>0%, reaction>=10%, max 10 days | 951 | 54 | +0.8% | +1.2% | 0.6% | -51% | +4.1% | -2.93% (-2.66) | -1.03% (n=134) | +7.4% | -28% | 0.52 | +9.3% / 0.66 | -2.2% | +19.1% | +4.2% |
| EPS surprise>0%, reaction>=10%, max 20 days | 950 | 54 | +1.7% | +1.2% | 0.8% | -51% | +4.1% | -2.37% (-2.69) | +0.46% (n=134) | +8.8% | -24% | 0.55 | +11.8% / 0.70 | -7.4% | +19.1% | +7.4% |
| jump>=8%, trail 15% | 988 | 45 | +3.8% | -2.7% | 5.2% | -52% | +2.1% | -0.29% (-0.28) | -1.34% (n=114) | +13.4% | -48% | 0.57 | +21.5% / 0.78 | -15.4% | +18.1% | +7.1% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.38% (0.32) | -1.24% (n=114) | +14.8% | -69% | 0.59 | +21.4% / 0.76 | -13.3% | +6.5% | +10.9% |
| jump>=15%, trail 15% | 534 | 42 | +4.5% | -4.9% | 6.7% | -52% | +2.1% | -0.86% (-0.60) | -4.41% (n=24) | +16.6% | -37% | 0.66 | +19.4% / 0.73 | +4.3% | +18.1% | +10.3% |
| jump>=15%, trail 25% | 531 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.59% (0.33) | -4.68% (n=24) | +13.4% | -58% | 0.54 | +18.0% / 0.65 | -6.4% | +6.5% | +5.4% |

### More risk? Live rule `EPS surprise>0%, reaction>=10%`, different sizing (owner's question 2026-12-08)

Same trades and costs; only slot size, number of slots and borrowing change. Random order = 20 runs where the day's rockets get slots in random order (how much is luck).

| sizing | trades | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR / DD | random order CAGR p10 / median / p90 | random worst DD | wiped out |
|---|---|---|---|---|---|---|---|---|---|
| 10 x 10% (now) | 399 | +19.6% | -40% | 0.85 | +23.0% / 0.98 | -9.3% / -35% | +17.5% / +19.6% / +21.6% | -44% | 0/20 |
| 5 x 20% | 212 | +27.5% | -41% | 1.00 | +32.4% / 1.16 | -9.0% / -47% | +16.8% / +23.4% / +30.1% | -49% | 0/20 |
| 3 x 33% | 128 | +25.7% | -52% | 0.86 | +30.2% / 0.99 | -8.8% / -52% | +15.4% / +18.9% / +24.8% | -62% | 0/20 |
| 10 x 15%, 1.5x borrowed (6%/yr) | 399 | +24.6% | -57% | 0.78 | +30.1% / 0.92 | -15.1% / -48% | +22.1% / +23.6% / +27.9% | -61% | 0/20 |
| 10 x 20%, 2x borrowed (6%/yr) | 399 | +24.8% | -71% | 0.70 | +33.8% / 0.85 | -22.2% / -60% | +21.1% / +24.9% / +27.9% | -74% | 0/20 |

### Lessons: what separated good and bad trades (live rule `EPS surprise>0%, reaction>=10%`, 937 trades)

Win rate 53%, winners avg +25.6%, losers avg -16.2%, avg hold 50.4 sessions. Exits: time 607 (+16.7%), trail 330 (-14.3%).

Confirmed = differs from the rest in the same direction in train+val and OOS, |t| >= 2 (train+val), >= 30 trades in each. Fixed before the run.

| feature | bucket | train+val n / avg / rest / t | OOS n / avg / rest / t | confirmed | filter on 5 x 20% |
|---|---|---|---|---|---|
| EPS surprise % | low (< 16.2) | 233 / +3.1% / +8.8% / -2.28 | 102 / +8.9% / -2.2% / 2.72 | ❌ | — |
| EPS surprise % | middle | 233 / +9.0% / +5.9% / 1.15 | 78 / -1.1% / +4.3% / -1.39 | ❌ | — |
| EPS surprise % | high (>= 46) | 233 / +8.6% / +6.0% / 1.05 | 58 / -3.7% / +4.6% / -1.94 | ❌ | — |
| 2-day reaction | low (< 0.131) | 233 / +4.0% / +8.4% / -1.98 | 65 / +4.7% / +1.8% / 0.66 | ❌ | — |
| 2-day reaction | middle | 233 / +6.7% / +7.0% / -0.12 | 84 / +0.5% / +3.7% / -0.84 | ❌ | — |
| 2-day reaction | high (>= 0.197) | 233 / +10.1% / +5.3% / 1.62 | 89 / +2.9% / +2.3% / 0.14 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | low (< 0.00407) | 233 / +4.9% / +7.9% / -1.26 | 80 / +2.4% / +2.6% / -0.06 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | middle | 233 / +7.3% / +6.7% / 0.21 | 57 / +4.6% / +1.9% / 0.51 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | high (>= 0.0346) | 233 / +8.6% / +6.1% / 0.88 | 101 / +1.5% / +3.4% / -0.46 | ❌ | — |
| overnight gap into the buy | low (< -0.00663) | 233 / +5.3% / +7.7% / -0.91 | 83 / +3.0% / +2.3% / 0.17 | ❌ | — |
| overnight gap into the buy | middle | 233 / +8.1% / +6.3% / 0.77 | 74 / +0.1% / +3.7% / -0.81 | ❌ | — |
| overnight gap into the buy | high (>= 0.00418) | 233 / +7.3% / +6.7% / 0.24 | 81 / +4.3% / +1.7% / 0.66 | ❌ | — |
| volume vs 20-day average | low (< 3.53) | 233 / +4.3% / +8.2% / -1.58 | 125 / +2.5% / +2.6% / -0.04 | ❌ | — |
| volume vs 20-day average | middle | 233 / +6.2% / +7.2% / -0.44 | 85 / +1.1% / +3.4% / -0.59 | ❌ | — |
| volume vs 20-day average | high (>= 5.62) | 233 / +10.2% / +5.2% / 1.72 | 28 / +7.3% / +1.9% / 0.60 | ❌ | — |
| 6-month return before the report | low (< -8.32) | 221 / +5.3% / +7.7% / -0.94 | 82 / +2.5% / +2.6% / -0.02 | ❌ | — |
| 6-month return before the report | middle | 221 / +8.0% / +6.4% / 0.65 | 68 / +4.8% / +1.7% / 0.66 | ❌ | — |
| 6-month return before the report | high (>= 23.4) | 221 / +7.8% / +6.5% / 0.46 | 88 / +0.9% / +3.6% / -0.67 | ❌ | — |
| 6-month relative strength percentile | low (< 0.555) | 221 / +6.3% / +7.2% / -0.37 | 82 / +2.6% / +2.5% / 0.01 | ❌ | — |
| 6-month relative strength percentile | middle | 221 / +5.5% / +7.6% / -0.94 | 75 / +2.7% / +2.5% / 0.04 | ❌ | — |
| 6-month relative strength percentile | high (>= 0.887) | 222 / +9.6% / +5.7% / 1.29 | 81 / +2.4% / +2.6% / -0.05 | ❌ | — |
| share price ($) | low (< 36.5) | 233 / +10.7% / +5.0% / 2.04 | 52 / -7.8% / +5.5% / -3.13 | ❌ | — |
| share price ($) | middle | 233 / +7.8% / +6.5% / 0.50 | 59 / +6.6% / +1.2% / 0.99 | ❌ | — |
| share price ($) | high (>= 98.2) | 233 / +2.2% / +9.3% / -3.25 | 127 / +4.9% / -0.1% / 1.26 | ❌ | — |
| market regime | SPY above its 200-day average | 508 / +7.9% / +4.3% / 1.28 | 221 / +0.9% / +23.9% / -2.25 | ❌ | — |
| market regime | SPY below its 200-day average | 161 / +3.9% / +7.8% / -1.24 | 17 / +23.9% / +0.9% / 2.25 | ❌ | — |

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
| combined | all | +0.40 | -0.42 | +0.30 | +1.10 | +0.03 | -0.44 | +0.54 | +0.42 | +0.23 | -0.14 |
| combined | SPY>200d & stock>200d | +0.48 | -0.41 | +0.03 | +0.92 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.11 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.82 | -0.14 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.01 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.90 | +0.01 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.47 | +0.81 | +0.23 |
| combined | score>=70 & SPY>200d & stock>200d | +0.46 | +0.65 | +0.45 | +1.14 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.15 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.02 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.13 |
| baseline_random | all | +1.12 | +0.02 | +0.60 | +0.81 | +0.14 | -0.29 | +0.55 | +0.45 | +0.33 | +0.06 |
| baseline_random | SPY>200d & stock>200d | +1.26 | -0.28 | +0.43 | +1.09 | +0.13 | -0.78 | +0.30 | +0.40 | +0.20 | -0.01 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.28 | +0.03 | +0.53 | +1.37 | -0.28 | -0.80 | +0.47 | +0.51 | +0.37 | -0.12 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +1.09 | +0.20 | +0.64 | +1.20 | -0.27 | -0.73 | +0.55 | +0.61 | +0.58 | -0.17 |