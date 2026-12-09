# Strategy research

277 symbols with data (2 failed), 10 years of daily bars. Control group: 105 stocks that were already large caps in 2015. Primary cost 20 bps per side (USD account: courtage + slippage; 40 bps ≈ trading from a SEK account). Validation from 2023-04-04, out-of-sample (OOS) from 2025-02-03. Setups invalidated at the next open (skipped): 1308.

Portfolio: max 8 positions, max 3 new per day, 1% risk per trade, max 25% of equity per position, no leverage, marked to market daily. 'vs random' = share of 40 random-order portfolios from the same eligible trades that this ranking beat.

## Portfolio — universe: all

SPY buy-and-hold: +13.9%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.8 · OOS +12.2%/yr, Sharpe 0.73

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 76.9 | 87% | 21 | +0.25 | +11.6% | -62% | 0.51 | 0.59 | -1.6% | 0.08 | — |
| random picks, trend filter | 69.6 | 77% | 21 | +0.30 | +11.6% | -50% | 0.55 | 0.81 | -8.5% | -0.18 | — |
| RS leaders, trend filter | 72.6 | 67% | 23 | +0.47 | +26.9% | -41% | 0.89 | 1.08 | +2.3% | 0.23 | 100% |
| RS leaders near 52w high | 62.8 | 76% | 24 | +0.47 | +21.8% | -46% | 0.80 | 0.98 | +0.8% | 0.20 | 95% |
| signals score>=70, trend | 47.8 | 61% | 20 | +0.23 | +8.0% | -35% | 0.48 | 0.67 | -5.0% | -0.12 | 23% |
| signals score>=70, trend, RS top 20% | 41.9 | 50% | 22 | +0.52 | +19.1% | -33% | 0.91 | 1.05 | +5.5% | 0.34 | 93% |
| signals, trend, RS top 20% | 77.5 | 78% | 22 | +0.66 | +35.2% | -48% | 1.04 | 1.19 | +24.6% | 0.72 | 97% |
| signals, trend, RS top 20%, near 52w high | 73.7 | 79% | 21 | +0.45 | +23.1% | -34% | 0.85 | 0.97 | +22.3% | 0.71 | 100% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +26.9% / 0.89 | +21.5% / 0.75 | +16.2% / 0.62 |
| RS leaders near 52w high | +21.8% / 0.80 | +14.9% / 0.61 | +9.7% / 0.45 |
| signals score>=70, trend | +8.0% / 0.48 | +5.0% / 0.35 | +1.1% / 0.17 |
| signals score>=70, trend, RS top 20% | +19.1% / 0.91 | +16.5% / 0.81 | +12.7% / 0.66 |
| signals, trend, RS top 20% | +35.2% / 1.04 | +30.1% / 0.93 | +22.4% / 0.75 |
| signals, trend, RS top 20%, near 52w high | +23.1% / 0.85 | +18.0% / 0.71 | +10.9% / 0.50 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +12.1% | -37% | 0.67 | -0.07 |
| random picks, trend filter | +15.9% | -40% | 0.88 | 0.46 |
| RS leaders, trend filter | +23.7% | -31% | 1.09 | 0.37 |
| RS leaders near 52w high | +19.6% | -32% | 0.88 | 0.49 |
| signals score>=70, trend | +12.5% | -29% | 0.79 | 0.22 |
| signals score>=70, trend, RS top 20% | +16.2% | -27% | 0.97 | 0.34 |
| signals, trend, RS top 20% | +16.9% | -36% | 0.82 | 0.76 |
| signals, trend, RS top 20%, near 52w high | +17.5% | -26% | 0.84 | 0.55 |

### Per trade — universe: all (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 6463 | 16 | +0.243 | -1.11 | 0.94 | -0.352 (-4.47) | 3.2% | 1411 | +0.072 |
| breakout | fixed | SPY>200d & stock>200d | 5115 | 16 | +0.187 | -1.12 | 0.19 | -0.262 (-3.60) | 2.9% | 1123 | +0.097 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 2128 | 17 | +0.363 | -1.08 | 1.09 | -0.202 (-1.96) | 5.3% | 499 | +0.452 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1733 | 18 | +0.396 | -1.08 | 0.95 | -0.156 (-1.31) | 4.2% | 376 | +0.680 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 736 | 22 | +0.439 | -1.00 | 1.82 | -0.034 (-0.23) | 5.8% | 132 | +0.344 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 450 | 23 | +0.559 | -0.98 | 2.28 | +0.064 (0.31) | 7.8% | 89 | +0.445 |
| momentum | fixed | all | 5369 | 21 | +0.234 | -1.04 | 1.63 | -0.313 (-4.35) | 3.5% | 1187 | +0.091 |
| momentum | fixed | SPY>200d & stock>200d | 4728 | 22 | +0.270 | -1.04 | 1.70 | -0.122 (-1.99) | 3.4% | 1058 | +0.140 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 1922 | 22 | +0.363 | -1.02 | 2.05 | -0.091 (-1.13) | 6.1% | 449 | +0.313 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1583 | 22 | +0.371 | -1.03 | 1.99 | -0.051 (-0.58) | 4.4% | 356 | +0.305 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 156 | 22 | +0.487 | -0.92 | 1.77 | +0.279 (1.04) | 12.2% | 38 | +0.848 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 96 | 25 | +0.736 | -0.88 | 1.88 | +0.348 (0.94) | 15.6% | 26 | +0.988 |
| combined | fixed | all | 8167 | 19 | +0.243 | -1.07 | 1.43 | -0.320 (-4.93) | 3.3% | 1784 | +0.161 |
| combined | fixed | SPY>200d & stock>200d | 6714 | 19 | +0.208 | -1.08 | 0.76 | -0.200 (-3.39) | 3.0% | 1474 | +0.165 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 2800 | 20 | +0.398 | -1.04 | 1.88 | -0.111 (-1.42) | 5.4% | 653 | +0.540 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2302 | 21 | +0.403 | -1.05 | 1.81 | -0.062 (-0.76) | 4.2% | 501 | +0.650 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 814 | 22 | +0.457 | -0.98 | 1.59 | -0.044 (-0.34) | 6.5% | 156 | +0.352 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 497 | 23 | +0.566 | -0.96 | 1.99 | +0.007 (0.04) | 8.6% | 104 | +0.466 |
| baseline_random | fixed | all | 17687 | 25 | +0.339 | -1.03 | 4.91 | — (—) | 5.0% | 4180 | +0.225 |
| baseline_random | fixed | SPY>200d & stock>200d | 11076 | 23 | +0.316 | -1.04 | 3.16 | — (—) | 3.6% | 2520 | +0.175 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 4572 | 22 | +0.325 | -1.03 | 3.22 | — (—) | 6.2% | 1117 | +0.211 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 3107 | 23 | +0.389 | -1.04 | 2.98 | — (—) | 3.9% | 698 | +0.295 |
| breakout | wide | all | 5207 | 33 | +0.280 | -0.95 | 3.05 | -0.149 (-3.16) | 5.5% | 1123 | +0.294 |
| breakout | wide | SPY>200d & stock>200d | 4173 | 33 | +0.289 | -0.97 | 2.19 | -0.069 (-1.54) | 5.0% | 897 | +0.322 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 1776 | 34 | +0.423 | -0.93 | 2.51 | -0.079 (-1.33) | 8.9% | 417 | +0.392 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1476 | 35 | +0.464 | -0.93 | 3.01 | +0.011 (0.16) | 7.2% | 319 | +0.382 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 706 | 33 | +0.389 | -0.91 | 2.53 | +0.025 (0.24) | 9.1% | 126 | +0.253 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 426 | 34 | +0.484 | -0.89 | 2.91 | +0.089 (0.59) | 11.7% | 85 | +0.287 |
| momentum | wide | all | 4451 | 32 | +0.249 | -0.98 | 2.53 | -0.177 (-3.23) | 4.7% | 962 | +0.187 |
| momentum | wide | SPY>200d & stock>200d | 3937 | 32 | +0.290 | -0.98 | 2.64 | -0.046 (-0.93) | 4.6% | 863 | +0.219 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 1616 | 33 | +0.344 | -0.96 | 2.29 | -0.117 (-1.93) | 7.8% | 375 | +0.298 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1362 | 33 | +0.326 | -0.97 | 2.09 | -0.093 (-1.42) | 5.6% | 300 | +0.321 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 139 | 30 | +0.277 | -0.90 | 1.04 | -0.021 (-0.11) | 14.4% | 35 | +0.615 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 81 | 32 | +0.452 | -0.87 | 1.28 | -0.037 (-0.15) | 19.8% | 24 | +0.711 |
| combined | wide | all | 6211 | 33 | +0.266 | -0.97 | 2.94 | -0.166 (-3.69) | 5.1% | 1342 | +0.254 |
| combined | wide | SPY>200d & stock>200d | 5169 | 33 | +0.287 | -0.98 | 2.26 | -0.070 (-1.77) | 4.8% | 1126 | +0.266 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 2241 | 33 | +0.371 | -0.95 | 2.43 | -0.105 (-1.94) | 8.2% | 529 | +0.358 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1874 | 34 | +0.387 | -0.95 | 2.74 | -0.035 (-0.62) | 6.5% | 408 | +0.372 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 769 | 33 | +0.375 | -0.90 | 2.14 | -0.002 (-0.02) | 9.1% | 146 | +0.312 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 459 | 33 | +0.463 | -0.89 | 2.42 | +0.002 (0.01) | 12.2% | 97 | +0.369 |
| baseline_random | wide | all | 12359 | 36 | +0.310 | -0.95 | 5.13 | — (—) | 6.2% | 2867 | +0.248 |
| baseline_random | wide | SPY>200d & stock>200d | 8153 | 34 | +0.295 | -0.97 | 3.46 | — (—) | 4.6% | 1872 | +0.184 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 3408 | 33 | +0.330 | -0.97 | 3.66 | — (—) | 8.1% | 822 | +0.266 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 2499 | 34 | +0.364 | -0.98 | 3.35 | — (—) | 5.2% | 555 | +0.302 |

## Portfolio — universe: largecap_2015

SPY buy-and-hold: +13.9%/yr, max DD -34%, Sharpe 0.79 · train+val Sharpe 0.8 · OOS +12.2%/yr, Sharpe 0.73

| rule set | trades/yr | exposure | win% | avgR | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random |
|---|---|---|---|---|---|---|---|---|---|---|---|
| random picks (reference) | 41.9 | 88% | 26 | +0.36 | +11.1% | -32% | 0.76 | 0.67 | +12.7% | 0.86 | — |
| random picks, trend filter | 35.7 | 76% | 22 | +0.20 | +6.1% | -24% | 0.52 | 0.75 | -2.3% | -0.10 | — |
| RS leaders, trend filter | 40.4 | 77% | 25 | +0.39 | +11.5% | -32% | 0.65 | 0.72 | +11.1% | 0.60 | 97% |
| RS leaders near 52w high | 40.4 | 76% | 24 | +0.41 | +13.1% | -24% | 0.75 | 0.66 | +19.8% | 0.99 | 95% |
| signals score>=70, trend | 14.7 | 35% | 22 | +0.22 | +2.4% | -16% | 0.30 | 0.31 | +3.7% | 0.43 | 28% |
| signals score>=70, trend, RS top 20% | 10.9 | 25% | 21 | +0.25 | +1.7% | -19% | 0.25 | 0.27 | +3.1% | 0.48 | 7% |
| signals, trend, RS top 20% | 40.6 | 79% | 21 | +0.30 | +5.9% | -30% | 0.44 | 0.45 | +10.0% | 0.64 | 65% |
| signals, trend, RS top 20%, near 52w high | 41.7 | 78% | 21 | +0.29 | +6.3% | -33% | 0.47 | 0.51 | +8.3% | 0.54 | 80% |

Cost sensitivity (full-period CAGR / Sharpe):

| rule set | 20 bps | 40 bps | 70 bps |
|---|---|---|---|
| RS leaders, trend filter | +11.5% / 0.65 | +8.5% / 0.51 | +4.1% / 0.30 |
| RS leaders near 52w high | +13.1% / 0.75 | +9.9% / 0.59 | +5.2% / 0.36 |
| signals score>=70, trend | +2.4% / 0.30 | +1.0% / 0.16 | -0.9% / -0.05 |
| signals score>=70, trend, RS top 20% | +1.7% / 0.25 | +0.6% / 0.12 | -0.8% / -0.06 |
| signals, trend, RS top 20% | +5.9% / 0.44 | +2.7% / 0.24 | -2.0% / -0.04 |
| signals, trend, RS top 20%, near 52w high | +6.3% / 0.47 | +3.1% / 0.27 | -1.6% / -0.02 |

Exit variant (stop 2.5 x ATR instead of 1.5 x ATR / structural):

| rule set | CAGR | max DD | Sharpe | OOS Sharpe |
|---|---|---|---|---|
| random picks (reference) | +5.7% | -31% | 0.45 | 1.07 |
| random picks, trend filter | +6.2% | -25% | 0.53 | 0.82 |
| RS leaders, trend filter | +11.3% | -21% | 0.72 | 0.43 |
| RS leaders near 52w high | +6.8% | -20% | 0.48 | 0.20 |
| signals score>=70, trend | +2.3% | -16% | 0.31 | 1.00 |
| signals score>=70, trend, RS top 20% | +2.4% | -17% | 0.36 | 0.83 |
| signals, trend, RS top 20% | +6.5% | -21% | 0.49 | 0.56 |
| signals, trend, RS top 20%, near 52w high | +6.0% | -27% | 0.46 | 0.74 |

### Per trade — universe: largecap_2015 (one position per symbol, t over monthly means)

| group | exit | policy | n | win% | avgR | medR | t | excess vs random (t) | ≥+50% | OOS n | OOS avgR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| breakout | fixed | all | 2268 | 17 | +0.020 | -1.16 | -0.85 | -0.542 (-4.84) | 0.2% | 441 | -0.103 |
| breakout | fixed | SPY>200d & stock>200d | 1861 | 16 | -0.060 | -1.18 | -1.04 | -0.322 (-2.99) | 0.1% | 369 | -0.110 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 | 760 | 18 | +0.218 | -1.12 | 0.98 | +0.031 (0.15) | 0.1% | 151 | +0.253 |
| breakout | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 712 | 18 | +0.241 | -1.12 | 1.07 | +0.092 (0.44) | 0.1% | 146 | +0.301 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d | 157 | 21 | +0.153 | -1.02 | 0.80 | -0.063 (-0.23) | 0.0% | 26 | +0.517 |
| breakout | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 20 | +0.151 | -1.01 | 0.76 | -0.102 (-0.30) | 0.0% | 14 | +0.635 |
| momentum | fixed | all | 2193 | 22 | +0.147 | -1.09 | 1.21 | -0.316 (-3.15) | 0.1% | 455 | +0.095 |
| momentum | fixed | SPY>200d & stock>200d | 1949 | 22 | +0.186 | -1.10 | 1.11 | -0.057 (-0.61) | 0.1% | 409 | +0.179 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 | 836 | 22 | +0.209 | -1.07 | 0.47 | -0.124 (-1.11) | 0.0% | 170 | +0.214 |
| momentum | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 793 | 22 | +0.196 | -1.08 | 0.34 | -0.094 (-0.81) | 0.0% | 164 | +0.266 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d | 18 | 17 | -0.091 | -1.05 | 0.18 | -0.152 (-0.23) | 0.0% | 5 | -1.121 |
| momentum | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 9 | 22 | +0.681 | -0.91 | 0.62 | +0.099 (0.10) | 0.0% | 2 | -1.127 |
| combined | fixed | all | 3099 | 19 | +0.078 | -1.12 | 0.29 | -0.410 (-4.03) | 0.2% | 613 | +0.007 |
| combined | fixed | SPY>200d & stock>200d | 2642 | 19 | +0.046 | -1.13 | 0.06 | -0.184 (-1.98) | 0.1% | 522 | +0.053 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 | 1131 | 20 | +0.184 | -1.08 | 0.40 | -0.115 (-1.13) | 0.0% | 220 | +0.149 |
| combined | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1071 | 20 | +0.178 | -1.09 | 0.47 | -0.058 (-0.57) | 0.0% | 213 | +0.195 |
| combined | fixed | score>=70 & SPY>200d & stock>200d | 171 | 21 | +0.167 | -1.02 | 0.90 | -0.047 (-0.18) | 0.0% | 31 | +0.253 |
| combined | fixed | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 111 | 21 | +0.232 | -1.00 | 1.04 | -0.011 (-0.03) | 0.0% | 16 | +0.415 |
| baseline_random | fixed | all | 7106 | 26 | +0.346 | -1.05 | 4.86 | — (—) | 0.7% | 1429 | +0.398 |
| baseline_random | fixed | SPY>200d & stock>200d | 4662 | 24 | +0.260 | -1.08 | 2.64 | — (—) | 0.3% | 943 | +0.264 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 | 1894 | 23 | +0.233 | -1.08 | 1.88 | — (—) | 0.4% | 416 | +0.047 |
| baseline_random | fixed | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1715 | 23 | +0.203 | -1.08 | 1.45 | — (—) | 0.2% | 357 | +0.158 |
| breakout | wide | all | 1932 | 33 | +0.166 | -1.00 | 1.27 | -0.233 (-3.39) | 0.3% | 365 | +0.210 |
| breakout | wide | SPY>200d & stock>200d | 1586 | 33 | +0.184 | -1.00 | 1.32 | -0.054 (-0.87) | 0.2% | 306 | +0.249 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 | 671 | 33 | +0.246 | -0.98 | 0.98 | -0.069 (-0.86) | 0.0% | 128 | +0.269 |
| breakout | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 633 | 33 | +0.252 | -0.97 | 1.14 | -0.031 (-0.36) | 0.0% | 123 | +0.325 |
| breakout | wide | score>=70 & SPY>200d & stock>200d | 157 | 32 | +0.186 | -0.92 | 0.80 | -0.125 (-0.66) | 0.0% | 26 | +0.635 |
| breakout | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 104 | 32 | +0.294 | -0.92 | 1.15 | -0.048 (-0.22) | 0.0% | 14 | +0.879 |
| momentum | wide | all | 1853 | 32 | +0.182 | -1.02 | 1.98 | -0.170 (-2.25) | 0.1% | 376 | +0.191 |
| momentum | wide | SPY>200d & stock>200d | 1648 | 33 | +0.229 | -1.02 | 2.15 | -0.003 (-0.05) | 0.1% | 342 | +0.240 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 | 719 | 34 | +0.246 | -0.99 | 1.42 | -0.063 (-0.87) | 0.0% | 148 | +0.153 |
| momentum | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 682 | 34 | +0.256 | -0.99 | 1.66 | -0.006 (-0.08) | 0.0% | 144 | +0.199 |
| momentum | wide | score>=70 & SPY>200d & stock>200d | 17 | 35 | +0.073 | -0.91 | 0.42 | +0.018 (0.04) | 0.0% | 5 | -0.208 |
| momentum | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 8 | 50 | +0.722 | -0.43 | 0.93 | +0.198 (0.26) | 0.0% | 2 | -0.506 |
| combined | wide | all | 2444 | 33 | +0.169 | -1.01 | 1.76 | -0.196 (-2.89) | 0.3% | 468 | +0.211 |
| combined | wide | SPY>200d & stock>200d | 2095 | 33 | +0.186 | -1.02 | 1.76 | -0.033 (-0.61) | 0.1% | 409 | +0.230 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 | 917 | 33 | +0.249 | -0.99 | 1.50 | -0.032 (-0.52) | 0.0% | 178 | +0.177 |
| combined | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 870 | 33 | +0.254 | -0.99 | 1.62 | +0.016 (0.24) | 0.0% | 173 | +0.224 |
| combined | wide | score>=70 & SPY>200d & stock>200d | 170 | 33 | +0.195 | -0.91 | 1.02 | -0.093 (-0.52) | 0.0% | 31 | +0.499 |
| combined | wide | score>=70 & SPY>200d & stock>200d & RS>=0.8 | 110 | 33 | +0.333 | -0.91 | 1.27 | -0.033 (-0.16) | 0.0% | 16 | +0.706 |
| baseline_random | wide | all | 5077 | 38 | +0.318 | -0.95 | 4.92 | — (—) | 0.8% | 1011 | +0.379 |
| baseline_random | wide | SPY>200d & stock>200d | 3515 | 35 | +0.264 | -0.98 | 3.06 | — (—) | 0.3% | 718 | +0.283 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 | 1474 | 34 | +0.230 | -1.01 | 2.29 | — (—) | 0.4% | 318 | +0.115 |
| baseline_random | wide | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | 1345 | 33 | +0.205 | -1.01 | 2.02 | — (—) | 0.3% | 280 | +0.206 |

## Momentum rotation — universe: all (from 2018-03-19, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.7% | -34% | 0.77 | 0.78 | +12.2% | 0.73 |
| equal-weight universe (no costs) | +24.6% | -42% | 0.96 | 1.01 | +18.6% | 0.79 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 93% | 41 | +19.6% | 112 | +18.4% | -80% | 0.58 | 0.47 | +49.0% | 0.90 | 40% | +17.6% / +16.3% | SE: +22.4%, Sharpe 0.63 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 15 | 92% | 34 | +20.3% | 78 | +28.2% | -70% | 0.71 | 0.76 | +14.6% | 0.54 | 75% | +26.9% / +24.9% | SE: +24.1%, Sharpe 0.66 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 22 | 80% | 37 | +5.3% | 46 | +8.2% | -74% | 0.41 | 0.60 | -25.9% | -0.19 | 15% | +6.4% / +3.8% | MARA: +4.6%, Sharpe 0.34 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 26 | 80% | 34 | +3.7% | 38 | +6.3% | -71% | 0.37 | 0.51 | -19.3% | -0.06 | 5% | +4.3% / +1.4% | CELH: +11.9%, Sharpe 0.47 |
| top5, in RS>=0.8, out RS<0.7 | 12 | 93% | 42 | +12.8% | 94 | +19.2% | -76% | 0.59 | 0.48 | +48.6% | 0.90 | 35% | +18.1% / +16.5% | SMCI: +15.8%, Sharpe 0.54 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 18 | 92% | 34 | +10.1% | 64 | +18.7% | -77% | 0.58 | 0.47 | +50.2% | 0.93 | 30% | +17.2% / +15.0% | VKTX: +10.7%, Sharpe 0.47 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 37 | +2.5% | 43 | +2.1% | -79% | 0.31 | 0.37 | -11.1% | 0.11 | 5% | +0.3% / -2.3% | TSLA: +8.1%, Sharpe 0.42 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 28 | 79% | 33 | +3.0% | 36 | +2.8% | -73% | 0.31 | 0.39 | -12.9% | 0.07 | 10% | +0.7% / -2.3% | CELH: +1.6%, Sharpe 0.29 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 92% | 39 | +21.0% | 106 | +26.7% | -69% | 0.72 | 0.78 | +16.3% | 0.56 | 50% | +25.8% / +24.4% | SE: +25.6%, Sharpe 0.69 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 24 | 92% | 34 | +14.3% | 73 | +24.4% | -62% | 0.67 | 0.76 | +9.5% | 0.48 | 75% | +22.3% / +20.4% | SE: +20.3%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 39 | +8.3% | 50 | +23.7% | -58% | 0.67 | 0.79 | +4.0% | 0.37 | 80% | +21.9% / +19.3% | APP: +17.0%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 38 | 80% | 35 | +6.8% | 42 | +21.4% | -67% | 0.64 | 0.74 | +4.5% | 0.37 | 35% | +19.5% / +16.7% | NIO: +22.6%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.7 | 19 | 92% | 48 | +20.8% | 95 | +26.6% | -58% | 0.71 | 0.70 | +31.0% | 0.74 | 50% | +25.5% / +23.9% | MARA: +27.6%, Sharpe 0.72 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 28 | 91% | 33 | +15.6% | 63 | +25.3% | -72% | 0.68 | 0.66 | +31.8% | 0.75 | 85% | +23.9% / +21.6% | MARA: +18.5%, Sharpe 0.58 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 35 | 80% | 39 | +6.8% | 47 | +15.8% | -55% | 0.54 | 0.64 | -3.7% | 0.21 | 35% | +13.9% / +11.2% | MARA: +16.4%, Sharpe 0.56 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 42 | 80% | 34 | +9.3% | 38 | +23.0% | -64% | 0.65 | 0.74 | +2.0% | 0.32 | 85% | +20.8% / +17.4% | MARA: +19.3%, Sharpe 0.59 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 18 | 92% | 32 | +20.0% | 96 | +26.9% | -64% | 0.72 | 0.76 | +28.0% | 0.70 | 95% | +26.0% / +24.5% | SE: +20.7%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, monthly | 12 | 95% | 44 | +50.5% | 152 | +40.4% | -63% | 0.89 | 0.88 | +52.7% | 0.95 | 90% | +36.9% / +35.8% | ENPH: +38.6%, Sharpe 0.89 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 14 | 93% | 47 | +26.9% | 127 | +33.2% | -47% | 0.89 | 0.97 | +33.7% | 0.79 | 95% | +32.4% / +31.1% | RKLB: +31.6%, Sharpe 0.87 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 17 | 91% | 40 | +31.5% | 110 | +41.5% | -66% | 0.87 | 0.92 | +28.1% | 0.71 | 95% | +40.5% / +38.8% | GME: +39.8%, Sharpe 0.91 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 16 | 94% | 39 | +24.7% | 108 | +30.9% | -58% | 0.77 | 0.84 | +21.8% | 0.63 | 70% | +30.1% / +28.7% | SE: +28.3%, Sharpe 0.73 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 62 | 87% | 35 | +9.7% | 28 | +43.7% | -60% | 0.94 | 1.10 | +5.7% | 0.38 | 100% | +39.8% / +34.1% | MARA: +33.1%, Sharpe 0.82 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | 58 | 87% | 37 | +10.2% | 30 | +29.1% | -59% | 0.76 | 0.90 | +2.6% | 0.32 | 100% | +25.6% / +20.5% | MARA: +30.5%, Sharpe 0.79 |

## Momentum rotation — universe: largecap_2015 (from 2018-03-19, 20 bps per side)

| benchmark | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe |
|---|---|---|---|---|---|---|
| SPY buy-and-hold | +13.7% | -34% | 0.77 | 0.78 | +12.2% | 0.73 |
| equal-weight universe (no costs) | +14.5% | -37% | 0.83 | 0.77 | +16.5% | 1.16 |

| rule set | trades/yr | exposure | win% | avg trade | avg days | CAGR | max DD | Sharpe | train+val Sharpe | OOS CAGR | OOS Sharpe | vs random | CAGR @40 / @70 bps | without best stock |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top5, in RS>=0.8, out RS<0.5 | 10 | 95% | 49 | +8.8% | 116 | +15.0% | -36% | 0.67 | 0.61 | +24.3% | 0.87 | 95% | +14.1% / +12.8% | DVN: +12.0%, Sharpe 0.58 |
| top5, in RS>=0.8, out RS<0.5, stop -20% | 10 | 94% | 52 | +8.9% | 112 | +15.5% | -36% | 0.69 | 0.64 | +24.1% | 0.86 | 95% | +14.7% / +13.3% | DVN: +12.5%, Sharpe 0.60 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 21 | 80% | 49 | +3.0% | 48 | +10.8% | -26% | 0.57 | 0.66 | +4.9% | 0.31 | 95% | +9.0% / +6.4% | AVGO: +10.8%, Sharpe 0.59 |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 21 | 80% | 50 | +3.0% | 48 | +10.9% | -26% | 0.57 | 0.67 | +5.0% | 0.32 | 90% | +9.1% / +6.4% | AVGO: +10.9%, Sharpe 0.59 |
| top5, in RS>=0.8, out RS<0.7 | 14 | 94% | 48 | +5.0% | 84 | +11.8% | -36% | 0.56 | 0.59 | +10.7% | 0.48 | 95% | +10.7% / +8.9% | INTC: +10.3%, Sharpe 0.53 |
| top5, in RS>=0.8, out RS<0.7, stop -20% | 14 | 95% | 48 | +5.5% | 82 | +13.9% | -33% | 0.62 | 0.68 | +10.4% | 0.47 | 100% | +12.7% / +10.9% | INTC: +12.7%, Sharpe 0.61 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 24 | 80% | 47 | +2.4% | 43 | +9.1% | -29% | 0.50 | 0.66 | -2.1% | 0.06 | 100% | +7.1% / +4.2% | AVGO: +7.9%, Sharpe 0.46 |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 24 | 80% | 47 | +2.3% | 42 | +9.0% | -29% | 0.50 | 0.66 | -2.3% | 0.05 | 100% | +7.0% / +4.1% | AVGO: +8.0%, Sharpe 0.46 |
| top8, in RS>=0.8, out RS<0.5 | 17 | 94% | 47 | +7.9% | 109 | +15.1% | -29% | 0.73 | 0.69 | +20.3% | 0.88 | 100% | +14.2% / +12.8% | DVN: +12.9%, Sharpe 0.66 |
| top8, in RS>=0.8, out RS<0.5, stop -20% | 18 | 93% | 47 | +6.8% | 103 | +13.8% | -29% | 0.69 | 0.64 | +18.5% | 0.83 | 100% | +12.9% / +11.6% | DVN: +11.5%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | 32 | 80% | 46 | +2.5% | 50 | +8.0% | -28% | 0.50 | 0.55 | +4.7% | 0.33 | 85% | +6.3% / +3.8% | DVN: +7.5%, Sharpe 0.48 |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | 33 | 80% | 46 | +2.5% | 50 | +8.0% | -28% | 0.50 | 0.55 | +4.6% | 0.32 | 85% | +6.3% / +3.8% | DVN: +7.5%, Sharpe 0.49 |
| top8, in RS>=0.8, out RS<0.7 | 22 | 93% | 49 | +4.5% | 81 | +12.4% | -26% | 0.64 | 0.66 | +11.1% | 0.57 | 100% | +11.2% / +9.4% | META: +9.5%, Sharpe 0.52 |
| top8, in RS>=0.8, out RS<0.7, stop -20% | 23 | 93% | 48 | +4.5% | 79 | +12.1% | -29% | 0.62 | 0.65 | +10.4% | 0.54 | 100% | +10.8% / +9.0% | AVGO: +9.7%, Sharpe 0.53 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | 37 | 80% | 49 | +2.0% | 44 | +7.9% | -29% | 0.50 | 0.59 | +1.8% | 0.19 | 90% | +6.0% / +3.2% | AVGO: +7.3%, Sharpe 0.47 |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | 37 | 80% | 49 | +2.0% | 44 | +7.8% | -29% | 0.50 | 0.59 | +1.7% | 0.18 | 95% | +5.9% / +3.1% | AVGO: +7.3%, Sharpe 0.47 |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | 19 | 89% | 34 | +3.0% | 92 | +4.8% | -40% | 0.33 | 0.42 | -2.8% | -0.03 | 20% | +3.9% / +2.6% | GE: +3.2%, Sharpe 0.26 |
| top8, in RS>=0.8, out RS<0.5, monthly | 13 | 93% | 51 | +10.6% | 146 | +13.6% | -26% | 0.66 | 0.71 | +10.0% | 0.51 | 95% | +14.5% / +13.4% | DVN: +13.4%, Sharpe 0.65 |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | 16 | 93% | 59 | +6.9% | 115 | +13.0% | -23% | 0.75 | 0.75 | +12.0% | 0.78 | 95% | +12.2% / +10.9% | GE: +10.3%, Sharpe 0.62 |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | 18 | 93% | 45 | +6.4% | 104 | +11.5% | -30% | 0.60 | 0.56 | +16.7% | 0.74 | 90% | +10.6% / +9.2% | DVN: +9.8%, Sharpe 0.54 |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | 18 | 94% | 46 | +7.1% | 105 | +13.7% | -28% | 0.68 | 0.64 | +18.9% | 0.82 | 100% | +12.8% / +11.4% | DVN: +11.7%, Sharpe 0.61 |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | 63 | 87% | 36 | +0.8% | 27 | +5.9% | -25% | 0.40 | 0.55 | -4.3% | -0.13 | 40% | +2.8% / -1.8% | DVN: +4.5%, Sharpe 0.34 |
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
| equal-weight group | -6% | +29% | +14% | +31% | -4% | +16% | +16% | +17% | +18% |
| top5, in RS>=0.8, out RS<0.5 | -4% | +7% | +13% | +21% | +0% | +11% | +37% | +15% | +38% |
| top5, in RS>=0.8, out RS<0.5, stop -20% | -4% | +8% | +14% | +22% | -0% | +14% | +36% | +14% | +38% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d | +3% | +3% | +16% | +21% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | +3% | +3% | +16% | +22% | -1% | +21% | +19% | +9% | +6% |
| top5, in RS>=0.8, out RS<0.7 | -3% | +8% | +7% | +21% | -4% | +19% | +30% | -2% | +34% |
| top5, in RS>=0.8, out RS<0.7, stop -20% | -3% | +7% | +9% | +22% | +10% | +21% | +30% | -2% | +34% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +3% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top5, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +3% | -3% | +8% | +21% | -2% | +22% | +29% | -5% | +10% |
| top8, in RS>=0.8, out RS<0.5 | -9% | +8% | +17% | +28% | +0% | +23% | +27% | +22% | +22% |
| top8, in RS>=0.8, out RS<0.5, stop -20% | -9% | +8% | +11% | +33% | +1% | +20% | +22% | +23% | +18% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d | -1% | -5% | +11% | +30% | -2% | +14% | +13% | +14% | -0% |
| top8, in RS>=0.8, out RS<0.5, sell all when SPY<200d, stop -20% | -1% | -4% | +11% | +30% | -2% | +14% | +13% | +14% | -1% |
| top8, in RS>=0.8, out RS<0.7 | -7% | +9% | +17% | +18% | +2% | +20% | +25% | +6% | +22% |
| top8, in RS>=0.8, out RS<0.7, stop -20% | -7% | +6% | +13% | +18% | +6% | +21% | +25% | +5% | +22% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d | +1% | +2% | +12% | +18% | -4% | +9% | +24% | +2% | +9% |
| top8, in RS>=0.8, out RS<0.7, sell all when SPY<200d, stop -20% | +1% | +2% | +12% | +18% | -4% | +9% | +24% | +1% | +9% |
| top8, in RS>=0.8, out RS<0.5, 12-1 month momentum | -16% | +10% | +2% | +24% | -12% | +2% | +41% | -1% | +2% |
| top8, in RS>=0.8, out RS<0.5, monthly | +8% | +12% | +16% | +19% | -5% | +26% | +23% | +5% | +18% |
| top8, in RS>=0.8, out RS<0.5, volatility-adjusted | +2% | +17% | +3% | +22% | -8% | +18% | +38% | +20% | +8% |
| top8, in RS>=0.8, out RS<0.5, max 2/sector | -8% | +7% | +4% | +29% | -0% | +19% | +17% | +10% | +27% |
| top8, in RS>=0.8, out RS<0.5, max 3/sector | -9% | +8% | +10% | +29% | -1% | +24% | +22% | +18% | +24% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d | -6% | +3% | +28% | +21% | +6% | +7% | +4% | +2% | -7% |
| top8, in RS>=0.8, out RS<0.5, sell below 50d after +30% over 200d | -10% | +10% | +26% | +13% | +6% | +22% | +7% | +6% | +1% |

## Rockets (from 2016-12-29, 20 bps per side, 10 slots x 10%, max 3 new per day)

Rocket day: close >= +jump vs previous close, volume >= 3x the 20-day average, close in the top quarter of the day's range, price >= $5, 20-day dollar volume >= $5M. Buy next open; sell next open after a close more than `trail` below the highest close, or after 40 sessions. 'Random' = same stocks, same liquidity filter, same exit, random dates.

SPY: +14.3%/yr, max DD -34%, Sharpe 0.82 · train+val +14.9%/yr, Sharpe 0.85

| variant | trades | win% | avg trade | median | ≥+50% | worst | random avg | excess vs random t (train+val) | 2015 large caps excess | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR | random-entry portfolio CAGR | without top 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPS surprise>0%, reaction>=5% | 1926 | 53 | +4.3% | +1.7% | 4.3% | -51% | +4.1% | -0.42% (-0.64) | -0.15% (n=567) | +6.1% | -41% | 0.38 | +12.1% / 0.63 | -17.3% | +10.4% | +6.1% |
| EPS surprise>0%, reaction>=10% | 940 | 53 | +5.8% | +1.5% | 6.1% | -51% | +4.1% | +0.91% (0.89) | +1.20% (n=132) | +19.6% | -40% | 0.85 | +22.8% / 0.97 | -1.1% | +10.4% | +20.7% |
| EPS surprise>10%, reaction>=5% | 1282 | 53 | +4.7% | +1.6% | 5.1% | -51% | +4.1% | +0.26% (0.32) | -0.55% (n=273) | +11.4% | -44% | 0.57 | +20.7% / 0.91 | -24.9% | +10.4% | +9.6% |
| EPS surprise>10%, reaction>=10% | 727 | 52 | +6.2% | +1.4% | 6.5% | -51% | +4.1% | +1.53% (1.27) | +1.38% (n=74) | +14.9% | -45% | 0.67 | +25.7% / 1.03 | -22.7% | +10.4% | +13.1% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8 | 234 | 57 | +9.1% | +3.6% | 7.3% | -34% | +4.1% | +3.83% (1.76) | +3.49% (n=15) | +18.7% | -25% | 0.95 | +24.8% / 1.23 | -7.6% | +10.4% | +12.5% |
| EPS surprise>20%, reaction>=15%, volume>=2x, RS>=0.8 | 166 | 58 | +9.3% | +4.2% | 8.4% | -33% | +4.1% | +1.98% (0.81) | —% (n=4) | +15.2% | -21% | 0.92 | +18.5% / 1.11 | -1.4% | +10.4% | +10.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 10% | 236 | 43 | +3.5% | -2.8% | 3.4% | -21% | +4.1% | -2.00% (-1.24) | +1.47% (n=15) | +7.4% | -20% | 0.67 | +10.7% / 0.91 | -5.8% | +10.4% | +4.6% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15% | 236 | 51 | +7.0% | +0.1% | 4.7% | -28% | +4.1% | +2.61% (1.32) | +2.83% (n=15) | +14.9% | -17% | 0.94 | +19.2% / 1.15 | -2.1% | +10.4% | +10.3% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +30% | 234 | 60 | +6.8% | +5.5% | 0.4% | -34% | +4.1% | +2.46% (1.32) | +3.91% (n=15) | +14.3% | -22% | 0.90 | +19.0% / 1.17 | -4.4% | +10.4% | +11.9% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, take-profit +50% | 234 | 57 | +7.3% | +3.6% | 10.3% | -34% | +4.1% | +2.54% (1.29) | +5.27% (n=15) | +15.3% | -25% | 0.88 | +19.9% / 1.11 | -5.9% | +10.4% | +11.8% |
| EPS surprise>20%, reaction>=10%, volume>=2x, RS>=0.8, trail 15%, take-profit +30% | 236 | 51 | +5.6% | +0.1% | 0.4% | -28% | +4.1% | +1.61% (0.93) | +3.15% (n=15) | +12.2% | -17% | 0.93 | +15.5% / 1.14 | -1.5% | +10.4% | +9.8% |
| EPS surprise>0%, reaction>=10%, max 5 days | 955 | 50 | +0.2% | +0.0% | 0.1% | -29% | +4.1% | -4.07% (-3.71) | -2.24% (n=134) | -0.1% | -31% | 0.05 | +3.9% / 0.40 | -16.0% | +10.4% | -1.1% |
| EPS surprise>0%, reaction>=10%, max 10 days | 953 | 54 | +0.7% | +1.2% | 0.6% | -51% | +4.1% | -3.14% (-2.89) | -1.23% (n=134) | +7.2% | -27% | 0.51 | +9.2% / 0.65 | -1.2% | +10.4% | +4.0% |
| EPS surprise>0%, reaction>=10%, max 20 days | 950 | 54 | +1.7% | +1.2% | 0.8% | -51% | +4.1% | -2.40% (-2.67) | +0.27% (n=134) | +9.1% | -24% | 0.56 | +11.9% / 0.71 | -4.8% | +10.4% | +7.7% |
| jump>=8%, trail 15% | 987 | 45 | +3.9% | -2.7% | 5.2% | -52% | +2.1% | -0.25% (-0.24) | -1.40% (n=114) | +13.6% | -48% | 0.57 | +21.6% / 0.78 | -14.5% | +11.6% | +7.3% |
| jump>=8%, trail 25% | 981 | 51 | +5.4% | +0.6% | 6.7% | -61% | +2.8% | +0.33% (0.27) | -1.31% (n=114) | +14.8% | -69% | 0.59 | +20.9% / 0.74 | -11.7% | +4.5% | +10.9% |
| jump>=15%, trail 15% | 534 | 42 | +4.5% | -4.9% | 6.7% | -52% | +2.1% | -0.83% (-0.58) | -4.25% (n=24) | +16.6% | -37% | 0.66 | +19.6% / 0.74 | +4.0% | +11.6% | +10.3% |
| jump>=15%, trail 25% | 531 | 47 | +6.5% | -2.4% | 9.2% | -61% | +2.8% | +0.59% (0.32) | -4.48% (n=24) | +13.4% | -58% | 0.54 | +18.1% / 0.66 | -6.9% | +4.5% | +5.4% |

### More risk? Live rule `EPS surprise>0%, reaction>=10%`, different sizing (owner's question 2026-12-08)

Same trades and costs; only slot size, number of slots and borrowing change. Random order = 20 runs where the day's rockets get slots in random order (how much is luck).

| sizing | trades | CAGR | max DD | Sharpe | train+val CAGR / Sharpe | OOS CAGR / DD | random order CAGR p10 / median / p90 | random worst DD | wiped out |
|---|---|---|---|---|---|---|---|---|---|
| 10 x 10% (now) | 399 | +19.6% | -40% | 0.85 | +22.8% / 0.97 | -1.1% / -35% | +17.4% / +20.1% / +21.7% | -44% | 0/20 |
| 5 x 20% | 212 | +27.5% | -41% | 1.00 | +32.0% / 1.15 | +11.7% / -41% | +18.5% / +24.1% / +29.1% | -47% | 0/20 |
| 3 x 33% | 128 | +25.7% | -52% | 0.86 | +29.9% / 0.98 | -0.3% / -52% | +14.3% / +20.5% / +23.6% | -58% | 0/20 |
| 10 x 15%, 1.5x borrowed (6%/yr) | 399 | +24.6% | -57% | 0.78 | +29.7% / 0.91 | -5.9% / -48% | +20.4% / +24.0% / +26.3% | -59% | 0/20 |
| 10 x 20%, 2x borrowed (6%/yr) | 399 | +24.8% | -71% | 0.70 | +33.2% / 0.84 | -20.4% / -60% | +20.5% / +25.2% / +30.8% | -74% | 0/20 |

### Lessons: what separated good and bad trades (live rule `EPS surprise>0%, reaction>=10%`, 940 trades)

Win rate 53%, winners avg +25.6%, losers avg -16.2%, avg hold 50.4 sessions. Exits: time 610 (+16.7%), trail 330 (-14.3%).

Confirmed = differs from the rest in the same direction in train+val and OOS, |t| >= 2 (train+val), >= 30 trades in each. Fixed before the run.

| feature | bucket | train+val n / avg / rest / t | OOS n / avg / rest / t | confirmed | filter on 5 x 20% |
|---|---|---|---|---|---|
| EPS surprise % | low (< 16.1) | 233 / +3.2% / +8.9% / -2.29 | 102 / +8.9% / -2.4% / 2.79 | ❌ | — |
| EPS surprise % | middle | 233 / +9.3% / +5.9% / 1.23 | 80 / -1.5% / +4.3% / -1.51 | ❌ | — |
| EPS surprise % | high (>= 45.9) | 234 / +8.6% / +6.2% / 0.96 | 58 / -3.7% / +4.3% / -1.89 | ❌ | — |
| 2-day reaction | low (< 0.131) | 233 / +4.0% / +8.5% / -2.02 | 65 / +4.7% / +1.5% / 0.71 | ❌ | — |
| 2-day reaction | middle | 233 / +7.0% / +7.0% / 0.01 | 85 / +0.2% / +3.6% / -0.90 | ❌ | — |
| 2-day reaction | high (>= 0.197) | 234 / +10.0% / +5.5% / 1.54 | 90 / +2.8% / +2.1% / 0.15 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | low (< 0.00372) | 233 / +4.4% / +8.3% / -1.67 | 80 / +2.6% / +2.3% / 0.08 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | middle | 233 / +8.0% / +6.6% / 0.54 | 60 / +3.1% / +2.1% / 0.19 | ❌ | — |
| 2nd reaction day (faded <0 / kept going >0) | high (>= 0.0347) | 234 / +8.7% / +6.2% / 0.90 | 100 / +1.8% / +2.8% / -0.26 | ❌ | — |
| overnight gap into the buy | low (< -0.00659) | 233 / +5.3% / +7.9% / -0.98 | 83 / +3.0% / +2.0% / 0.23 | ❌ | — |
| overnight gap into the buy | middle | 233 / +8.4% / +6.3% / 0.90 | 76 / -0.3% / +3.7% / -0.94 | ❌ | — |
| overnight gap into the buy | high (>= 0.00424) | 234 / +7.4% / +6.9% / 0.19 | 81 / +4.3% / +1.4% / 0.73 | ❌ | — |
| volume vs 20-day average | low (< 3.53) | 233 / +4.5% / +8.3% / -1.52 | 127 / +3.1% / +1.6% / 0.38 | ❌ | — |
| volume vs 20-day average | middle | 233 / +6.5% / +7.3% / -0.36 | 86 / -0.4% / +4.0% / -1.16 | ❌ | — |
| volume vs 20-day average | high (>= 5.65) | 234 / +10.1% / +5.5% / 1.62 | 27 / +7.9% / +1.7% / 0.67 | ❌ | — |
| 6-month return before the report | low (< -8.32) | 221 / +5.3% / +7.8% / -1.01 | 82 / +2.5% / +2.3% / 0.04 | ❌ | — |
| 6-month return before the report | middle | 221 / +8.1% / +6.5% / 0.64 | 68 / +4.8% / +1.4% / 0.71 | ❌ | — |
| 6-month return before the report | high (>= 23.3) | 222 / +8.1% / +6.5% / 0.54 | 90 / +0.4% / +3.6% / -0.78 | ❌ | — |
| 6-month relative strength percentile | low (< 0.555) | 222 / +6.2% / +7.4% / -0.48 | 82 / +2.6% / +2.3% / 0.08 | ❌ | — |
| 6-month relative strength percentile | middle | 222 / +5.3% / +7.8% / -1.09 | 76 / +2.3% / +2.4% / -0.03 | ❌ | — |
| 6-month relative strength percentile | high (>= 0.886) | 223 / +10.0% / +5.7% / 1.42 | 82 / +2.3% / +2.5% / -0.04 | ❌ | — |
| share price ($) | low (< 36.5) | 233 / +10.7% / +5.2% / 1.97 | 52 / -7.8% / +5.2% / -3.08 | ❌ | — |
| share price ($) | middle | 233 / +8.0% / +6.5% / 0.56 | 59 / +6.6% / +1.0% / 1.03 | ❌ | — |
| share price ($) | high (>= 98.2) | 234 / +2.4% / +9.4% / -3.24 | 129 / +4.6% / -0.1% / 1.17 | ❌ | — |
| market regime | SPY above its 200-day average | 509 / +8.1% / +4.3% / 1.34 | 223 / +0.8% / +23.9% / -2.27 | ❌ | — |
| market regime | SPY below its 200-day average | 161 / +3.9% / +8.0% / -1.29 | 17 / +23.9% / +0.8% / 2.27 | ❌ | — |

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
| combined | all | +0.50 | -0.42 | +0.30 | +1.06 | +0.02 | -0.44 | +0.54 | +0.42 | +0.23 | -0.08 |
| combined | SPY>200d & stock>200d | +0.58 | -0.41 | +0.03 | +0.92 | -0.03 | -0.79 | +0.39 | +0.43 | +0.18 | -0.05 |
| combined | SPY>200d & stock>200d & RS>=0.8 | +0.99 | -0.13 | +0.30 | +1.46 | -0.41 | -0.36 | +0.42 | +0.62 | +0.84 | +0.07 |
| combined | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +0.91 | +0.03 | +0.40 | +1.35 | -0.52 | -0.07 | +0.39 | +0.47 | +0.81 | +0.30 |
| combined | score>=70 & SPY>200d & stock>200d | +0.43 | +0.65 | +0.45 | +1.15 | -0.54 | -0.96 | +0.48 | +0.69 | +0.54 | -0.15 |
| combined | score>=70 & SPY>200d & stock>200d & RS>=0.8 | +0.05 | +1.33 | +0.61 | +1.08 | -0.53 | -1.15 | +0.47 | +1.00 | +0.72 | -0.13 |
| baseline_random | all | +1.23 | +0.14 | +0.62 | +0.87 | +0.22 | -0.24 | +0.56 | +0.44 | +0.36 | +0.05 |
| baseline_random | SPY>200d & stock>200d | +1.31 | -0.24 | +0.50 | +1.14 | +0.16 | -0.68 | +0.33 | +0.37 | +0.26 | +0.01 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 | +1.20 | +0.02 | +0.57 | +1.33 | -0.19 | -0.39 | +0.47 | +0.42 | +0.46 | -0.13 |
| baseline_random | SPY>200d & stock>200d & RS>=0.8 & high52>=0.9 | +1.07 | +0.24 | +0.61 | +1.12 | -0.14 | -0.34 | +0.58 | +0.45 | +0.58 | -0.07 |