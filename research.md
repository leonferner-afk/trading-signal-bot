# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-02, out-of-sample (OOS) from 2025-02-01. Setups invalidated at the next open (skipped): 1306.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +13.8%/yr, max DD -34%, Sharpe 0.78 · train+val Sharpe 0.8 · OOS +11.9%/yr, Sharpe 0.72

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 77.8 | 88% | 22 | +0.33 | +15.7% | -57% | 0.64 | 0.83 | -0.3% | 0.11 | — |
| random picks, trend filter | 70.0 | 77% | 20 | +0.25 | +9.2% | -41% | 0.46 | 0.70 | +1.6% | 0.18 | — |
| RS leaders, trend filter | 72.6 | 67% | 23 | +0.46 | +26.5% | -41% | 0.88 | 1.08 | +0.8% | 0.19 | 100% |
| RS leaders near 52w high | 62.8 | 76% | 24 | +0.47 | +21.4% | -46% | 0.79 | 0.98 | -0.9% | 0.15 | 95% |
| signals score>=70, trend | 47.9 | 61% | 20 | +0.23 | +7.8% | -35% | 0.48 | 0.66 | -5.2% | -0.13 | 15% |
| signals score>=70, trend, RS top 20% | 41.9 | 50% | 22 | +0.52 | +19.1% | -33% | 0.91 | 1.05 | +5.3% | 0.33 | 90% |
| signals, trend, RS top 20% | 77.5 | 78% | 22 | +0.65 | +35.0% | -48% | 1.04 | 1.19 | +23.9% | 0.70 | 97% |
| signals, trend, RS top 20%, near 52w high | 73.7 | 79% | 21 | +0.45 | +22.9% | -34% | 0.84 | 0.97 | +21.6% | 0.69 | 97% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +26.5% / 0.88 | +21.2% / 0.74 | +15.9% / 0.61 |
| RS leaders near 52w high | +21.4% / 0.79 | +14.5% / 0.60 | +9.3% / 0.44 |
| signals score>=70, trend | +7.8% / 0.48 | +4.8% / 0.34 | +0.9% / 0.16 |
| signals score>=70, trend, RS top 20% | +19.1% / 0.91 | +16.5% / 0.81 | +12.7% / 0.66 |
| signals, trend, RS top 20% | +35.0% / 1.04 | +30.0% / 0.93 | +22.3% / 0.75 |
| signals, trend, RS top 20%, near 52w high | +22.9% / 0.84 | +17.9% / 0.70 | +10.8% / 0.49 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +19.5% | -31% | 0.97 | -0.23 |
| random picks, trend filter | +20.1% | -24% | 1.03 | 0.85 |
| RS leaders, trend filter | +23.4% | -31% | 1.08 | 0.33 |
| RS leaders near 52w high | +19.4% | -32% | 0.88 | 0.47 |
| signals score>=70, trend | +12.4% | -29% | 0.78 | 0.18 |
| signals score>=70, trend, RS top 20% | +16.0% | -27% | 0.96 | 0.30 |
| signals, trend, RS top 20% | +16.8% | -36% | 0.81 | 0.74 |
| signals, trend, RS top 20%, near 52w high | +17.4% | -26% | 0.83 | 0.53 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6463 | 16 | +0.241 | -1.11 | 0.90 | -0.356 (-4.51) | 3.2% | 1411 | +0.065 |
| breakout | fixed | SPY>200d & stock>200d | 5115 | 16 | +0.185 | -1.12 | 0.13 | -0.266 (-3.67) | 2.9% | 1123 | +0.089 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2128 | 17 | +0.361 | -1.08 | 1.07 | -0.202 (-1.97) | 5.3% | 499 | +0.447 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1733 | 18 | +0.395 | -1.08 | 0.93 | -0.157 (-1.31) | 4.2% | 376 | +0.673 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 737 | 22 | +0.436 | -1.00 | 1.78 | -0.039 (-0.26) | 5.8% | 132 | +0.341 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 450 | 23 | +0.558 | -0.98 | 2.25 | +0.062 (0.30) | 7.8% | 89 | +0.441 |
| momentum | fixed | all | 5366 | 21 | +0.234 | -1.04 | 1.61 | -0.314 (-4.36) | 3.5% | 1186 | +0.088 |
| momentum | fixed | SPY>200d & stock>200d | 4728 | 22 | +0.270 | -1.04 | 1.69 | -0.122 (-1.99) | 3.4% | 1058 | +0.138 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1922 | 22 | +0.361 | -1.02 | 2.01 | -0.094 (-1.16) | 6.1% | 449 | +0.304 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1583 | 22 | +0.369 | -1.03 | 1.95 | -0.054 (-0.61) | 4.4% | 356 | +0.297 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.280 (1.04) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.349 (0.94) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8165 | 19 | +0.243 | -1.07 | 1.39 | -0.322 (-4.96) | 3.3% | 1783 | +0.157 |
| combined | fixed | SPY>200d & stock>200d | 6714 | 19 | +0.207 | -1.08 | 0.71 | -0.203 (-3.45) | 3.0% | 1474 | +0.161 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2800 | 20 | +0.396 | -1.04 | 1.85 | -0.113 (-1.44) | 5.4% | 653 | +0.532 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2302 | 21 | +0.401 | -1.05 | 1.77 | -0.064 (-0.78) | 4.2% | 501 | +0.642 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 815 | 22 | +0.455 | -0.98 | 1.56 | -0.048 (-0.36) | 6.5% | 156 | +0.349 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 497 | 23 | +0.565 | -0.96 | 1.97 | +0.006 (0.03) | 8.6% | 104 | +0.462 |
| baseline_random | fixed | all | 17686 | 25 | +0.338 | -1.02 | 4.89 | — (—) | 5.0% | 4179 | +0.222 |
| baseline_random | fixed | SPY>200d & stock>200d | 11076 | 23 | +0.315 | -1.04 | 3.14 | — (—) | 3.6% | 2520 | +0.172 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4572 | 22 | +0.324 | -1.03 | 3.20 | — (—) | 6.2% | 1117 | +0.204 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3107 | 23 | +0.388 | -1.04 | 2.96 | — (—) | 3.9% | 698 | +0.289 |
| breakout | wide | all | 5204 | 33 | +0.279 | -0.95 | 2.97 | -0.153 (-3.26) | 5.5% | 1123 | +0.287 |
| breakout | wide | SPY>200d & stock>200d | 4171 | 33 | +0.289 | -0.97 | 2.10 | -0.073 (-1.64) | 5.0% | 897 | +0.320 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1776 | 34 | +0.421 | -0.93 | 2.45 | -0.081 (-1.37) | 8.9% | 417 | +0.383 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1476 | 35 | +0.461 | -0.93 | 2.95 | +0.007 (0.11) | 7.2% | 319 | +0.372 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 707 | 33 | +0.385 | -0.91 | 2.46 | +0.018 (0.17) | 9.0% | 126 | +0.242 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 426 | 34 | +0.481 | -0.89 | 2.86 | +0.085 (0.56) | 11.7% | 85 | +0.273 |
| momentum | wide | all | 4447 | 32 | +0.249 | -0.98 | 2.52 | -0.176 (-3.21) | 4.7% | 961 | +0.183 |
| momentum | wide | SPY>200d & stock>200d | 3936 | 32 | +0.291 | -0.98 | 2.66 | -0.044 (-0.89) | 4.6% | 863 | +0.218 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1616 | 32 | +0.342 | -0.96 | 2.24 | -0.119 (-1.96) | 7.8% | 375 | +0.288 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1362 | 32 | +0.324 | -0.97 | 2.05 | -0.095 (-1.47) | 5.6% | 300 | +0.311 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.277 | -0.90 | 1.04 | -0.020 (-0.11) | 14.4% | 35 | +0.614 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 31 | +0.450 | -0.87 | 1.28 | -0.037 (-0.15) | 19.8% | 24 | +0.706 |
| combined | wide | all | 6207 | 33 | +0.265 | -0.97 | 2.89 | -0.168 (-3.75) | 5.1% | 1341 | +0.249 |
| combined | wide | SPY>200d & stock>200d | 5168 | 33 | +0.287 | -0.98 | 2.21 | -0.072 (-1.81) | 4.8% | 1126 | +0.263 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2241 | 33 | +0.369 | -0.95 | 2.38 | -0.106 (-1.97) | 8.2% | 529 | +0.349 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1874 | 34 | +0.385 | -0.95 | 2.68 | -0.038 (-0.68) | 6.5% | 408 | +0.362 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 770 | 32 | +0.372 | -0.90 | 2.08 | -0.008 (-0.08) | 9.1% | 146 | +0.302 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 459 | 33 | +0.460 | -0.89 | 2.38 | -0.001 (-0.01) | 12.2% | 97 | +0.355 |
| baseline_random | wide | all | 12358 | 36 | +0.309 | -0.95 | 5.12 | — (—) | 6.3% | 2866 | +0.245 |
| baseline_random | wide | SPY>200d & stock>200d | 8151 | 34 | +0.294 | -0.97 | 3.44 | — (—) | 4.6% | 1872 | +0.181 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3408 | 33 | +0.328 | -0.97 | 3.63 | — (—) | 8.1% | 822 | +0.259 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2499 | 34 | +0.363 | -0.98 | 3.33 | — (—) | 5.2% | 555 | +0.297 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +13.8%/yr, max DD -34%, Sharpe 0.78 · train+val Sharpe 0.8 · OOS +11.9%/yr, Sharpe 0.72

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 42.9 | 88% | 27 | +0.38 | +11.3% | -26% | 0.76 | 0.71 | +11.8% | 0.84 | — |
| random picks, trend filter | 35.2 | 76% | 26 | +0.49 | +9.7% | -21% | 0.77 | 0.94 | +2.0% | 0.21 | — |
| RS leaders, trend filter | 40.4 | 77% | 25 | +0.39 | +11.5% | -32% | 0.65 | 0.72 | +10.8% | 0.59 | 97% |
| RS leaders near 52w high | 40.4 | 76% | 24 | +0.41 | +13.1% | -24% | 0.75 | 0.66 | +19.8% | 1.00 | 95% |
| signals score>=70, trend | 14.8 | 35% | 22 | +0.21 | +2.2% | -16% | 0.28 | 0.29 | +3.5% | 0.41 | 28% |
| signals score>=70, trend, RS top 20% | 10.9 | 25% | 21 | +0.25 | +1.6% | -19% | 0.24 | 0.27 | +3.0% | 0.46 | 0% |
| signals, trend, RS top 20% | 40.6 | 79% | 21 | +0.30 | +5.8% | -30% | 0.43 | 0.45 | +9.7% | 0.62 | 57% |
| signals, trend, RS top 20%, near 52w high | 41.7 | 78% | 21 | +0.28 | +6.2% | -33% | 0.46 | 0.51 | +8.1% | 0.53 | 85% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +11.5% / 0.65 | +8.4% / 0.51 | +4.0% / 0.30 |
| RS leaders near 52w high | +13.1% / 0.75 | +9.9% / 0.59 | +5.2% / 0.36 |
| signals score>=70, trend | +2.2% / 0.28 | +0.9% / 0.14 | -1.1% / -0.07 |
| signals score>=70, trend, RS top 20% | +1.6% / 0.24 | +0.6% / 0.11 | -0.9% / -0.07 |
| signals, trend, RS top 20% | +5.8% / 0.43 | +2.6% / 0.24 | -2.0% / -0.04 |
| signals, trend, RS top 20%, near 52w high | +6.2% / 0.46 | +3.0% / 0.27 | -1.7% / -0.03 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +10.0% | -25% | 0.70 | 0.91 |
| random picks, trend filter | +3.5% | -24% | 0.33 | 0.64 |
| RS leaders, trend filter | +11.2% | -21% | 0.72 | 0.43 |
| RS leaders near 52w high | +6.8% | -20% | 0.48 | 0.19 |
| signals score>=70, trend | +2.2% | -16% | 0.29 | 0.96 |
| signals score>=70, trend, RS top 20% | +2.3% | -17% | 0.35 | 0.78 |
| signals, trend, RS top 20% | +6.4% | -21% | 0.49 | 0.55 |
| signals, trend, RS top 20%, near 52w high | +5.9% | -27% | 0.46 | 0.72 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2270 | 16 | +0.019 | -1.16 | -0.91 | -0.547 (-4.89) | 0.2% | 442 | -0.107 |
| breakout | fixed | SPY>200d & stock>200d | 1862 | 16 | -0.062 | -1.18 | -1.11 | -0.331 (-3.07) | 0.1% | 369 | -0.116 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 760 | 18 | +0.218 | -1.12 | 0.97 | +0.029 (0.14) | 0.1% | 151 | +0.251 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 712 | 18 | +0.241 | -1.12 | 1.06 | +0.089 (0.42) | 0.1% | 146 | +0.298 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 158 | 21 | +0.143 | -1.02 | 0.78 | -0.067 (-0.25) | 0.0% | 26 | +0.505 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 20 | +0.149 | -1.01 | 0.75 | -0.105 (-0.31) | 0.0% | 14 | +0.613 |
| momentum | fixed | all | 2190 | 22 | +0.148 | -1.09 | 1.22 | -0.312 (-3.12) | 0.1% | 455 | +0.096 |
| momentum | fixed | SPY>200d & stock>200d | 1948 | 22 | +0.187 | -1.10 | 1.11 | -0.056 (-0.60) | 0.1% | 409 | +0.182 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 836 | 22 | +0.209 | -1.07 | 0.46 | -0.124 (-1.11) | 0.0% | 170 | +0.213 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 793 | 22 | +0.195 | -1.08 | 0.32 | -0.096 (-0.82) | 0.0% | 164 | +0.262 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.149 (-0.22) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | +0.094 (0.09) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3098 | 19 | +0.079 | -1.12 | 0.28 | -0.409 (-4.02) | 0.2% | 613 | +0.009 |
| combined | fixed | SPY>200d & stock>200d | 2642 | 19 | +0.045 | -1.13 | 0.02 | -0.188 (-2.03) | 0.1% | 522 | +0.051 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1131 | 20 | +0.184 | -1.08 | 0.38 | -0.116 (-1.14) | 0.0% | 220 | +0.147 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1071 | 20 | +0.177 | -1.09 | 0.45 | -0.060 (-0.59) | 0.0% | 213 | +0.191 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 172 | 21 | +0.158 | -1.02 | 0.88 | -0.050 (-0.20) | 0.0% | 31 | +0.243 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 111 | 21 | +0.229 | -1.00 | 1.02 | -0.014 (-0.04) | 0.0% | 16 | +0.396 |
| baseline_random | fixed | all | 7106 | 26 | +0.345 | -1.05 | 4.83 | — (—) | 0.7% | 1429 | +0.395 |
| baseline_random | fixed | SPY>200d & stock>200d | 4662 | 24 | +0.259 | -1.08 | 2.63 | — (—) | 0.3% | 943 | +0.262 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1894 | 23 | +0.232 | -1.08 | 1.87 | — (—) | 0.4% | 416 | +0.043 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1715 | 23 | +0.203 | -1.08 | 1.44 | — (—) | 0.2% | 357 | +0.155 |
| breakout | wide | all | 1933 | 33 | +0.165 | -1.00 | 1.17 | -0.239 (-3.48) | 0.3% | 366 | +0.206 |
| breakout | wide | SPY>200d & stock>200d | 1586 | 33 | +0.185 | -1.00 | 1.22 | -0.061 (-0.97) | 0.2% | 306 | +0.251 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 671 | 33 | +0.246 | -0.98 | 0.98 | -0.068 (-0.86) | 0.0% | 128 | +0.269 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 633 | 33 | +0.252 | -0.97 | 1.14 | -0.031 (-0.36) | 0.0% | 123 | +0.324 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 158 | 32 | +0.174 | -0.92 | 0.65 | -0.153 (-0.82) | 0.0% | 26 | +0.609 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 32 | +0.289 | -0.92 | 1.11 | -0.056 (-0.26) | 0.0% | 14 | +0.839 |
| momentum | wide | all | 1851 | 32 | +0.183 | -1.02 | 1.98 | -0.167 (-2.21) | 0.1% | 376 | +0.190 |
| momentum | wide | SPY>200d & stock>200d | 1648 | 33 | +0.230 | -1.02 | 2.16 | +0.000 (0.00) | 0.1% | 342 | +0.243 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 719 | 34 | +0.246 | -0.99 | 1.41 | -0.063 (-0.86) | 0.0% | 148 | +0.150 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 682 | 34 | +0.254 | -0.99 | 1.63 | -0.008 (-0.10) | 0.0% | 144 | +0.193 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 29 | +0.072 | -0.91 | 0.41 | +0.019 (0.04) | 0.0% | 5 | -0.210 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 38 | +0.705 | -0.50 | 0.91 | +0.179 (0.24) | 0.0% | 2 | -0.574 |
| combined | wide | all | 2443 | 33 | +0.169 | -1.01 | 1.74 | -0.196 (-2.88) | 0.3% | 468 | +0.209 |
| combined | wide | SPY>200d & stock>200d | 2095 | 33 | +0.186 | -1.02 | 1.73 | -0.033 (-0.60) | 0.1% | 409 | +0.230 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 917 | 33 | +0.248 | -0.99 | 1.48 | -0.032 (-0.52) | 0.0% | 178 | +0.176 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 870 | 33 | +0.253 | -0.99 | 1.60 | +0.015 (0.22) | 0.0% | 173 | +0.220 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 171 | 32 | +0.184 | -0.91 | 0.88 | -0.118 (-0.67) | 0.0% | 31 | +0.477 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 32 | +0.327 | -0.91 | 1.23 | -0.039 (-0.18) | 0.0% | 16 | +0.663 |
| baseline_random | wide | all | 5077 | 38 | +0.317 | -0.95 | 4.89 | — (—) | 0.8% | 1011 | +0.378 |
| baseline_random | wide | SPY>200d & stock>200d | 3513 | 35 | +0.264 | -0.98 | 3.03 | — (—) | 0.3% | 718 | +0.280 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1474 | 34 | +0.229 | -1.01 | 2.27 | — (—) | 0.4% | 318 | +0.112 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1345 | 33 | +0.204 | -1.01 | 2.01 | — (—) | 0.3% | 280 | +0.205 |

## Momentum rotation — universe: all (from 2018-03-19, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.78 | +11.9% | 0.72 |
| equal-weight universe (no costs) | +24.6% | -42% | 0.96 | 1.01 | +18.4% | 0.78 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 41 | +19.6% | 112 | +18.1% | -80% | 0.57 | 0.47 | +47.0% | 0.88 | 40% | +17.2% / +15.9% | SE: +22.1%, Sharpe 0.63 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 15 | 92% | 34 | +20.3% | 78 | +27.8% | -70% | 0.70 | 0.76 | +12.9% | 0.52 | 75% | +26.5% / +24.5% | SE: +23.7%, Sharpe 0.65 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 22 | 80% | 37 | +5.3% | 46 | +8.2% | -74% | 0.41 | 0.60 | -26.0% | -0.19 | 15% | +6.4% / +3.8% | MARA: +4.6%, Sharpe 0.34 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 80% | 34 | +3.7% | 38 | +6.3% | -71% | 0.37 | 0.51 | -19.3% | -0.06 | 5% | +4.3% / +1.4% | CELH: +11.9%, Sharpe 0.47 |
| top5, in RS>=0.8, out RS<0.7 | 12 | 93% | 42 | +12.8% | 94 | +18.9% | -76% | 0.59 | 0.48 | +46.9% | 0.88 | 40% | +17.8% / +16.2% | SMCI: +15.4%, Sharpe 0.54 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 34 | +10.1% | 64 | +18.4% | -77% | 0.58 | 0.47 | +48.4% | 0.91 | 30% | +16.9% / +14.6% | VKTX: +10.4%, Sharpe 0.46 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 37 | +2.5% | 43 | +2.1% | -79% | 0.31 | 0.37 | -11.2% | 0.11 | 5% | +0.3% / -2.3% | TSLA: +8.2%, Sharpe 0.42 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 79% | 33 | +3.0% | 36 | +2.8% | -73% | 0.31 | 0.39 | -12.9% | 0.07 | 10% | +0.7% / -2.3% | CELH: +1.6%, Sharpe 0.29 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 39 | +21.0% | 106 | +26.2% | -69% | 0.71 | 0.78 | +14.2% | 0.53 | 40% | +25.3% / +23.9% | SE: +25.1%, Sharpe 0.69 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 34 | +14.3% | 73 | +24.0% | -62% | 0.67 | 0.76 | +7.7% | 0.45 | 70% | +21.9% / +20.0% | SE: +19.9%, Sharpe 0.60 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 39 | +8.3% | 50 | +23.7% | -58% | 0.67 | 0.79 | +4.0% | 0.37 | 80% | +21.9% / +19.3% | APP: +17.0%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 38 | 80% | 35 | +6.8% | 42 | +21.4% | -67% | 0.64 | 0.74 | +4.5% | 0.37 | 35% | +19.5% / +16.7% | NIO: +22.6%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 48 | +20.8% | 95 | +26.1% | -58% | 0.70 | 0.70 | +28.7% | 0.71 | 50% | +25.0% / +23.4% | MARA: +27.2%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 33 | +15.6% | 63 | +24.8% | -72% | 0.67 | 0.66 | +29.2% | 0.72 | 80% | +23.4% / +21.1% | MARA: +18.1%, Sharpe 0.58 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 35 | 80% | 39 | +6.8% | 47 | +15.8% | -55% | 0.54 | 0.64 | -3.7% | 0.21 | 35% | +13.9% / +11.2% | MARA: +16.4%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 42 | 80% | 34 | +9.3% | 38 | +23.1% | -64% | 0.65 | 0.74 | +2.0% | 0.32 | 85% | +20.8% / +17.4% | MARA: +19.3%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 32 | +20.0% | 96 | +26.7% | -64% | 0.72 | 0.76 | +26.9% | 0.69 | 95% | +25.7% / +24.3% | SE: +20.4%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 95% | 44 | +50.5% | 152 | +39.8% | -63% | 0.88 | 0.88 | +49.9% | 0.92 | 85% | +36.3% / +35.2% | ENPH: +38.0%, Sharpe 0.89 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 47 | +26.9% | 127 | +32.8% | -47% | 0.89 | 0.97 | +31.5% | 0.76 | 95% | +31.9% / +30.6% | RKLB: +31.2%, Sharpe 0.87 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 40 | +31.5% | 110 | +41.3% | -66% | 0.87 | 0.92 | +27.0% | 0.69 | 95% | +40.2% / +38.5% | GME: +39.5%, Sharpe 0.90 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 16 | 94% | 39 | +24.7% | 108 | +30.6% | -58% | 0.77 | 0.84 | +20.0% | 0.61 | 70% | +29.6% / +28.3% | SE: +27.9%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +43.2% | -60% | 0.93 | 1.10 | +3.9% | 0.34 | 100% | +39.3% / +33.7% | MARA: +32.6%, Sharpe 0.81 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 58 | 87% | 37 | +10.2% | 30 | +28.9% | -59% | 0.76 | 0.90 | +2.0% | 0.31 | 100% | +25.4% / +20.4% | MARA: +30.3%, Sharpe 0.78 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-19, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.6% | -34% | 0.76 | 0.78 | +11.9% | 0.72 |
| equal-weight universe (no costs) | +14.5% | -37% | 0.83 | 0.77 | +16.4% | 1.15 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 49 | +8.8% | 116 | +15.0% | -36% | 0.67 | 0.61 | +24.5% | 0.87 | 95% | +14.2% / +12.8% | DVN: +12.1%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 52 | +8.9% | 112 | +15.6% | -36% | 0.69 | 0.64 | +24.3% | 0.87 | 95% | +14.7% / +13.4% | DVN: +12.6%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 49 | +3.0% | 48 | +10.8% | -26% | 0.57 | 0.66 | +4.9% | 0.31 | 95% | +9.0% / +6.4% | AVGO: +10.8%, Sharpe 0.59 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 50 | +3.0% | 48 | +10.9% | -26% | 0.57 | 0.67 | +5.0% | 0.32 | 90% | +9.1% / +6.4% | AVGO: +10.9%, Sharpe 0.59 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +5.0% | 84 | +11.8% | -36% | 0.55 | 0.59 | +10.5% | 0.47 | 95% | +10.6% / +8.9% | INTC: +10.3%, Sharpe 0.53 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 95% | 48 | +5.5% | 82 | +13.9% | -33% | 0.62 | 0.68 | +10.2% | 0.46 | 100% | +12.7% / +10.9% | INTC: +12.7%, Sharpe 0.61 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 47 | +2.4% | 43 | +9.1% | -29% | 0.50 | 0.66 | -2.1% | 0.06 | 100% | +7.1% / +4.2% | AVGO: +7.9%, Sharpe 0.46 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 47 | +2.3% | 42 | +9.0% | -29% | 0.50 | 0.66 | -2.3% | 0.05 | 100% | +7.0% / +4.1% | AVGO: +8.0%, Sharpe 0.46 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 47 | +7.9% | 109 | +15.1% | -29% | 0.73 | 0.69 | +20.6% | 0.89 | 100% | +14.2% / +12.9% | DVN: +12.9%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 18 | 93% | 47 | +6.8% | 103 | +13.9% | -29% | 0.69 | 0.64 | +18.9% | 0.84 | 100% | +13.0% / +11.6% | DVN: +11.5%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 46 | +2.5% | 50 | +8.0% | -28% | 0.50 | 0.55 | +4.7% | 0.33 | 85% | +6.3% / +3.8% | DVN: +7.5%, Sharpe 0.48 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 33 | 80% | 46 | +2.5% | 50 | +8.0% | -28% | 0.50 | 0.55 | +4.6% | 0.32 | 85% | +6.3% / +3.8% | DVN: +7.5%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.5% | 81 | +12.3% | -26% | 0.64 | 0.66 | +11.0% | 0.56 | 100% | +11.2% / +9.4% | META: +9.5%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.5% | 79 | +12.0% | -29% | 0.62 | 0.65 | +10.3% | 0.54 | 100% | +10.8% / +9.0% | AVGO: +9.7%, Sharpe 0.53 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 37 | 80% | 49 | +2.0% | 44 | +7.9% | -29% | 0.50 | 0.59 | +1.8% | 0.19 | 90% | +6.0% / +3.2% | AVGO: +7.3%, Sharpe 0.47 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 37 | 80% | 49 | +2.0% | 44 | +7.8% | -29% | 0.50 | 0.59 | +1.7% | 0.18 | 95% | +5.9% / +3.1% | AVGO: +7.3%, Sharpe 0.47 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 19 | 89% | 34 | +3.0% | 92 | +4.8% | -40% | 0.33 | 0.42 | -2.7% | -0.03 | 20% | +3.9% / +2.6% | GE: +3.3%, Sharpe 0.26 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 93% | 51 | +10.6% | 146 | +13.6% | -26% | 0.67 | 0.71 | +10.2% | 0.51 | 95% | +14.5% / +13.4% | DVN: +13.5%, Sharpe 0.65 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 59 | +6.9% | 115 | +13.0% | -23% | 0.75 | 0.75 | +12.2% | 0.78 | 95% | +12.2% / +10.9% | GE: +10.3%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 45 | +6.4% | 104 | +11.5% | -30% | 0.60 | 0.56 | +16.7% | 0.74 | 90% | +10.6% / +9.2% | DVN: +9.8%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 46 | +7.1% | 105 | +13.7% | -28% | 0.68 | 0.64 | +19.2% | 0.83 | 100% | +12.8% / +11.5% | DVN: +11.8%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 63 | 87% | 36 | +0.8% | 27 | +5.9% | -25% | 0.40 | 0.55 | -4.3% | -0.13 | 40% | +2.8% / -1.8% | DVN: +4.5%, Sharpe 0.33 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 34 | 90% | 45 | +2.3% | 53 | +8.9% | -26% | 0.54 | 0.62 | +2.8% | 0.24 | 95% | +7.1% / +4.5% | AVGO: +8.4%, Sharpe 0.52 |

## Rotation: pre-registered selection (2015 large caps, train+validation only)

Gates: train+val Sharpe > SPY's, ranking beats >= 90% of random selections, CAGR without the single best stock >= SPY's, max drawdown at most 10 points worse than SPY's.

**Chosen: none — no rule set passed every gate**

| rule set | passes | train+val Sharpe | failed gates |
|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | ❌ | 0.61 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.67 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7 | ❌ | 0.59 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.68 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5 | ❌ | 0.69 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, stop -20% | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | ❌ | 0.55 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | ❌ | 0.55 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7 | ❌ | 0.66 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, stop -20% | ❌ | 0.65 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | ❌ | 0.59 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | ❌ | 0.59 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | ❌ | 0.42 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, monthly | ❌ | 0.71 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | ❌ | 0.75 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | ❌ | 0.56 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | ❌ | 0.64 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | ❌ | 0.55 | train_val_sharpe_beats_spy, ranking_beats_random, without_best_stock_beats_spy |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | ❌ | 0.62 | train_val_sharpe_beats_spy, without_best_stock_beats_spy |

Calendar-year returns (2015 large caps, 20 bps per side):

| | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| SPY | -6% | +31% | +18% | +29% | -18% | +26% | +25% | +18% | +7% |
| equal-weight group | -6% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +17% |
| top5, in RS>=0.8, out RS<0.5 | -4% | +7% | +13% | +21% | +0% | +11% | +37% | +15% | +38% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | -4% | +8% | +14% | +22% | -0% | +14% | +36% | +14% | +39% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +3% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +3% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | -3% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +33% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | -3% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +33% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +3% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +3% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -9% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +22% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -9% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +19% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | -1% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -0% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | -1% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | -7% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +22% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -7% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +22% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +1% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +9% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +1% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +9% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -16% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | +2% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +19% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +2% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +9% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -8% | +7% | +4% | +29% | -0% | +19% | +17% | +10% | +27% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -9% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +24% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | -6% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -7% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | -10% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | +1% |

## Rockets (from 2016-12-29, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.2%/yr, max DD -34%, Sharpe 0.82 · train+val +14.9%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1927 | 53 | +4.3% | +1.7% | 4.3% | -51% | +4.1% | -0.39% (-0.60) | -0.15% (n=567) | +6.2% | -41% | 0.38 | +12.2% / 0.64 | -17.3% | +15.6% | +6.2% |
| EPS surprise>0%, reaction>=10% | 940 | 53 | +5.8% | +1.5% | 6.1% | -51% | +4.1% | +0.91% (0.89) | +1.20% (n=132) | +19.6% | -40% | 0.85 | +22.8% / 0.97 | -1.1% | +15.6% | +20.7% |
| EPS surprise>10%, reaction>=5% | 1283 | 53 | +4.7% | +1.6% | 5.1% | -51% | +4.1% | +0.29% (0.37) | -0.55% (n=273) | +11.7% | -44% | 0.58 | +21.0% / 0.93 | -24.9% | +15.6% | +10.1% |
| EPS surprise>10%, reaction>=10% | 727 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.53% (1.27) | +1.37% (n=74) | +14.9% | -45% | 0.67 | +25.7% / 1.03 | -22.7% | +15.6% | +13.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 234 | 57 | +9.1% | +3.6% | 7.3% | -34% | +4.1% | +3.83% (1.76) | +3.49% (n=15) | +18.7% | -25% | 0.95 | +24.8% / 1.23 | -7.7% | +15.6% | +12.5% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 166 | 58 | +9.3% | +4.2% | 8.4% | -33% | +4.1% | +1.98% (0.81) | —% (n=4) | +15.2% | -21% | 0.92 | +18.5% / 1.11 | -1.5% | +15.6% | +10.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 236 | 43 | +3.5% | -2.8% | 3.4% | -21% | +4.1% | -2.00% (-1.24) | +1.47% (n=15) | +7.4% | -20% | 0.67 | +10.7% / 0.91 | -5.8% | +15.6% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 236 | 51 | +7.0% | +0.1% | 4.7% | -28% | +4.1% | +2.61% (1.32) | +2.83% (n=15) | +14.9% | -17% | 0.94 | +19.2% / 1.15 | -2.1% | +15.6% | +10.3% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 234 | 60 | +6.8% | +5.5% | 0.4% | -34% | +4.1% | +2.46% (1.32) | +3.91% (n=15) | +14.3% | -22% | 0.90 | +19.0% / 1.17 | -4.4% | +15.6% | +11.9% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 234 | 57 | +7.3% | +3.6% | 10.3% | -34% | +4.1% | +2.54% (1.29) | +5.27% (n=15) | +15.3% | -25% | 0.88 | +19.9% / 1.11 | -5.9% | +15.6% | +11.8% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 236 | 51 | +5.6% | +0.1% | 0.4% | -28% | +4.1% | +1.61% (0.93) | +3.15% (n=15) | +12.2% | -17% | 0.93 | +15.5% / 1.14 | -1.5% | +15.6% | +9.8% |
| EPS surprise>0%, reaction>=10%, max 5 days | 955 | 50 | +0.2% | +0.0% | 0.1% | -29% | +4.1% | -4.07% (-3.71) | -2.28% (n=134) | -0.1% | -31% | 0.05 | +3.9% / 0.40 | -16.1% | +15.6% | -1.1% |
| EPS surprise>0%, reaction>=10%, max 10 days | 953 | 54 | +0.7% | +1.2% | 0.6% | -51% | +4.1% | -3.14% (-2.89) | -1.27% (n=134) | +7.2% | -27% | 0.51 | +9.2% / 0.65 | -1.2% | +15.6% | +4.0% |
| EPS surprise>0%, reaction>=10%, max 20 days | 948 | 54 | +1.7% | +1.2% | 0.8% | -51% | +4.1% | -2.40% (-2.67) | +0.23% (n=134) | +9.1% | -24% | 0.56 | +11.9% / 0.71 | -4.9% | +15.6% | +7.7% |
| jump>=8%, trail 15% | 987 | 45 | +3.9% | -2.7% | 5.2% | -52% | +2.1% | -0.25% (-0.24) | -1.40% (n=114) | +13.6% | -48% | 0.57 | +21.6% / 0.78 | -14.5% | +23.7% | +7.3% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.33% (0.27) | -1.31% (n=114) | +14.8% | -69% | 0.59 | +20.9% / 0.74 | -11.7% | +5.3% | +10.9% |
| jump>=15%, trail 15% | 534 | 42 | +4.5% | -4.9% | 6.7% | -52% | +2.1% | -0.83% (-0.58) | -4.25% (n=24) | +16.6% | -37% | 0.66 | +19.6% / 0.74 | +4.0% | +23.7% | +10.3% |
| jump>=15%, trail 25% | 531 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.59% (0.32) | -4.48% (n=24) | +13.4% | -58% | 0.54 | +18.1% / 0.66 | -7.0% | +5.3% | +5.4% |

### More risk? Live rule `EPS surprise>0%, reaction>=10%`, different sizing (owner's question 2026-12-08)

Same trades and costs; only slot size, number of slots and borrowing change. Random order = 20 runs where the day's rockets get slots in random order (how much is luck).

| sizing | trades | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR / DD | random order CAGR p10 / median / p90 | random worst DD | wiped out |
|---|---|---|---|---|---|---|---|---|---|
| 10 x 10% (now) | 399 | +19.6% | -40% | 0.85 | +22.8% / 0.97 | -1.1% / -35% | +17.4% / +20.1% / +21.7% | -44% | 0/20 |
| 5 x 20% | 212 | +27.5% | -41% | 1.00 | +32.0% / 1.15 | +11.7% / -41% | +18.5% / +24.1% / +29.1% | -47% | 0/20 |
| 3 x 33% | 128 | +25.8% | -52% | 0.86 | +29.9% / 0.98 | -0.3% / -52% | +14.3% / +20.5% / +23.6% | -58% | 0/20 |
| 10 x 15%, 1.5x borrowed (6%/yr) | 399 | +24.6% | -57% | 0.78 | +29.7% / 0.91 | -5.9% / -48% | +20.4% / +24.1% / +26.3% | -59% | 0/20 |
| 10 x 20%, 2x borrowed (6%/yr) | 399 | +24.9% | -71% | 0.70 | +33.2% / 0.84 | -20.5% / -60% | +20.5% / +25.2% / +30.8% | -74% | 0/20 |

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
| combined | all | +0.50 | -0.42 | +0.30 | +1.06 | +0.02 | -0.44 | +0.54 | +0.42 | +0.23 | -0.09 |
| combined | SPY>200d & stock>200d | +0.58 | -0.41 | +0.03 | +0.93 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.06 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.99 | -0.13 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.05 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.91 | +0.03 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.47 | +0.81 | +0.28 |
| combined | score>=70 & SPY>200d & stock>200d | +0.43 | +0.65 | +0.45 | +1.14 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.16 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.05 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.14 |
| baseline_random | all | +1.23 | +0.14 | +0.62 | +0.87 | +0.22 | -0.24 | +0.56 | +0.44 | +0.36 | +0.04 |
| baseline_random | SPY>200d & stock>200d | +1.31 | -0.24 | +0.50 | +1.14 | +0.16 | -0.68 | +0.33 | +0.37 | +0.26 | -0.00 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.20 | +0.02 | +0.57 | +1.33 | -0.19 | -0.39 | +0.47 | +0.42 | +0.46 | -0.14 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +1.07 | +0.24 | +0.61 | +1.12 | -0.14 | -0.34 | +0.58 | +0.45 | +0.58 | -0.08 |