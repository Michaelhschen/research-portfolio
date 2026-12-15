# Did macroeconomic regime forecasts improve portfolio allocation?

**Michael H. Chen** · Completed U.S. historical simulation · 82 monthly holding periods

My [honors thesis](../senior-honors-thesis/) asked how timely information changes the economic regime a model identifies. Here I asked whether an investor would have benefited from acting on that information.

**The HMM portfolio beat a conventional 60/40, but a fixed mix of the same investments did slightly better.** Starting with $10,000, the fixed mix finished $20.39 ahead of the HMM portfolio. It also had a slightly smaller drawdown.

## What changed between portfolios?

| Portfolio | Annualized return | Max drawdown at daily closes | Ending value |
| --- | ---: | ---: | ---: |
| 60% U.S. stocks (VTI), 40% bonds (BND) | 8.94% | −22.31% | $17,948.74 |
| 60% VTI, 35% BND, 5% gold (GLD) | 9.69% | −22.39% | $18,819.07 |
| Fixed styles · 20% each dividend, value and momentum, 35% BND, 5% GLD | **10.63%** | **−21.87%** | **$19,949.39** |
| HMM · same five investments with monthly weight changes | 10.62% | −21.94% | $19,929.00 |

Moving five percentage points from bonds to gold added 75.75 basis points of annualized return in this sample. Replacing broad equities with the three equity strategies added another 94.03. **Changing the weights with the HMM subtracted 1.66 basis points** relative to the fixed mix. These are successive differences calculated before rounding. Only the last comparison holds the investments constant and tests the value of timing.

![Growth of four simulated portfolios and the dollar difference between HMM and fixed styles. Their paths nearly overlap, ending $20.39 apart.](comparison.png)

## How I tested the signal

I fitted a four-state hidden Markov model (HMM) to five principal components of nowcast-enhanced macroeconomic data from **May 2014 through December 2019**. I froze the preprocessing and model parameters. At each month-end I used filtered state probabilities and the transition matrix to forecast the next month. The allocation rule used all four probabilities to adjust the stock, bond and gold mix and the momentum share within equities.

The 82 holdings ran from **January 2020 through October 2026**. Each began at the first trading close following the signal and ended at the next month's first close. The simulation charged 5 basis points per dollar bought or sold at rebalancing. The stock strategies already included 10 basis points per trade side.

## What the result supports

Equity targets stayed between 59.34% and 60.12%. The test therefore says little about strategies that make larger changes. The sample is short, some earlier macro observations incorporate revisions, and the 95% interval for the annualized mean return difference versus fixed styles spans −8.15 to +4.36 basis points. This was a historical simulation. The [combined HSMM/HMM model](../../docs/RESEARCH_AGENDA.md) remains a proposal.

**My contribution.** I extended my thesis model to portfolio allocation, compared it with fixed policies and evaluated whether timing added value after costs. I used AI assistance for implementation, verification, figures and documentation.

[Methods and reproduction](METHODS.md) · [Monthly net returns](monthly.csv) · [Results](summary.csv) · [Portfolio home](../../README.md)
