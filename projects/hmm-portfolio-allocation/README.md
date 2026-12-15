# Did changing the portfolio weights improve returns?

**Michael H. Chen** · U.S. historical simulations · [Methods and data](METHODS.md) · [Python examples](allocations.py)

I tested whether a hidden Markov model (HMM) could improve a dividend, value and momentum portfolio or decide when to switch between stocks and bonds. **The fixed portfolios finished ahead in both tests below.** I also ran [two full-information experiments](full-information/) to see whether access to revised macroeconomic data would change the conclusion.

## 1. Dividend, value and momentum

**January 2020 to October 2026 · 82 monthly decisions · Four-state macroeconomic HMM**

I split 60% of the portfolio equally among three U.S. stock strategies and held the rest in bonds and gold. Each stock strategy continued to select its own stocks. The fixed portfolio restored the same weights each month. The HMM could change both the asset mix and momentum's share of equities.

| Monthly allocation | Annualized return | Max drawdown | Final value of $10,000 |
| --- | ---: | ---: | ---: |
| 60% U.S. stocks (VTI), 40% bonds (BND) | 8.94% | −22.31% | $17,948.74 |
| 60% VTI, 35% BND, 5% gold (GLD) | 9.69% | −22.39% | $18,819.07 |
| **Fixed styles** · 20% each dividend, value and momentum, 35% BND, 5% GLD | **10.63%** | **−21.87%** | **$19,949.39** |
| HMM adjustments to the same five investments | 10.62% | −21.94% | $19,929.00 |

The fixed style mix gained **$20.39 more** per $10,000 than the HMM. The HMM trailed by 1.66 basis points a year using unrounded returns. Its stock target stayed close to 60%, ranging from 59.34% to 60.12%. The investment mix explains the gain over 60/40 in this test.

```python
from allocations import style_weights, period

# Dividend, value, momentum, bonds, gold
fixed = style_weights(equity=0.60, gold=0.05, momentum_share=1/3)

# Illustrative month with invented starting values and net returns
positions = (21, 19, 20, 35, 5)
returns = (0.02, -0.01, 0.03, 0.005, 0.00)
ending = period(positions, fixed, returns, fee=0.0005)
print(round(sum(ending), 2))  # 100.97
```

![Growth of four portfolios and the wealth difference between the macro HMM and fixed styles. The two style portfolios finish $20.39 apart.](comparison.png)

[Monthly net returns](monthly.csv) · [Results](summary.csv) · [60/40 calculation](benchmark.py) · [Evaluation code](evaluate.py)

## 2. All stocks or all bonds?

**January 2013 to October 2026 · 166 monthly decisions · Two-state market-price HMM**

This separate model used SPY returns and volatility. It chose 100% stocks in 122 months and 100% Treasuries in 44 months. I tested intermediate Treasuries (IEF) and long Treasuries (TLT) separately. Each fixed 60/40 used the same two ETFs as its switching counterpart.

| ETF pair | Monthly policy | Annualized return | Max drawdown |
| --- | --- | ---: | ---: |
| SPY / IEF | Fixed 60/40 | **9.32%** | −21.21% |
| SPY / IEF | Full HMM switch | 7.89% | −21.33% |
| SPY / TLT | Fixed 60/40 | **9.03%** | −27.56% |
| SPY / TLT | Full HMM switch | 6.56% | −37.95% |

Switching lowered returns with both bond funds. With long Treasuries it also deepened the largest loss by 10.39 percentage points. Fixed portfolios matching the model's average equity target of 73.49% earned 11.12% with IEF and 10.95% with TLT. Those weights were known only in hindsight.

```python
from allocations import stock_bond, switch

fixed = stock_bond(0.60)      # 60% stocks, 40% bonds
stocks = switch(True)         # 100% stocks in a favorable state
bonds = switch(False)         # 100% bonds in a stressed state
```

The original study included the switches and average-weight controls. I added the two 60/40 comparisons for this release using the same opening prices, distributions and trading costs. The first study uses different funds, dates and execution assumptions.

[Annual net returns](market_years.csv) · [Results](market_summary.csv) · [Evaluation code](market.py)

## 3. Would full information have helped?

I gave the macro HMM revised economic data for the months they describe, including information published later. I compared the resulting strategy with two monthly alternatives. The first restored the original weights. The second restored the HMM’s average target weights, which were only known afterward.

| Historical simulation | Original fixed mix | HMM | Fixed at HMM average | HMM minus average per year |
| --- | ---: | ---: | ---: | ---: |
| VTI, BND and GLD · Jan 2020–Sep 2025 | 10.10% | 10.32% | 10.39% | −7.72 bp |
| Dividend, value, momentum, BND and GLD · Jun 2014–Oct 2025 | 8.18% | 8.35% | 8.23% | +11.71 bp |

All returns are annualized after modeled costs. The first study refit the model each December. Its largest drawdown was 27.51%, compared with 22.79% at constant average weights. The second fitted the model on the entire sample. Changing the overall asset mix accounted for nearly all its gain over the original fixed mix. Changing momentum’s share alone made almost no difference.

Both studies use hindsight. The style result covers a different period from the 82-month test above. In that test, I froze the model in December 2019 and fixed styles finished slightly ahead.

[Read both experiments and see the chart](full-information/) · [Results](full-information/summary.csv) · [Python checks](full-information/evaluate.py)

## My contribution and limitations

I extended my [honors thesis](../senior-honors-thesis/) to test macroeconomic forecasts in portfolio allocation and compared the separate market model with fixed policies. I used AI assistance for implementation, checks, figures and documentation.

The simulations use modeled costs. Some macroeconomic observations were revised, and the market model's training included the 2008 crisis. The [proposed HSMM/HMM study](../../docs/RESEARCH_AGENDA.md) would test whether regime duration helps set risk limits and whether daily market signals improve timing. The combined model remains untested.

The [public examples](allocations.py) show how to allocate capital and account for trades. They accept supplied decisions. Stock selection, fitted parameters, signals, individual holdings and restricted data stay private.

[Run the checks](METHODS.md#run-the-public-checks) · [Portfolio home](../../README.md)
