# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-03-24, out-of-sample (OOS) from 2025-01-23. Setups invalidated at the next open (skipped): 1223.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +14.1%/yr, max DD -34%, Sharpe 0.8 · train+val Sharpe 0.82 · OOS +11.3%/yr, Sharpe 0.69

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 76.9 | 87% | 23 | +0.41 | +15.3% | -60% | 0.63 | 0.90 | +3.4% | 0.26 | — |
| random picks, trend filter | 69.8 | 79% | 23 | +0.46 | +21.1% | -51% | 0.84 | 1.16 | -2.1% | 0.09 | — |
| RS leaders, trend filter | 74.7 | 68% | 23 | +0.45 | +23.1% | -44% | 0.81 | 1.05 | -7.5% | -0.02 | 90% |
| RS leaders near 52w high | 65.3 | 76% | 23 | +0.41 | +20.8% | -47% | 0.78 | 0.89 | -8.4% | -0.03 | 97% |
| signals score>=70, trend | 47.9 | 61% | 20 | +0.25 | +8.7% | -35% | 0.51 | 0.72 | -8.0% | -0.26 | 12% |
| signals score>=70, trend, RS top 20% | 42.0 | 49% | 22 | +0.51 | +18.9% | -33% | 0.89 | 1.03 | +4.2% | 0.30 | 90% |
| signals, trend, RS top 20% | 76.9 | 78% | 22 | +0.67 | +38.4% | -48% | 1.11 | 1.30 | +12.0% | 0.47 | 97% |
| signals, trend, RS top 20%, near 52w high | 74.1 | 78% | 22 | +0.52 | +28.4% | -34% | 1.00 | 1.18 | +11.1% | 0.45 | 100% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +23.1% / 0.81 | +19.3% / 0.72 | +13.9% / 0.57 |
| RS leaders near 52w high | +20.8% / 0.78 | +17.4% / 0.69 | +11.6% / 0.52 |
| signals score>=70, trend | +8.7% / 0.51 | +5.7% / 0.38 | +1.8% / 0.20 |
| signals score>=70, trend, RS top 20% | +18.9% / 0.89 | +16.2% / 0.79 | +12.5% / 0.64 |
| signals, trend, RS top 20% | +38.4% / 1.11 | +33.3% / 1.00 | +25.4% / 0.83 |
| signals, trend, RS top 20%, near 52w high | +28.4% / 1.00 | +23.1% / 0.85 | +15.7% / 0.65 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +11.9% | -36% | 0.66 | -0.09 |
| random picks, trend filter | +11.8% | -33% | 0.68 | 0.09 |
| RS leaders, trend filter | +18.9% | -32% | 0.90 | 0.03 |
| RS leaders near 52w high | +12.6% | -33% | 0.63 | -0.09 |
| signals score>=70, trend | +12.4% | -28% | 0.78 | -0.11 |
| signals score>=70, trend, RS top 20% | +15.7% | -27% | 0.95 | 0.24 |
| signals, trend, RS top 20% | +17.1% | -36% | 0.83 | 0.57 |
| signals, trend, RS top 20%, near 52w high | +19.0% | -24% | 0.91 | 0.35 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6464 | 16 | +0.247 | -1.11 | 0.99 | -0.319 (-3.99) | 3.2% | 1442 | +0.022 |
| breakout | fixed | SPY>200d & stock>200d | 5116 | 16 | +0.192 | -1.12 | 0.29 | -0.225 (-3.14) | 2.9% | 1159 | +0.029 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2127 | 17 | +0.367 | -1.08 | 1.07 | -0.196 (-1.82) | 5.3% | 503 | +0.460 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1732 | 18 | +0.402 | -1.08 | 1.05 | -0.089 (-0.77) | 4.2% | 380 | +0.690 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 736 | 22 | +0.449 | -1.00 | 2.13 | +0.050 (0.34) | 6.0% | 135 | +0.309 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 450 | 23 | +0.558 | -0.98 | 2.35 | +0.073 (0.36) | 7.8% | 91 | +0.414 |
| momentum | fixed | all | 5369 | 21 | +0.235 | -1.04 | 1.55 | -0.295 (-4.12) | 3.5% | 1203 | +0.065 |
| momentum | fixed | SPY>200d & stock>200d | 4737 | 22 | +0.268 | -1.04 | 1.57 | -0.109 (-1.72) | 3.4% | 1084 | +0.101 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1925 | 22 | +0.352 | -1.02 | 1.92 | -0.099 (-1.21) | 6.1% | 456 | +0.249 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1586 | 22 | +0.360 | -1.04 | 1.86 | -0.016 (-0.18) | 4.4% | 363 | +0.235 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 157 | 22 | +0.476 | -0.92 | 1.69 | +0.223 (0.80) | 12.1% | 40 | +0.749 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 97 | 25 | +0.715 | -0.89 | 1.81 | +0.243 (0.70) | 15.5% | 27 | +0.911 |
| combined | fixed | all | 8171 | 19 | +0.243 | -1.08 | 1.29 | -0.308 (-4.78) | 3.3% | 1811 | +0.120 |
| combined | fixed | SPY>200d & stock>200d | 6725 | 19 | +0.205 | -1.08 | 0.58 | -0.193 (-3.37) | 3.0% | 1513 | +0.109 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2805 | 20 | +0.380 | -1.05 | 1.67 | -0.131 (-1.61) | 5.3% | 663 | +0.490 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2307 | 20 | +0.383 | -1.05 | 1.63 | -0.034 (-0.42) | 4.2% | 509 | +0.599 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 814 | 22 | +0.466 | -0.98 | 1.91 | +0.027 (0.20) | 6.6% | 160 | +0.313 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 497 | 23 | +0.565 | -0.96 | 2.06 | +0.017 (0.09) | 8.6% | 107 | +0.424 |
| baseline_random | fixed | all | 17894 | 24 | +0.312 | -1.02 | 4.64 | — (—) | 4.9% | 4075 | +0.237 |
| baseline_random | fixed | SPY>200d & stock>200d | 11236 | 23 | +0.290 | -1.05 | 2.86 | — (—) | 3.5% | 2523 | +0.163 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4604 | 22 | +0.304 | -1.04 | 3.00 | — (—) | 5.9% | 1110 | +0.178 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3133 | 23 | +0.372 | -1.06 | 2.40 | — (—) | 3.9% | 694 | +0.243 |
| breakout | wide | all | 5207 | 33 | +0.282 | -0.95 | 2.97 | -0.149 (-2.78) | 5.5% | 1156 | +0.257 |
| breakout | wide | SPY>200d & stock>200d | 4178 | 32 | +0.291 | -0.97 | 2.10 | -0.074 (-1.37) | 5.0% | 936 | +0.273 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1776 | 34 | +0.419 | -0.93 | 2.39 | -0.092 (-1.32) | 8.9% | 422 | +0.368 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1474 | 35 | +0.462 | -0.93 | 2.84 | +0.039 (0.57) | 7.3% | 322 | +0.366 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 708 | 33 | +0.388 | -0.91 | 2.37 | -0.007 (-0.06) | 9.2% | 129 | +0.203 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 427 | 33 | +0.475 | -0.90 | 2.62 | +0.019 (0.12) | 11.7% | 87 | +0.241 |
| momentum | wide | all | 4459 | 32 | +0.247 | -0.98 | 2.48 | -0.177 (-3.08) | 4.7% | 978 | +0.158 |
| momentum | wide | SPY>200d & stock>200d | 3950 | 32 | +0.287 | -0.98 | 2.57 | -0.051 (-0.91) | 4.5% | 886 | +0.187 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1618 | 32 | +0.337 | -0.96 | 2.19 | -0.128 (-1.90) | 7.7% | 382 | +0.236 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1363 | 32 | +0.320 | -0.97 | 1.97 | -0.061 (-0.97) | 5.6% | 306 | +0.253 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 140 | 29 | +0.258 | -0.90 | 0.92 | -0.090 (-0.48) | 14.3% | 37 | +0.492 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 82 | 30 | +0.427 | -0.88 | 1.18 | -0.071 (-0.29) | 19.5% | 25 | +0.626 |
| combined | wide | all | 6218 | 33 | +0.267 | -0.97 | 2.86 | -0.167 (-3.30) | 5.1% | 1369 | +0.218 |
| combined | wide | SPY>200d & stock>200d | 5182 | 33 | +0.287 | -0.98 | 2.16 | -0.076 (-1.58) | 4.7% | 1163 | +0.224 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2242 | 33 | +0.367 | -0.95 | 2.33 | -0.115 (-1.80) | 8.2% | 538 | +0.312 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1873 | 34 | +0.385 | -0.95 | 2.59 | -0.003 (-0.05) | 6.5% | 413 | +0.317 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 771 | 32 | +0.373 | -0.90 | 1.96 | -0.042 (-0.42) | 9.2% | 150 | +0.251 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 460 | 33 | +0.454 | -0.89 | 2.12 | -0.060 (-0.43) | 12.2% | 100 | +0.309 |
| baseline_random | wide | all | 12459 | 35 | +0.295 | -0.95 | 4.93 | — (—) | 6.2% | 2767 | +0.254 |
| baseline_random | wide | SPY>200d & stock>200d | 8153 | 34 | +0.287 | -0.98 | 3.38 | — (—) | 4.7% | 1839 | +0.178 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3455 | 33 | +0.307 | -0.98 | 3.45 | — (—) | 7.9% | 817 | +0.211 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2533 | 33 | +0.351 | -0.98 | 2.84 | — (—) | 5.1% | 558 | +0.260 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +14.1%/yr, max DD -34%, Sharpe 0.8 · train+val Sharpe 0.82 · OOS +11.3%/yr, Sharpe 0.69

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 47.0 | 88% | 23 | +0.23 | +5.9% | -33% | 0.44 | 0.54 | +9.4% | 0.64 | — |
| random picks, trend filter | 37.1 | 77% | 23 | +0.23 | +4.4% | -31% | 0.39 | 0.38 | +9.7% | 0.78 | — |
| RS leaders, trend filter | 43.1 | 76% | 21 | +0.12 | +4.5% | -30% | 0.33 | 0.38 | +2.4% | 0.22 | 70% |
| RS leaders near 52w high | 43.2 | 75% | 21 | +0.10 | +5.0% | -26% | 0.36 | 0.43 | +0.7% | 0.14 | 70% |
| signals score>=70, trend | 14.7 | 35% | 22 | +0.21 | +2.3% | -16% | 0.29 | 0.31 | +1.9% | 0.20 | 38% |
| signals score>=70, trend, RS top 20% | 10.8 | 25% | 21 | +0.26 | +1.7% | -19% | 0.25 | 0.29 | +1.4% | 0.18 | 0% |
| signals, trend, RS top 20% | 40.7 | 78% | 21 | +0.29 | +5.9% | -30% | 0.44 | 0.50 | +4.2% | 0.30 | 75% |
| signals, trend, RS top 20%, near 52w high | 42.2 | 78% | 21 | +0.32 | +6.6% | -33% | 0.49 | 0.57 | +4.1% | 0.30 | 78% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +4.5% / 0.33 | +1.4% / 0.17 | -3.2% / -0.07 |
| RS leaders near 52w high | +5.0% / 0.36 | +1.8% / 0.19 | -3.5% / -0.09 |
| signals score>=70, trend | +2.3% / 0.29 | +1.0% / 0.15 | -1.0% / -0.05 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.25 | +0.7% / 0.13 | -0.8% / -0.05 |
| signals, trend, RS top 20% | +5.9% / 0.44 | +2.6% / 0.24 | -2.1% / -0.05 |
| signals, trend, RS top 20%, near 52w high | +6.6% / 0.49 | +3.3% / 0.29 | -1.5% / -0.01 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +8.1% | -22% | 0.62 | 1.35 |
| random picks, trend filter | +5.2% | -24% | 0.47 | 0.92 |
| RS leaders, trend filter | +11.8% | -21% | 0.74 | 0.16 |
| RS leaders near 52w high | +8.6% | -18% | 0.58 | -0.00 |
| signals score>=70, trend | +2.0% | -16% | 0.27 | 0.61 |
| signals score>=70, trend, RS top 20% | +2.3% | -17% | 0.34 | 0.47 |
| signals, trend, RS top 20% | +7.5% | -21% | 0.55 | 0.43 |
| signals, trend, RS top 20%, near 52w high | +6.9% | -27% | 0.52 | 0.55 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2271 | 17 | +0.035 | -1.17 | -0.47 | -0.428 (-3.38) | 0.2% | 457 | -0.163 |
| breakout | fixed | SPY>200d & stock>200d | 1862 | 16 | -0.040 | -1.18 | -0.52 | -0.265 (-2.23) | 0.1% | 383 | -0.176 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 760 | 18 | +0.244 | -1.12 | 1.22 | +0.042 (0.19) | 0.1% | 156 | +0.181 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 712 | 18 | +0.269 | -1.12 | 1.31 | +0.080 (0.37) | 0.1% | 151 | +0.225 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 157 | 21 | +0.150 | -1.02 | 0.83 | -0.071 (-0.25) | 0.0% | 26 | +0.490 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 20 | +0.158 | -1.01 | 0.79 | -0.167 (-0.50) | 0.0% | 14 | +0.586 |
| momentum | fixed | all | 2188 | 22 | +0.152 | -1.10 | 0.92 | -0.277 (-2.86) | 0.1% | 458 | +0.086 |
| momentum | fixed | SPY>200d & stock>200d | 1953 | 22 | +0.185 | -1.10 | 0.69 | -0.121 (-1.35) | 0.1% | 421 | +0.150 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 837 | 22 | +0.205 | -1.07 | 0.11 | -0.243 (-2.17) | 0.0% | 178 | +0.182 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 794 | 22 | +0.192 | -1.08 | -0.04 | -0.237 (-2.11) | 0.0% | 172 | +0.230 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.122 (-0.18) | 0.0% | 6 | -1.113 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | -0.075 (-0.07) | 0.0% | 3 | -1.108 |
| combined | fixed | all | 3099 | 19 | +0.090 | -1.12 | -0.05 | -0.367 (-3.84) | 0.2% | 622 | -0.037 |
| combined | fixed | SPY>200d & stock>200d | 2648 | 19 | +0.054 | -1.13 | -0.41 | -0.225 (-2.67) | 0.1% | 537 | -0.006 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1132 | 20 | +0.188 | -1.08 | 0.13 | -0.204 (-1.91) | 0.0% | 229 | +0.106 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1072 | 20 | +0.182 | -1.09 | 0.20 | -0.171 (-1.64) | 0.0% | 222 | +0.148 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 171 | 21 | +0.164 | -1.02 | 0.93 | -0.054 (-0.20) | 0.0% | 32 | +0.190 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 21 | +0.239 | -1.00 | 1.07 | -0.069 (-0.21) | 0.0% | 17 | +0.287 |
| baseline_random | fixed | all | 7308 | 25 | +0.281 | -1.06 | 4.00 | — (—) | 0.7% | 1415 | +0.379 |
| baseline_random | fixed | SPY>200d & stock>200d | 4755 | 23 | +0.240 | -1.08 | 2.47 | — (—) | 0.2% | 950 | +0.248 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1895 | 24 | +0.259 | -1.09 | 2.16 | — (—) | 0.2% | 402 | +0.120 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1681 | 24 | +0.279 | -1.10 | 2.05 | — (—) | 0.1% | 349 | +0.195 |
| breakout | wide | all | 1936 | 33 | +0.169 | -1.00 | 1.45 | -0.228 (-3.05) | 0.3% | 381 | +0.164 |
| breakout | wide | SPY>200d & stock>200d | 1590 | 33 | +0.187 | -1.00 | 1.50 | -0.073 (-0.99) | 0.2% | 321 | +0.205 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 673 | 33 | +0.249 | -0.97 | 1.17 | -0.083 (-0.94) | 0.0% | 134 | +0.204 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 635 | 33 | +0.256 | -0.96 | 1.31 | -0.044 (-0.47) | 0.0% | 129 | +0.255 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 157 | 32 | +0.172 | -0.92 | 0.65 | -0.176 (-0.88) | 0.0% | 26 | +0.544 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 103 | 32 | +0.290 | -0.92 | 1.11 | -0.105 (-0.47) | 0.0% | 14 | +0.749 |
| momentum | wide | all | 1855 | 32 | +0.179 | -1.02 | 1.76 | -0.208 (-2.89) | 0.1% | 380 | +0.174 |
| momentum | wide | SPY>200d & stock>200d | 1654 | 33 | +0.222 | -1.02 | 1.90 | -0.043 (-0.66) | 0.1% | 351 | +0.214 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 720 | 34 | +0.243 | -0.99 | 1.25 | -0.091 (-1.21) | 0.0% | 155 | +0.089 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 683 | 34 | +0.252 | -0.99 | 1.48 | -0.031 (-0.38) | 0.0% | 151 | +0.131 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 29 | +0.001 | -0.91 | 0.30 | -0.034 (-0.08) | 0.0% | 6 | -0.553 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 38 | +0.672 | -0.62 | 0.86 | +0.053 (0.08) | 0.0% | 3 | -0.816 |
| combined | wide | all | 2449 | 33 | +0.171 | -1.01 | 1.55 | -0.232 (-3.50) | 0.3% | 477 | +0.186 |
| combined | wide | SPY>200d & stock>200d | 2102 | 33 | +0.185 | -1.02 | 1.52 | -0.086 (-1.50) | 0.1% | 421 | +0.216 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 919 | 34 | +0.251 | -0.99 | 1.38 | -0.064 (-0.92) | 0.0% | 185 | +0.121 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 872 | 33 | +0.256 | -0.99 | 1.51 | -0.014 (-0.21) | 0.0% | 180 | +0.164 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 170 | 32 | +0.175 | -0.91 | 0.85 | -0.142 (-0.75) | 0.0% | 32 | +0.339 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 109 | 32 | +0.327 | -0.92 | 1.24 | -0.090 (-0.41) | 0.0% | 17 | +0.473 |
| baseline_random | wide | all | 5212 | 37 | +0.289 | -0.96 | 5.00 | — (—) | 1.0% | 1007 | +0.357 |
| baseline_random | wide | SPY>200d & stock>200d | 3497 | 35 | +0.254 | -0.99 | 3.28 | — (—) | 0.2% | 711 | +0.253 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1495 | 35 | +0.275 | -1.00 | 2.54 | — (—) | 0.1% | 308 | +0.137 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1361 | 34 | +0.257 | -1.00 | 2.08 | — (—) | 0.1% | 276 | +0.146 |

## Momentum rotation — universe: all (from 2018-03-08, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.78 | +11.3% | 0.69 |
| equal-weight universe (no costs) | +24.4% | -42% | 0.96 | 1.01 | +16.7% | 0.73 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 11 | 93% | 42 | +18.1% | 110 | +14.9% | -80% | 0.53 | 0.42 | +41.9% | 0.84 | 30% | +14.1% / +12.9% | SE: +20.0%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 15 | 92% | 34 | +20.4% | 77 | +28.5% | -68% | 0.71 | 0.79 | +8.0% | 0.46 | 80% | +27.2% / +25.4% | SE: +23.1%, Sharpe 0.65 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 37 | +5.2% | 48 | +7.3% | -74% | 0.40 | 0.61 | -28.9% | -0.26 | 10% | +5.6% / +3.1% | MARA: +3.8%, Sharpe 0.32 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 80% | 34 | +3.6% | 39 | +6.4% | -71% | 0.38 | 0.53 | -21.6% | -0.11 | 5% | +4.5% / +1.7% | CELH: +12.0%, Sharpe 0.48 |
| top5, in RS>=0.8, out RS<0.7 | 12 | 93% | 44 | +13.4% | 94 | +18.2% | -76% | 0.58 | 0.50 | +40.1% | 0.82 | 45% | +17.1% / +15.6% | SMCI: +14.8%, Sharpe 0.53 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 35 | +10.0% | 64 | +17.4% | -77% | 0.56 | 0.48 | +38.8% | 0.82 | 30% | +15.9% / +13.8% | VKTX: +11.7%, Sharpe 0.48 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 23 | 80% | 37 | +2.6% | 44 | +2.4% | -79% | 0.31 | 0.42 | -16.1% | 0.01 | 10% | +0.6% / -2.0% | TSLA: +8.4%, Sharpe 0.42 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 80% | 33 | +2.9% | 36 | +2.9% | -73% | 0.31 | 0.42 | -17.4% | -0.02 | 20% | +0.9% / -2.0% | CELH: +1.8%, Sharpe 0.29 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 41 | +21.1% | 107 | +26.3% | -69% | 0.71 | 0.79 | +13.4% | 0.52 | 55% | +25.4% / +24.0% | SE: +25.1%, Sharpe 0.69 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 35 | +14.3% | 73 | +23.9% | -62% | 0.67 | 0.78 | +3.3% | 0.39 | 65% | +22.6% / +20.7% | SE: +19.8%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 31 | 80% | 38 | +8.5% | 52 | +23.5% | -58% | 0.67 | 0.79 | +2.6% | 0.34 | 85% | +21.8% / +19.4% | APP: +16.9%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 37 | 80% | 35 | +6.9% | 43 | +21.8% | -67% | 0.65 | 0.76 | +2.5% | 0.34 | 85% | +19.9% / +17.1% | NIO: +22.9%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 50 | +18.9% | 95 | +29.3% | -60% | 0.74 | 0.78 | +22.6% | 0.64 | 85% | +28.2% / +26.6% | MARA: +24.1%, Sharpe 0.67 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 34 | +15.5% | 64 | +23.6% | -72% | 0.65 | 0.67 | +21.4% | 0.62 | 60% | +22.1% / +19.8% | MARA: +16.9%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 34 | 80% | 40 | +6.9% | 48 | +15.6% | -55% | 0.54 | 0.66 | -6.7% | 0.16 | 35% | +13.8% / +11.2% | MARA: +16.2%, Sharpe 0.55 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 41 | 80% | 34 | +9.4% | 39 | +23.2% | -64% | 0.65 | 0.76 | -1.6% | 0.25 | 90% | +21.0% / +17.7% | MARA: +19.5%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 33 | +20.1% | 97 | +26.3% | -64% | 0.72 | 0.80 | +16.9% | 0.57 | 70% | +25.4% / +23.3% | SE: +20.5%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 95% | 44 | +51.1% | 152 | +38.3% | -63% | 0.86 | 0.90 | +36.1% | 0.79 | 80% | +34.8% / +33.8% | ENPH: +36.5%, Sharpe 0.87 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 49 | +26.7% | 128 | +32.0% | -47% | 0.87 | 0.97 | +27.4% | 0.71 | 95% | +31.1% / +29.8% | RKLB: +30.6%, Sharpe 0.86 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 41 | +30.8% | 110 | +38.5% | -66% | 0.83 | 0.89 | +23.4% | 0.65 | 100% | +37.3% / +35.9% | GME: +36.6%, Sharpe 0.86 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 16 | 94% | 41 | +24.8% | 109 | +30.5% | -58% | 0.77 | 0.85 | +17.1% | 0.57 | 80% | +29.6% / +28.3% | SE: +27.9%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +42.9% | -60% | 0.93 | 1.12 | -4.2% | 0.20 | 100% | +39.0% / +33.4% | MARA: +32.3%, Sharpe 0.81 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 59 | 87% | 38 | +10.3% | 30 | +29.2% | -59% | 0.76 | 0.93 | -3.3% | 0.22 | 95% | +25.7% / +20.6% | MARA: +30.6%, Sharpe 0.79 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-08, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.78 | +11.3% | 0.69 |
| equal-weight universe (no costs) | +14.4% | -37% | 0.82 | 0.76 | +16.1% | 1.14 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 49 | +8.8% | 115 | +15.2% | -36% | 0.68 | 0.62 | +22.9% | 0.83 | 95% | +14.3% / +13.1% | DVN: +12.0%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 11 | 94% | 51 | +8.7% | 110 | +15.4% | -36% | 0.69 | 0.64 | +22.7% | 0.83 | 95% | +14.5% / +13.2% | DVN: +12.4%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 47 | +2.9% | 49 | +9.8% | -26% | 0.53 | 0.63 | +3.1% | 0.25 | 85% | +8.1% / +5.5% | AVGO: +9.8%, Sharpe 0.55 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 48 | +2.9% | 49 | +9.8% | -26% | 0.53 | 0.63 | +3.2% | 0.25 | 90% | +8.1% / +5.5% | AVGO: +9.8%, Sharpe 0.55 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +4.7% | 84 | +10.9% | -36% | 0.53 | 0.56 | +9.0% | 0.43 | 95% | +9.8% / +8.1% | INTC: +9.1%, Sharpe 0.49 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 95% | 48 | +5.3% | 82 | +13.0% | -33% | 0.59 | 0.65 | +8.7% | 0.42 | 100% | +11.8% / +10.0% | INTC: +11.5%, Sharpe 0.57 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 23 | 80% | 46 | +2.2% | 44 | +8.1% | -29% | 0.46 | 0.64 | -4.1% | -0.02 | 100% | +6.2% / +3.3% | AVGO: +6.9%, Sharpe 0.42 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 46 | +2.2% | 43 | +8.0% | -29% | 0.46 | 0.63 | -4.3% | -0.02 | 100% | +6.0% / +3.2% | AVGO: +7.0%, Sharpe 0.42 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 46 | +7.8% | 109 | +14.4% | -29% | 0.70 | 0.66 | +19.4% | 0.85 | 100% | +13.5% / +12.1% | DVN: +12.2%, Sharpe 0.63 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 18 | 94% | 47 | +6.8% | 105 | +13.4% | -29% | 0.67 | 0.63 | +17.1% | 0.78 | 100% | +12.5% / +11.2% | DVN: +11.1%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 44 | +2.4% | 51 | +7.2% | -28% | 0.46 | 0.52 | +2.8% | 0.24 | 80% | +5.6% / +3.2% | DVN: +6.7%, Sharpe 0.44 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 32 | 80% | 44 | +2.4% | 51 | +7.3% | -27% | 0.47 | 0.53 | +2.7% | 0.23 | 85% | +5.7% / +3.3% | DVN: +6.8%, Sharpe 0.45 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.4% | 82 | +11.8% | -26% | 0.61 | 0.63 | +10.1% | 0.53 | 100% | +10.6% / +8.8% | META: +8.9%, Sharpe 0.50 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.4% | 80 | +11.4% | -29% | 0.60 | 0.62 | +9.5% | 0.51 | 100% | +10.2% / +8.4% | AVGO: +9.1%, Sharpe 0.51 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 36 | 80% | 48 | +1.9% | 45 | +7.2% | -29% | 0.47 | 0.56 | +0.5% | 0.13 | 90% | +5.4% / +2.7% | AVGO: +6.6%, Sharpe 0.44 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 36 | 80% | 48 | +1.9% | 45 | +7.2% | -29% | 0.46 | 0.56 | +0.4% | 0.12 | 95% | +5.3% / +2.6% | AVGO: +6.6%, Sharpe 0.44 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 19 | 90% | 34 | +3.0% | 92 | +4.3% | -40% | 0.30 | 0.41 | -4.4% | -0.10 | 30% | +3.4% / +2.1% | GE: +2.7%, Sharpe 0.23 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 93% | 51 | +10.6% | 146 | +13.3% | -26% | 0.65 | 0.72 | +7.9% | 0.43 | 95% | +14.2% / +13.1% | DVN: +13.2%, Sharpe 0.64 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 54 | +6.4% | 114 | +12.0% | -23% | 0.71 | 0.68 | +12.3% | 0.79 | 100% | +11.1% / +9.9% | GE: +9.3%, Sharpe 0.58 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 44 | +6.3% | 105 | +10.8% | -30% | 0.57 | 0.54 | +14.6% | 0.67 | 85% | +9.9% / +8.5% | DVN: +9.2%, Sharpe 0.51 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 44 | +6.9% | 106 | +12.9% | -28% | 0.65 | 0.61 | +17.3% | 0.77 | 95% | +12.0% / +10.7% | DVN: +11.1%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 63 | 87% | 36 | +0.8% | 28 | +5.5% | -25% | 0.38 | 0.54 | -5.4% | -0.19 | 35% | +2.4% / -2.1% | DVN: +4.1%, Sharpe 0.31 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 34 | 90% | 45 | +2.4% | 54 | +8.9% | -24% | 0.54 | 0.63 | +0.8% | 0.14 | 90% | +7.1% / +4.5% | AVGO: +8.4%, Sharpe 0.52 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.62 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.63 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.56 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.65 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.52 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.53 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.62 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.56 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.56 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.41 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.72 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.54 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.54 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.63 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -7% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +8% |
| equal-weight group | -6% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +18% |
| top5, in RS>=0.8, out RS<0.5 | -6% | +14% | +12% | +21% | +0% | +11% | +37% | +15% | +35% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | -6% | +14% | +12% | +22% | -0% | +14% | +36% | +14% | +35% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | -2% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +3% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | -2% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +3% |
| top5, in RS>=0.8, out RS<0.7 | -8% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +31% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | -8% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +31% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | -2% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +6% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | -2% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +6% |
| top8, in RS>=0.8, out RS<0.5 | -12% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +19% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -11% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +16% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | -4% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -3% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | -4% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -3% |
| top8, in RS>=0.8, out RS<0.7 | -10% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +20% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -10% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +20% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | -2% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +6% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | -2% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +6% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -17% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | +0% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +16% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | -5% | +16% | +3% | +22% | -8% | +18% | +38% | +20% | +8% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -11% | +7% | +4% | +29% | -0% | +19% | +17% | +10% | +24% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -12% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +22% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | -9% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -8% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | -8% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | -0% |

## Rockets (from 2016-12-19, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.3%/yr, max DD -34%, Sharpe 0.83 · train+val +14.9%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1928 | 53 | +4.3% | +1.8% | 4.2% | -51% | +4.1% | -0.25% (-0.37) | -0.14% (n=567) | +6.2% | -41% | 0.38 | +12.3% / 0.64 | -8.5% | +15.0% | +6.2% |
| EPS surprise>0%, reaction>=10% | 941 | 53 | +5.9% | +1.5% | 6.1% | -51% | +4.1% | +0.98% (0.95) | +1.43% (n=132) | +19.7% | -40% | 0.85 | +23.5% / 1.00 | +2.5% | +15.0% | +20.8% |
| EPS surprise>10%, reaction>=5% | 1284 | 53 | +4.7% | +1.7% | 5.1% | -51% | +4.1% | +0.47% (0.56) | -0.47% (n=273) | +12.1% | -44% | 0.60 | +21.7% / 0.95 | -19.5% | +15.0% | +10.4% |
| EPS surprise>10%, reaction>=10% | 728 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.70% (1.40) | +1.63% (n=74) | +15.2% | -45% | 0.68 | +25.7% / 1.03 | -22.7% | +15.0% | +13.4% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 234 | 57 | +9.1% | +3.6% | 7.3% | -34% | +4.1% | +3.65% (1.68) | +3.42% (n=15) | +18.7% | -25% | 0.95 | +25.7% / 1.28 | -7.6% | +15.0% | +12.5% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 166 | 58 | +9.3% | +4.2% | 8.4% | -33% | +4.1% | +1.78% (0.73) | —% (n=4) | +15.2% | -21% | 0.92 | +19.5% / 1.19 | -1.4% | +15.0% | +10.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 236 | 43 | +3.5% | -2.8% | 3.4% | -21% | +4.1% | -2.18% (-1.32) | +1.40% (n=15) | +7.4% | -20% | 0.67 | +10.7% / 0.91 | -5.8% | +15.0% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 236 | 51 | +7.0% | +0.1% | 4.7% | -28% | +4.1% | +2.43% (1.22) | +2.76% (n=15) | +14.9% | -17% | 0.94 | +19.6% / 1.18 | -2.1% | +15.0% | +10.3% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 234 | 60 | +6.8% | +5.5% | 0.4% | -34% | +4.1% | +2.28% (1.23) | +3.85% (n=15) | +14.3% | -22% | 0.90 | +19.9% / 1.22 | -4.4% | +15.0% | +11.9% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 234 | 57 | +7.3% | +3.6% | 10.3% | -34% | +4.1% | +2.37% (1.21) | +5.20% (n=15) | +15.3% | -25% | 0.88 | +20.8% / 1.16 | -5.9% | +15.0% | +11.8% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 236 | 51 | +5.6% | +0.1% | 0.4% | -28% | +4.1% | +1.43% (0.82) | +3.09% (n=15) | +12.2% | -17% | 0.93 | +16.1% / 1.18 | -1.5% | +15.0% | +9.8% |
| EPS surprise>0%, reaction>=10%, max 5 days | 954 | 50 | +0.2% | +0.0% | 0.1% | -29% | +4.1% | -4.33% (-4.02) | -2.10% (n=134) | -0.4% | -31% | 0.03 | +3.9% / 0.40 | -17.1% | +15.0% | -1.4% |
| EPS surprise>0%, reaction>=10%, max 10 days | 954 | 54 | +0.7% | +1.2% | 0.6% | -51% | +4.1% | -3.45% (-3.24) | -1.09% (n=134) | +7.2% | -27% | 0.51 | +9.2% / 0.65 | -1.1% | +15.0% | +4.0% |
| EPS surprise>0%, reaction>=10%, max 20 days | 942 | 54 | +1.7% | +1.3% | 0.9% | -51% | +4.1% | -2.62% (-3.00) | -0.24% (n=132) | +8.0% | -26% | 0.50 | +12.0% / 0.71 | -8.0% | +15.0% | +6.5% |
| jump>=8%, trail 15% | 988 | 45 | +3.8% | -2.7% | 5.2% | -52% | +2.2% | -0.59% (-0.56) | -1.34% (n=114) | +13.4% | -48% | 0.56 | +21.7% / 0.78 | -16.4% | +27.7% | +7.1% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.08% (0.07) | -1.24% (n=114) | +14.6% | -69% | 0.58 | +21.5% / 0.76 | -10.7% | +23.9% | +10.7% |
| jump>=15%, trail 15% | 535 | 42 | +4.5% | -5.0% | 6.7% | -52% | +2.2% | -1.18% (-0.82) | -4.41% (n=24) | +16.4% | -37% | 0.66 | +19.9% / 0.75 | +3.3% | +27.7% | +10.2% |
| jump>=15%, trail 25% | 532 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.33% (0.18) | -4.68% (n=24) | +13.3% | -58% | 0.54 | +18.7% / 0.67 | -7.1% | +23.9% | +5.3% |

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
| EPS surprise>0%, reaction>=10%, max 20 days | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| jump>=8%, trail 15% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| jump>=8%, trail 25% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy, drawdown_tolerable |
| jump>=15%, trail 15% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy |
| jump>=15%, trail 25% | ❌ | beats_random_entries_same_stocks, beats_spy_train_val, holds_in_2015_largecaps, without_top3_beats_spy, drawdown_tolerable |

## Mean R by year (all universe, fixed exit)

| group | policy | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| combined | all | +0.58 | -0.45 | +0.30 | +1.06 | +0.02 | -0.44 | +0.54 | +0.42 | +0.23 | -0.10 |
| combined | SPY>200d & stock>200d | +0.66 | -0.44 | +0.03 | +0.92 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.08 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.80 | -0.21 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.01 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.74 | -0.06 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.47 | +0.81 | +0.24 |
| combined | score>=70 & SPY>200d & stock>200d | +0.67 | +0.65 | +0.45 | +1.14 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.15 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.02 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.12 |
| baseline_random | all | +1.21 | +0.02 | +0.60 | +0.81 | +0.14 | -0.29 | +0.55 | +0.45 | +0.33 | +0.12 |
| baseline_random | SPY>200d & stock>200d | +1.26 | -0.26 | +0.43 | +1.09 | +0.13 | -0.78 | +0.30 | +0.40 | +0.20 | +0.05 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.10 | +0.06 | +0.53 | +1.37 | -0.28 | -0.80 | +0.47 | +0.51 | +0.37 | -0.09 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.92 | +0.21 | +0.64 | +1.20 | -0.27 | -0.73 | +0.55 | +0.61 | +0.58 | -0.13 |