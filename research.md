# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-01, out-of-sample (OOS) from 2025-01-31. Setups invalidated at the next open (skipped): 1223.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +14.1%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.81 · OOS +12.1%/yr, Sharpe 0.73

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 73.3 | 88% | 24 | +0.38 | +21.0% | -50% | 0.81 | 0.91 | +11.6% | 0.54 | — |
| random picks, trend filter | 64.0 | 80% | 21 | +0.32 | +14.6% | -54% | 0.67 | 0.60 | +11.7% | 0.54 | — |
| RS leaders, trend filter | 74.5 | 68% | 23 | +0.46 | +24.3% | -44% | 0.84 | 1.05 | -4.4% | 0.09 | 97% |
| RS leaders near 52w high | 65.3 | 77% | 23 | +0.42 | +21.8% | -47% | 0.80 | 0.94 | -3.1% | 0.12 | 100% |
| signals score>=70, trend | 48.0 | 61% | 20 | +0.23 | +7.7% | -35% | 0.46 | 0.63 | -5.0% | -0.10 | 17% |
| signals score>=70, trend, RS top 20% | 42.0 | 49% | 22 | +0.51 | +19.0% | -33% | 0.89 | 1.03 | +5.6% | 0.35 | 90% |
| signals, trend, RS top 20% | 76.8 | 79% | 22 | +0.68 | +39.5% | -48% | 1.13 | 1.31 | +25.8% | 0.78 | 100% |
| signals, trend, RS top 20%, near 52w high | 73.8 | 79% | 22 | +0.54 | +29.4% | -34% | 1.02 | 1.21 | +20.8% | 0.72 | 100% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +24.3% / 0.84 | +20.5% / 0.74 | +15.1% / 0.60 |
| RS leaders near 52w high | +21.8% / 0.80 | +18.5% / 0.71 | +12.7% / 0.55 |
| signals score>=70, trend | +7.7% / 0.46 | +4.7% / 0.33 | +0.8% / 0.14 |
| signals score>=70, trend, RS top 20% | +19.0% / 0.89 | +16.4% / 0.79 | +12.6% / 0.64 |
| signals, trend, RS top 20% | +39.5% / 1.13 | +34.5% / 1.02 | +26.5% / 0.85 |
| signals, trend, RS top 20%, near 52w high | +29.4% / 1.02 | +24.1% / 0.87 | +16.7% / 0.67 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +11.8% | -50% | 0.63 | 0.89 |
| random picks, trend filter | +9.9% | -40% | 0.58 | 0.01 |
| RS leaders, trend filter | +18.9% | -32% | 0.90 | -0.02 |
| RS leaders near 52w high | +14.2% | -33% | 0.68 | -0.08 |
| signals score>=70, trend | +12.4% | -28% | 0.77 | 0.20 |
| signals score>=70, trend, RS top 20% | +15.9% | -27% | 0.95 | 0.32 |
| signals, trend, RS top 20% | +16.4% | -36% | 0.80 | 0.70 |
| signals, trend, RS top 20%, near 52w high | +18.8% | -25% | 0.89 | 0.47 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6457 | 16 | +0.258 | -1.11 | 1.20 | -0.293 (-3.53) | 3.2% | 1411 | +0.074 |
| breakout | fixed | SPY>200d & stock>200d | 5114 | 16 | +0.200 | -1.12 | 0.53 | -0.204 (-2.68) | 2.9% | 1127 | +0.098 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2128 | 17 | +0.374 | -1.08 | 1.22 | -0.195 (-1.83) | 5.3% | 501 | +0.465 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1733 | 18 | +0.410 | -1.08 | 1.17 | -0.097 (-0.85) | 4.2% | 378 | +0.696 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 736 | 22 | +0.440 | -1.00 | 1.87 | -0.009 (-0.06) | 5.8% | 132 | +0.345 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 450 | 23 | +0.560 | -0.98 | 2.32 | +0.043 (0.22) | 7.8% | 90 | +0.434 |
| momentum | fixed | all | 5361 | 21 | +0.236 | -1.04 | 1.67 | -0.288 (-4.01) | 3.5% | 1182 | +0.108 |
| momentum | fixed | SPY>200d & stock>200d | 4726 | 22 | +0.272 | -1.04 | 1.71 | -0.104 (-1.64) | 3.4% | 1060 | +0.154 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1922 | 22 | +0.365 | -1.02 | 2.07 | -0.100 (-1.23) | 6.1% | 451 | +0.320 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1583 | 22 | +0.374 | -1.03 | 2.01 | -0.022 (-0.26) | 4.4% | 357 | +0.298 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.263 (0.95) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.284 (0.80) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8153 | 19 | +0.252 | -1.07 | 1.49 | -0.288 (-4.36) | 3.3% | 1782 | +0.170 |
| combined | fixed | SPY>200d & stock>200d | 6709 | 19 | +0.212 | -1.08 | 0.81 | -0.178 (-3.00) | 3.0% | 1479 | +0.172 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2800 | 20 | +0.393 | -1.04 | 1.85 | -0.127 (-1.59) | 5.4% | 656 | +0.554 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2302 | 21 | +0.397 | -1.05 | 1.79 | -0.039 (-0.50) | 4.2% | 503 | +0.658 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 814 | 22 | +0.458 | -0.98 | 1.64 | -0.029 (-0.21) | 6.5% | 156 | +0.352 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 497 | 23 | +0.567 | -0.96 | 2.04 | -0.010 (-0.06) | 8.6% | 105 | +0.456 |
| baseline_random | fixed | all | 17906 | 24 | +0.313 | -1.02 | 4.69 | — (—) | 4.9% | 4079 | +0.259 |
| baseline_random | fixed | SPY>200d & stock>200d | 11232 | 23 | +0.291 | -1.05 | 2.95 | — (—) | 3.6% | 2521 | +0.188 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4608 | 22 | +0.312 | -1.03 | 3.16 | — (—) | 5.9% | 1125 | +0.213 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3132 | 23 | +0.384 | -1.05 | 2.60 | — (—) | 3.9% | 703 | +0.289 |
| breakout | wide | all | 5201 | 33 | +0.284 | -0.95 | 3.07 | -0.131 (-2.45) | 5.5% | 1124 | +0.297 |
| breakout | wide | SPY>200d & stock>200d | 4171 | 33 | +0.294 | -0.97 | 2.22 | -0.056 (-1.05) | 5.0% | 901 | +0.326 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1776 | 34 | +0.429 | -0.93 | 2.56 | -0.084 (-1.23) | 8.9% | 419 | +0.397 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1476 | 35 | +0.471 | -0.92 | 3.04 | +0.053 (0.82) | 7.2% | 321 | +0.389 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 707 | 33 | +0.385 | -0.91 | 2.18 | -0.022 (-0.20) | 9.0% | 126 | +0.245 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 427 | 33 | +0.478 | -0.89 | 2.60 | +0.006 (0.04) | 11.7% | 86 | +0.262 |
| momentum | wide | all | 4446 | 32 | +0.249 | -0.98 | 2.57 | -0.161 (-2.81) | 4.7% | 960 | +0.197 |
| momentum | wide | SPY>200d & stock>200d | 3937 | 32 | +0.291 | -0.98 | 2.67 | -0.035 (-0.64) | 4.6% | 866 | +0.229 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1616 | 33 | +0.345 | -0.96 | 2.32 | -0.123 (-1.84) | 7.8% | 377 | +0.297 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1362 | 33 | +0.328 | -0.97 | 2.13 | -0.050 (-0.78) | 5.6% | 301 | +0.309 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.274 | -0.90 | 1.03 | -0.050 (-0.28) | 14.4% | 35 | +0.603 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 31 | +0.449 | -0.87 | 1.28 | -0.039 (-0.16) | 19.8% | 24 | +0.704 |
| combined | wide | all | 6204 | 33 | +0.269 | -0.97 | 2.98 | -0.148 (-2.92) | 5.1% | 1340 | +0.254 |
| combined | wide | SPY>200d & stock>200d | 5168 | 33 | +0.291 | -0.98 | 2.30 | -0.057 (-1.20) | 4.8% | 1130 | +0.269 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2241 | 33 | +0.375 | -0.95 | 2.49 | -0.107 (-1.72) | 8.2% | 532 | +0.366 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1874 | 34 | +0.392 | -0.95 | 2.78 | +0.011 (0.20) | 6.5% | 410 | +0.374 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 770 | 32 | +0.371 | -0.90 | 1.77 | -0.055 (-0.54) | 9.1% | 146 | +0.302 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 460 | 33 | +0.457 | -0.89 | 2.11 | -0.072 (-0.52) | 12.2% | 98 | +0.344 |
| baseline_random | wide | all | 12479 | 35 | +0.293 | -0.95 | 4.83 | — (—) | 6.2% | 2785 | +0.267 |
| baseline_random | wide | SPY>200d & stock>200d | 8166 | 34 | +0.283 | -0.98 | 3.33 | — (—) | 4.7% | 1836 | +0.201 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3469 | 33 | +0.309 | -0.98 | 3.56 | — (—) | 7.9% | 831 | +0.246 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2543 | 34 | +0.351 | -0.98 | 2.91 | — (—) | 5.1% | 567 | +0.295 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +14.1%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.81 · OOS +12.1%/yr, Sharpe 0.73

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 45.0 | 87% | 24 | +0.22 | +6.2% | -33% | 0.46 | 0.32 | +13.6% | 0.95 | — |
| random picks, trend filter | 38.2 | 75% | 24 | +0.23 | +3.8% | -40% | 0.34 | 0.23 | +13.1% | 0.99 | — |
| RS leaders, trend filter | 43.2 | 76% | 22 | +0.13 | +5.2% | -30% | 0.36 | 0.37 | +5.0% | 0.34 | 62% |
| RS leaders near 52w high | 43.7 | 75% | 21 | +0.10 | +5.7% | -25% | 0.39 | 0.44 | +4.0% | 0.30 | 50% |
| signals score>=70, trend | 14.7 | 35% | 22 | +0.22 | +2.4% | -16% | 0.30 | 0.31 | +3.7% | 0.43 | 25% |
| signals score>=70, trend, RS top 20% | 10.9 | 25% | 21 | +0.25 | +1.7% | -19% | 0.25 | 0.28 | +3.2% | 0.49 | 3% |
| signals, trend, RS top 20% | 40.6 | 78% | 21 | +0.30 | +5.9% | -30% | 0.44 | 0.45 | +8.8% | 0.62 | 68% |
| signals, trend, RS top 20%, near 52w high | 41.7 | 78% | 21 | +0.29 | +6.3% | -33% | 0.47 | 0.52 | +7.2% | 0.53 | 78% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +5.2% / 0.36 | +2.0% / 0.20 | -3.0% / -0.07 |
| RS leaders near 52w high | +5.7% / 0.39 | +2.4% / 0.22 | -2.9% / -0.06 |
| signals score>=70, trend | +2.4% / 0.30 | +1.0% / 0.16 | -0.9% / -0.05 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.25 | +0.6% / 0.12 | -0.8% / -0.06 |
| signals, trend, RS top 20% | +5.9% / 0.44 | +2.7% / 0.24 | -2.0% / -0.04 |
| signals, trend, RS top 20%, near 52w high | +6.3% / 0.47 | +3.1% / 0.27 | -1.6% / -0.02 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +11.8% | -20% | 0.85 | 1.42 |
| random picks, trend filter | +3.5% | -35% | 0.34 | 1.28 |
| RS leaders, trend filter | +12.1% | -21% | 0.75 | 0.28 |
| RS leaders near 52w high | +8.8% | -18% | 0.59 | 0.08 |
| signals score>=70, trend | +2.2% | -16% | 0.30 | 0.95 |
| signals score>=70, trend, RS top 20% | +2.3% | -17% | 0.35 | 0.78 |
| signals, trend, RS top 20% | +6.5% | -21% | 0.49 | 0.65 |
| signals, trend, RS top 20%, near 52w high | +6.0% | -27% | 0.47 | 0.81 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2269 | 17 | +0.038 | -1.16 | 0.32 | -0.293 (-1.36) | 0.2% | 442 | -0.108 |
| breakout | fixed | SPY>200d & stock>200d | 1862 | 16 | -0.039 | -1.18 | 0.28 | -0.126 (-0.57) | 0.1% | 370 | -0.120 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 761 | 18 | +0.235 | -1.12 | 1.37 | +0.104 (0.44) | 0.1% | 151 | +0.241 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 713 | 18 | +0.259 | -1.12 | 1.44 | +0.144 (0.59) | 0.1% | 146 | +0.289 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 157 | 21 | +0.153 | -1.02 | 0.80 | -0.076 (-0.27) | 0.0% | 26 | +0.520 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 20 | +0.152 | -1.01 | 0.77 | -0.169 (-0.50) | 0.0% | 14 | +0.641 |
| momentum | fixed | all | 2186 | 22 | +0.145 | -1.10 | 1.06 | -0.275 (-2.81) | 0.1% | 449 | +0.127 |
| momentum | fixed | SPY>200d & stock>200d | 1948 | 22 | +0.182 | -1.10 | 0.85 | -0.120 (-1.31) | 0.1% | 409 | +0.203 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 835 | 22 | +0.209 | -1.07 | 0.49 | -0.213 (-1.81) | 0.0% | 170 | +0.249 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 792 | 22 | +0.195 | -1.08 | 0.35 | -0.208 (-1.76) | 0.0% | 164 | +0.300 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.165 (-0.24) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | -0.084 (-0.08) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3093 | 19 | +0.088 | -1.12 | 0.38 | -0.324 (-2.90) | 0.2% | 611 | +0.025 |
| combined | fixed | SPY>200d & stock>200d | 2640 | 19 | +0.055 | -1.13 | 0.11 | -0.181 (-1.75) | 0.1% | 524 | +0.064 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1131 | 20 | +0.182 | -1.08 | 0.39 | -0.186 (-1.67) | 0.0% | 221 | +0.166 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1071 | 20 | +0.175 | -1.09 | 0.46 | -0.152 (-1.40) | 0.0% | 214 | +0.210 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 171 | 21 | +0.168 | -1.02 | 0.90 | -0.066 (-0.25) | 0.0% | 31 | +0.255 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 111 | 21 | +0.233 | -1.00 | 1.04 | -0.071 (-0.22) | 0.0% | 16 | +0.420 |
| baseline_random | fixed | all | 7297 | 25 | +0.281 | -1.05 | 4.11 | — (—) | 0.7% | 1413 | +0.398 |
| baseline_random | fixed | SPY>200d & stock>200d | 4746 | 24 | +0.245 | -1.08 | 2.61 | — (—) | 0.2% | 946 | +0.277 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1893 | 24 | +0.268 | -1.09 | 2.30 | — (—) | 0.2% | 402 | +0.145 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1677 | 25 | +0.290 | -1.09 | 2.19 | — (—) | 0.1% | 347 | +0.224 |
| breakout | wide | all | 1932 | 33 | +0.168 | -1.00 | 1.50 | -0.209 (-2.83) | 0.3% | 366 | +0.211 |
| breakout | wide | SPY>200d & stock>200d | 1586 | 33 | +0.189 | -1.00 | 1.56 | -0.061 (-0.85) | 0.2% | 307 | +0.253 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 671 | 33 | +0.252 | -0.98 | 1.27 | -0.082 (-0.93) | 0.0% | 128 | +0.263 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 633 | 33 | +0.259 | -0.97 | 1.42 | -0.040 (-0.43) | 0.0% | 123 | +0.318 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 157 | 32 | +0.183 | -0.92 | 0.78 | -0.130 (-0.65) | 0.0% | 26 | +0.618 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 32 | +0.289 | -0.92 | 1.11 | -0.103 (-0.46) | 0.0% | 14 | +0.839 |
| momentum | wide | all | 1848 | 33 | +0.182 | -1.02 | 1.89 | -0.187 (-2.59) | 0.1% | 373 | +0.209 |
| momentum | wide | SPY>200d & stock>200d | 1647 | 33 | +0.228 | -1.02 | 2.04 | -0.028 (-0.43) | 0.1% | 343 | +0.257 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 719 | 34 | +0.244 | -0.99 | 1.42 | -0.079 (-1.04) | 0.0% | 148 | +0.144 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 682 | 34 | +0.253 | -0.99 | 1.64 | -0.018 (-0.22) | 0.0% | 144 | +0.187 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 29 | +0.049 | -0.91 | 0.38 | -0.031 (-0.08) | 0.0% | 5 | -0.289 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 38 | +0.700 | -0.52 | 0.90 | +0.067 (0.10) | 0.0% | 2 | -0.595 |
| combined | wide | all | 2441 | 33 | +0.170 | -1.01 | 1.66 | -0.210 (-3.17) | 0.3% | 467 | +0.213 |
| combined | wide | SPY>200d & stock>200d | 2094 | 33 | +0.188 | -1.02 | 1.65 | -0.070 (-1.23) | 0.1% | 411 | +0.241 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 916 | 34 | +0.248 | -0.99 | 1.51 | -0.058 (-0.82) | 0.0% | 178 | +0.171 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 869 | 33 | +0.254 | -0.99 | 1.63 | -0.007 (-0.09) | 0.0% | 173 | +0.215 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 170 | 32 | +0.190 | -0.91 | 1.00 | -0.097 (-0.52) | 0.0% | 31 | +0.472 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 32 | +0.327 | -0.91 | 1.24 | -0.090 (-0.41) | 0.0% | 16 | +0.660 |
| baseline_random | wide | all | 5220 | 37 | +0.287 | -0.96 | 4.81 | — (—) | 1.0% | 1007 | +0.372 |
| baseline_random | wide | SPY>200d & stock>200d | 3508 | 35 | +0.251 | -0.99 | 3.25 | — (—) | 0.2% | 706 | +0.276 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1496 | 35 | +0.272 | -1.00 | 2.64 | — (—) | 0.1% | 309 | +0.167 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1361 | 34 | +0.254 | -1.00 | 2.17 | — (—) | 0.1% | 276 | +0.179 |

## Momentum rotation — universe: all (from 2018-03-15, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.77 | +12.1% | 0.73 |
| equal-weight universe (no costs) | +24.7% | -42% | 0.96 | 1.01 | +18.9% | 0.80 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 42 | +19.5% | 112 | +18.6% | -80% | 0.58 | 0.47 | +48.2% | 0.89 | 25% | +17.7% / +16.4% | SE: +22.6%, Sharpe 0.63 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 15 | 91% | 34 | +18.3% | 77 | +26.2% | -75% | 0.68 | 0.72 | +14.7% | 0.55 | 80% | +24.9% / +23.0% | SE: +24.7%, Sharpe 0.67 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 37 | +5.4% | 48 | +8.4% | -74% | 0.42 | 0.60 | -26.1% | -0.20 | 20% | +6.7% / +4.1% | MARA: +4.8%, Sharpe 0.34 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 80% | 34 | +3.8% | 39 | +6.6% | -71% | 0.38 | 0.52 | -18.8% | -0.05 | 10% | +4.6% / +1.8% | CELH: +12.2%, Sharpe 0.48 |
| top5, in RS>=0.8, out RS<0.7 | 12 | 93% | 43 | +12.8% | 94 | +19.2% | -76% | 0.59 | 0.48 | +48.5% | 0.90 | 35% | +18.2% / +16.6% | SMCI: +15.8%, Sharpe 0.54 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 34 | +10.2% | 64 | +19.1% | -77% | 0.59 | 0.47 | +50.7% | 0.93 | 25% | +17.6% / +15.3% | VKTX: +13.0%, Sharpe 0.50 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 23 | 80% | 36 | +2.5% | 44 | +2.4% | -79% | 0.31 | 0.37 | -11.4% | 0.10 | 0% | +0.6% / -2.0% | TSLA: +8.4%, Sharpe 0.43 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 80% | 33 | +3.1% | 36 | +3.1% | -73% | 0.31 | 0.39 | -12.8% | 0.07 | 15% | +1.0% / -1.9% | CELH: +2.0%, Sharpe 0.30 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 40 | +21.1% | 106 | +27.0% | -69% | 0.72 | 0.79 | +16.2% | 0.56 | 50% | +26.1% / +24.7% | SE: +25.9%, Sharpe 0.70 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 35 | +14.6% | 73 | +25.9% | -62% | 0.70 | 0.79 | +8.6% | 0.46 | 45% | +24.6% / +22.6% | SE: +20.7%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 31 | 80% | 38 | +8.5% | 52 | +23.9% | -58% | 0.68 | 0.79 | +3.7% | 0.36 | 80% | +22.2% / +19.6% | APP: +17.3%, Sharpe 0.57 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 37 | 80% | 35 | +7.0% | 42 | +21.9% | -67% | 0.65 | 0.75 | +4.2% | 0.37 | 70% | +20.0% / +17.2% | NIO: +23.1%, Sharpe 0.67 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 49 | +20.9% | 95 | +26.6% | -58% | 0.71 | 0.70 | +30.4% | 0.73 | 70% | +25.5% / +23.8% | MARA: +27.6%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 34 | +15.6% | 64 | +24.8% | -72% | 0.67 | 0.65 | +30.2% | 0.73 | 50% | +23.2% / +21.0% | MARA: +18.1%, Sharpe 0.58 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 34 | 80% | 39 | +7.0% | 48 | +16.0% | -55% | 0.54 | 0.64 | -3.4% | 0.22 | 45% | +14.2% / +11.5% | MARA: +16.6%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 41 | 80% | 33 | +9.5% | 39 | +23.5% | -64% | 0.65 | 0.74 | +1.9% | 0.32 | 95% | +21.2% / +17.9% | MARA: +19.8%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 32 | +20.0% | 96 | +27.8% | -64% | 0.74 | 0.78 | +28.6% | 0.71 | 90% | +26.9% / +25.4% | SE: +21.8%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 95% | 44 | +50.5% | 152 | +40.4% | -63% | 0.89 | 0.88 | +52.3% | 0.95 | 90% | +36.9% / +35.8% | ENPH: +38.6%, Sharpe 0.90 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 47 | +26.5% | 127 | +32.5% | -47% | 0.88 | 0.96 | +32.9% | 0.78 | 100% | +31.7% / +30.4% | RKLB: +30.9%, Sharpe 0.86 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 40 | +30.7% | 110 | +39.3% | -66% | 0.84 | 0.88 | +28.4% | 0.71 | 90% | +38.0% / +36.6% | GME: +37.3%, Sharpe 0.87 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 16 | 94% | 41 | +24.8% | 108 | +31.3% | -58% | 0.78 | 0.84 | +21.9% | 0.63 | 65% | +30.4% / +29.1% | SE: +28.7%, Sharpe 0.73 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +43.8% | -60% | 0.94 | 1.10 | +4.7% | 0.36 | 100% | +39.9% / +34.2% | MARA: +33.2%, Sharpe 0.82 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 58 | 87% | 37 | +10.3% | 30 | +29.4% | -59% | 0.77 | 0.90 | +2.4% | 0.32 | 85% | +25.9% / +20.8% | MARA: +30.8%, Sharpe 0.79 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-15, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.77 | +12.1% | 0.73 |
| equal-weight universe (no costs) | +14.4% | -37% | 0.82 | 0.77 | +16.4% | 1.16 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 49 | +8.7% | 116 | +14.9% | -36% | 0.67 | 0.60 | +24.6% | 0.88 | 95% | +14.0% / +12.7% | DVN: +12.0%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 52 | +8.8% | 112 | +15.4% | -36% | 0.69 | 0.63 | +24.4% | 0.87 | 100% | +14.6% / +13.2% | DVN: +12.5%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 20 | 80% | 48 | +3.0% | 50 | +10.6% | -26% | 0.56 | 0.66 | +4.8% | 0.31 | 85% | +8.9% / +6.3% | AVGO: +10.7%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 48 | +3.0% | 50 | +10.7% | -26% | 0.57 | 0.66 | +4.8% | 0.31 | 100% | +8.9% / +6.3% | AVGO: +10.7%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +4.9% | 84 | +11.7% | -36% | 0.55 | 0.59 | +10.9% | 0.48 | 95% | +10.5% / +8.8% | INTC: +10.2%, Sharpe 0.53 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 95% | 48 | +5.4% | 82 | +13.8% | -33% | 0.62 | 0.67 | +10.6% | 0.48 | 100% | +12.5% / +10.8% | INTC: +12.7%, Sharpe 0.61 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 23 | 80% | 46 | +2.3% | 44 | +8.9% | -29% | 0.50 | 0.66 | -2.0% | 0.06 | 100% | +6.9% / +4.1% | AVGO: +7.8%, Sharpe 0.45 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 23 | 80% | 46 | +2.3% | 43 | +8.8% | -29% | 0.49 | 0.66 | -2.2% | 0.06 | 100% | +6.9% / +4.0% | AVGO: +7.8%, Sharpe 0.46 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 47 | +8.0% | 110 | +15.3% | -29% | 0.74 | 0.69 | +20.9% | 0.90 | 100% | +14.4% / +13.1% | DVN: +13.1%, Sharpe 0.67 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 18 | 93% | 47 | +6.8% | 104 | +14.1% | -29% | 0.69 | 0.65 | +19.1% | 0.85 | 100% | +13.2% / +11.8% | DVN: +11.7%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 44 | +2.5% | 51 | +8.1% | -28% | 0.50 | 0.56 | +4.5% | 0.32 | 75% | +6.4% / +4.0% | DVN: +7.6%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 32 | 80% | 44 | +2.5% | 51 | +8.1% | -28% | 0.50 | 0.56 | +4.4% | 0.31 | 75% | +6.4% / +4.0% | DVN: +7.7%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.6% | 82 | +12.6% | -26% | 0.65 | 0.67 | +11.5% | 0.58 | 95% | +11.5% / +9.7% | META: +9.8%, Sharpe 0.53 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.6% | 80 | +12.3% | -29% | 0.64 | 0.66 | +10.9% | 0.56 | 100% | +11.1% / +9.3% | AVGO: +10.0%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 36 | 80% | 48 | +2.1% | 45 | +8.1% | -29% | 0.51 | 0.61 | +1.8% | 0.19 | 100% | +6.2% / +3.4% | AVGO: +7.5%, Sharpe 0.48 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 36 | 80% | 48 | +2.0% | 45 | +8.0% | -29% | 0.51 | 0.61 | +1.7% | 0.18 | 100% | +6.1% / +3.4% | AVGO: +7.5%, Sharpe 0.48 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 19 | 89% | 34 | +3.0% | 92 | +4.9% | -40% | 0.33 | 0.42 | -2.2% | -0.00 | 20% | +4.0% / +2.6% | GE: +3.3%, Sharpe 0.26 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 93% | 51 | +10.6% | 146 | +13.7% | -26% | 0.67 | 0.71 | +10.4% | 0.52 | 95% | +14.5% / +13.5% | DVN: +13.5%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 59 | +6.9% | 115 | +12.9% | -22% | 0.75 | 0.74 | +12.3% | 0.79 | 100% | +12.1% / +10.8% | GE: +10.2%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 44 | +6.3% | 104 | +11.4% | -30% | 0.60 | 0.56 | +16.7% | 0.74 | 85% | +10.5% / +9.1% | DVN: +9.7%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 44 | +7.0% | 105 | +13.6% | -28% | 0.68 | 0.63 | +19.4% | 0.84 | 100% | +12.7% / +11.3% | DVN: +11.6%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 63 | 87% | 36 | +0.8% | 28 | +5.8% | -25% | 0.40 | 0.55 | -4.4% | -0.14 | 50% | +2.7% / -1.8% | DVN: +4.4%, Sharpe 0.33 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 33 | 90% | 45 | +2.4% | 54 | +9.1% | -24% | 0.55 | 0.63 | +2.4% | 0.22 | 85% | +7.3% / +4.7% | AVGO: +8.6%, Sharpe 0.53 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.60 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.59 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.69 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.65 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.56 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.56 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.42 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.71 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.74 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.56 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.55 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.63 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -7% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +8% |
| equal-weight group | -7% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +18% |
| top5, in RS>=0.8, out RS<0.5 | -5% | +7% | +13% | +21% | +0% | +11% | +37% | +15% | +39% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | -5% | +8% | +14% | +22% | -0% | +14% | +36% | +14% | +39% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +1% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +1% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | -5% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +34% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | -4% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +34% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +2% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +2% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -8% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +22% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -8% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +19% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +0% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +0% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | -5% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +23% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -5% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +22% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +2% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +8% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +2% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +8% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -16% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | +3% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +19% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +1% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +9% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -9% | +7% | +4% | +29% | -0% | +19% | +17% | +10% | +27% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -10% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +25% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | -7% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -8% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | -8% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | +1% |

## Rockets (from 2016-12-27, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.2%/yr, max DD -34%, Sharpe 0.82 · train+val +14.8%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1928 | 53 | +4.3% | +1.8% | 4.2% | -51% | +4.1% | -0.17% (-0.26) | -0.14% (n=567) | +6.2% | -41% | 0.38 | +12.3% / 0.64 | -13.2% | +10.8% | +6.2% |
| EPS surprise>0%, reaction>=10% | 941 | 53 | +5.9% | +1.5% | 6.1% | -51% | +4.1% | +1.13% (1.09) | +1.43% (n=132) | +19.7% | -40% | 0.85 | +22.8% / 0.97 | -1.1% | +10.8% | +20.8% |
| EPS surprise>10%, reaction>=5% | 1284 | 53 | +4.7% | +1.7% | 5.1% | -51% | +4.1% | +0.49% (0.59) | -0.47% (n=273) | +12.1% | -44% | 0.60 | +21.7% / 0.95 | -24.9% | +10.8% | +10.4% |
| EPS surprise>10%, reaction>=10% | 728 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.71% (1.41) | +1.63% (n=74) | +15.2% | -45% | 0.68 | +26.0% / 1.04 | -22.7% | +10.8% | +13.4% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 234 | 57 | +9.1% | +3.6% | 7.3% | -34% | +4.1% | +3.65% (1.68) | +3.42% (n=15) | +18.7% | -25% | 0.95 | +24.8% / 1.23 | -7.7% | +10.8% | +12.5% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 166 | 58 | +9.3% | +4.2% | 8.4% | -33% | +4.1% | +1.78% (0.73) | —% (n=4) | +15.2% | -21% | 0.92 | +18.5% / 1.12 | -1.5% | +10.8% | +10.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 236 | 43 | +3.5% | -2.8% | 3.4% | -21% | +4.1% | -2.18% (-1.32) | +1.40% (n=15) | +7.4% | -20% | 0.67 | +10.7% / 0.91 | -5.8% | +10.8% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 236 | 51 | +7.0% | +0.1% | 4.7% | -28% | +4.1% | +2.43% (1.22) | +2.76% (n=15) | +14.9% | -17% | 0.94 | +19.1% / 1.15 | -2.1% | +10.8% | +10.3% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 234 | 60 | +6.8% | +5.5% | 0.4% | -34% | +4.1% | +2.28% (1.23) | +3.85% (n=15) | +14.3% | -22% | 0.90 | +19.0% / 1.17 | -4.4% | +10.8% | +11.9% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 234 | 57 | +7.3% | +3.6% | 10.3% | -34% | +4.1% | +2.37% (1.21) | +5.20% (n=15) | +15.3% | -25% | 0.88 | +19.9% / 1.11 | -5.9% | +10.8% | +11.8% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 236 | 51 | +5.6% | +0.1% | 0.4% | -28% | +4.1% | +1.43% (0.82) | +3.09% (n=15) | +12.2% | -17% | 0.93 | +15.5% / 1.14 | -1.5% | +10.8% | +9.8% |
| EPS surprise>0%, reaction>=10%, max 5 days | 955 | 50 | +0.2% | +0.0% | 0.1% | -29% | +4.1% | -4.16% (-3.86) | -2.10% (n=134) | -0.1% | -31% | 0.06 | +3.9% / 0.40 | -15.7% | +10.8% | -1.1% |
| EPS surprise>0%, reaction>=10%, max 10 days | 954 | 54 | +0.7% | +1.2% | 0.6% | -51% | +4.1% | -3.25% (-3.03) | -1.09% (n=134) | +7.2% | -27% | 0.51 | +9.1% / 0.65 | -1.2% | +10.8% | +4.0% |
| EPS surprise>0%, reaction>=10%, max 20 days | 948 | 54 | +1.7% | +1.3% | 0.8% | -51% | +4.1% | -2.43% (-2.76) | +0.41% (n=134) | +9.1% | -24% | 0.56 | +11.9% / 0.71 | -4.9% | +10.8% | +7.7% |
| jump>=8%, trail 15% | 987 | 45 | +3.9% | -2.7% | 5.2% | -52% | +2.2% | -0.31% (-0.29) | -1.34% (n=114) | +13.6% | -48% | 0.57 | +21.4% / 0.78 | -13.9% | +16.6% | +7.3% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.31% (0.26) | -1.24% (n=114) | +14.8% | -69% | 0.59 | +20.6% / 0.74 | -11.4% | +14.5% | +10.9% |
| jump>=15%, trail 15% | 534 | 42 | +4.5% | -4.9% | 6.7% | -52% | +2.2% | -0.93% (-0.65) | -4.41% (n=24) | +16.6% | -37% | 0.66 | +19.5% / 0.73 | +4.0% | +16.6% | +10.3% |
| jump>=15%, trail 25% | 531 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.52% (0.28) | -4.68% (n=24) | +13.4% | -58% | 0.54 | +18.1% / 0.66 | -7.0% | +14.5% | +5.4% |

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
| combined | all | +0.67 | -0.45 | +0.30 | +1.10 | +0.03 | -0.44 | +0.54 | +0.42 | +0.23 | -0.08 |
| combined | SPY>200d & stock>200d | +0.77 | -0.44 | +0.03 | +0.93 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.05 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +1.03 | -0.21 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.06 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.96 | -0.06 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.48 | +0.81 | +0.29 |
| combined | score>=70 & SPY>200d & stock>200d | +0.45 | +0.65 | +0.45 | +1.15 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.15 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.08 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.13 |
| baseline_random | all | +1.30 | +0.02 | +0.60 | +0.81 | +0.14 | -0.29 | +0.55 | +0.45 | +0.33 | +0.13 |
| baseline_random | SPY>200d & stock>200d | +1.48 | -0.26 | +0.43 | +1.09 | +0.13 | -0.78 | +0.30 | +0.40 | +0.20 | +0.06 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.47 | +0.05 | +0.53 | +1.37 | -0.28 | -0.80 | +0.47 | +0.51 | +0.37 | -0.05 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +1.25 | +0.23 | +0.64 | +1.20 | -0.27 | -0.73 | +0.55 | +0.61 | +0.58 | -0.08 |