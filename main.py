"""
Financial Ratios Practice Test

Setup:
    pip install streamlit
    streamlit run financial_ratios_practice.py

Tests conceptual understanding, interpretation, and application of financial ratios.
Formulas will be provided on the real exam, so this focuses on:
- What each ratio measures and why it matters
- Interpreting high vs low values
- Comparing trends and benchmarks
- Identifying which ratio answers which business question
- Understanding limitations and pitfalls

Format: 25 MCQs covering all five ratio categories + Z-Score + DuPont Identity
"""

import random
import streamlit as st

QUESTIONS = [
    # ===================================================================
    # Z-SCORE & BANKRUPTCY PREDICTION
    # ===================================================================
    {
        "category": "Z-Score & Bankruptcy",
        "stem": "A firm's Z-Score is 2.65. Last year it was 3.10. What does this trend indicate?",
        "choices": [
            "The firm has moved from the safe zone into the grey zone, indicating rising financial distress risk despite still being above the distress threshold",
            "The firm is improving because any Z > 1.81 means safe",
            "The firm has entered the distress zone and bankruptcy is imminent",
            "Z-Scores cannot be compared across years because the model uses market data",
        ],
        "explain": "Z > 2.99 = safe, 1.81-2.99 = grey, <1.81 = distress. Moving from 3.10 to 2.65 crosses from safe into grey zone, signaling deterioration.",
    },
    {
        "category": "Z-Score & Bankruptcy",
        "stem": "In the Altman Z-Score formula, X₃ = EBIT / Total Assets has a coefficient of 3.3 (the highest weight). Why does EBIT carry such heavy weight in predicting bankruptcy?",
        "choices": [
            "Operating profitability (EBIT) is the most reliable indicator of a firm's ability to generate cash to service debt — firms with weak or negative EBIT face the highest default risk",
            "EBIT is the easiest number to manipulate, so weighting it heavily forces firms to report honestly",
            "Total Assets in the denominator makes this ratio more stable than the others",
            "Altman arbitrarily chose 3.3; it has no economic justification",
        ],
        "explain": "EBIT measures operating earnings before interest/taxes. It's the cash-generation engine. Firms with weak EBIT can't service debt regardless of asset base.",
    },
    {
        "category": "Z-Score & Bankruptcy",
        "stem": "You're applying the Z-Score to a private software company. Which model variant should you use and why?",
        "choices": [
            "Z' (1983 private firm model) — replaces market value of equity with book value in X₄, since private firms have no market cap",
            "Original Z (1968) — it works for all firms regardless of ownership structure",
            "Z'' (1995 non-manufacturer) — software is non-manufacturing, so remove asset turnover",
            "Don't use Z-Score at all — it only works for public manufacturing firms",
        ],
        "explain": "Private firms have no market cap, so X₄ (Market Value Equity / Book Debt) can't be computed. Z' uses book value of equity instead.",
    },

    # ===================================================================
    # LIQUIDITY RATIOS
    # ===================================================================
    {
        "category": "Liquidity",
        "stem": "A firm has Current Ratio = 2.8x and Quick Ratio = 0.9x. What does this gap reveal?",
        "choices": [
            "The firm holds a large amount of inventory relative to other current assets — if inventory can't be sold quickly, the firm may face liquidity problems despite the high current ratio",
            "The firm has excessive cash reserves that should be invested",
            "The Quick Ratio calculation is wrong — it should always be higher than Current Ratio",
            "The firm's accounts receivable collection is slow",
        ],
        "explain": "Current Ratio includes inventory; Quick Ratio excludes it. A big gap (2.8 vs 0.9) means inventory dominates current assets. If inventory is slow-moving, liquidity is weaker than Current Ratio suggests.",
    },
    {
        "category": "Liquidity",
        "stem": "A retailer's Quick Ratio is 0.6x, below the industry average of 1.0x. The CFO argues this is fine because the firm turns inventory very quickly. Is this reasoning sound?",
        "choices": [
            "Yes — high inventory turnover means inventory converts to cash quickly, compensating for the low Quick Ratio. The firm's effective liquidity may be stronger than the ratio suggests",
            "No — Quick Ratio and Inventory Turnover measure completely different things and cannot offset each other",
            "Yes — any Quick Ratio above 0.5x is acceptable regardless of industry",
            "No — a low Quick Ratio always signals distress regardless of inventory management",
        ],
        "explain": "Quick Ratio excludes inventory on the assumption it's illiquid. But if inventory turns fast (e.g., daily in grocery retail), it's effectively liquid. Context matters.",
    },
    {
        "category": "Liquidity",
        "stem": "Two firms both have Current Ratio = 2.0x. Firm A has been growing sales rapidly; Firm B's sales are flat. Which firm's liquidity is more concerning?",
        "choices": [
            "Firm A — rapid sales growth often requires building inventory and extending more credit to customers, which inflates current assets but may not be easily convertible to cash if growth slows",
            "Firm B — flat sales mean the firm is stagnant and will run out of cash soon",
            "Neither — both have the same Current Ratio, so liquidity risk is identical",
            "Firm A — growth always improves liquidity by generating more cash",
        ],
        "explain": "Rapid growth inflates receivables and inventory (working capital investment), which shows up as 'current assets' but ties up cash. The 2.0x ratio might hide a cash squeeze.",
    },

    # ===================================================================
    # LEVERAGE RATIOS
    # ===================================================================
    {
        "category": "Leverage",
        "stem": "A firm's Total Debt Ratio increased from 0.35 to 0.50 over three years while its Times Interest Earned (TIE) ratio stayed at 8.0x. What does this pattern suggest?",
        "choices": [
            "The firm took on more debt (rising debt ratio) but grew earnings proportionally, keeping interest coverage stable — manageable leverage increase",
            "The firm is in financial distress because any increase in debt ratio is dangerous",
            "The TIE ratio is wrong — it should have fallen when debt increased",
            "The firm paid down debt (debt ratio measures payment progress)",
        ],
        "explain": "Debt ratio = liabilities/assets (% financed by debt). TIE = EBIT/interest (coverage). If debt rises but TIE stays stable, earnings grew enough to cover the new interest.",
    },
    {
        "category": "Leverage",
        "stem": "A firm has TIE = 1.2x. The industry average is 5.0x. What is the PRIMARY concern this raises?",
        "choices": [
            "The firm's operating earnings barely cover its interest expense (only 1.2 times). A small drop in EBIT could make interest payments unsustainable, increasing default risk",
            "The firm has too much equity and should take on more debt",
            "The firm's assets are underutilized",
            "The firm's inventory turnover is too low",
        ],
        "explain": "TIE = EBIT / interest. TIE of 1.2x means earnings are only 20% above interest owed. Any profit decline makes interest payments difficult. Industry at 5.0x has much more cushion.",
    },
    {
        "category": "Leverage",
        "stem": "Two firms in the same industry have identical Total Debt Ratios (0.45). Firm X has TIE = 12.0x; Firm Y has TIE = 2.5x. Which firm's debt is riskier?",
        "choices": [
            "Firm Y — despite having the same debt ratio, its earnings cover interest only 2.5 times (vs. 12x for Firm X), meaning it has much less cushion if profits decline",
            "Firm X — higher TIE means it's paying too much interest",
            "Neither — identical debt ratios mean identical risk",
            "Firm Y — its debt ratio is actually higher because TIE is lower",
        ],
        "explain": "Debt ratio (% of assets financed by debt) is the same, but TIE (earnings coverage of interest) differs. Firm Y's weak coverage means it's closer to not being able to afford its interest.",
    },

    # ===================================================================
    # ASSET MANAGEMENT / EFFICIENCY
    # ===================================================================
    {
        "category": "Asset Management",
        "stem": "A firm's Inventory Turnover fell from 6.5x to 3.8x over two years while sales stayed flat. What is the most likely explanation?",
        "choices": [
            "Inventory is accumulating faster than it's being sold — possible causes include obsolete stock, weak demand, or poor purchasing decisions",
            "The firm improved its inventory management by holding more safety stock",
            "Cost of Goods Sold decreased, which is a positive signal",
            "Inventory Turnover falling is always good because it means more stock available",
        ],
        "explain": "Inventory Turnover = COGS / Inventory. If sales (and thus COGS) are flat but turnover falls, inventory must be rising. That's stock accumulation, not efficient management.",
    },
    {
        "category": "Asset Management",
        "stem": "A firm's credit terms are Net 30 (payment due within 30 days). Its Average Collection Period (ACP) is 52 days. What does this indicate?",
        "choices": [
            "Customers are paying late on average (22 days past terms), which could signal weak credit control or customers facing their own cash flow problems",
            "The firm is collecting too quickly and should extend more lenient credit terms",
            "ACP of 52 days is excellent because it's less than 60 days",
            "The firm's Receivables Turnover is wrong",
        ],
        "explain": "ACP = 365 / Receivables Turnover. If terms are Net 30 and ACP is 52, customers are taking 22 extra days on average. That ties up cash and may signal collection issues.",
    },
    {
        "category": "Asset Management",
        "stem": "Total Asset Turnover measures sales per dollar of assets. Why does this ratio vary so dramatically by industry (e.g., 0.5x for utilities, 3.0x+ for grocery retail)?",
        "choices": [
            "Capital intensity — utilities require massive infrastructure investments (power plants, transmission lines) relative to revenue, while retailers generate high sales from relatively small store/inventory investments",
            "Utilities are less profitable than retailers",
            "Grocers have higher profit margins",
            "The ratio is mis-specified for certain industries",
        ],
        "explain": "Asset turnover = Sales / Total Assets. Utilities have huge asset bases (infrastructure) with stable but modest revenue. Retailers have small asset bases with high sales volume. Industry structure drives the ratio.",
    },
    {
        "category": "Asset Management",
        "stem": "A manufacturing firm's Inventory Turnover is 4.2x. Its main competitor's is 6.8x. Both firms report similar sales growth. What should an analyst investigate?",
        "choices": [
            "Why the firm holds more inventory relative to sales — possible causes include inefficient production planning, slow-moving product lines, or overestimating demand",
            "Whether the firm is outperforming its competitor",
            "The firm's profit margin, which must be higher if turnover is lower",
            "Nothing — 4.2x is close enough to 6.8x to be considered equivalent",
        ],
        "explain": "Both growing sales at similar rates, but one turns inventory 60% faster. The slower firm either carries excess inventory, has obsolete stock, or has weaker inventory controls. Worth investigating.",
    },

    # ===================================================================
    # PROFITABILITY RATIOS
    # ===================================================================
    {
        "category": "Profitability",
        "stem": "A firm's Profit Margin increased from 4.5% to 6.2%, but its ROA stayed flat at 7.0%. What explains this?",
        "choices": [
            "Total Asset Turnover declined — the firm is squeezing more profit per sale (higher margin) but generating fewer sales per dollar of assets, leaving ROA unchanged",
            "The firm's equity increased, diluting ROA",
            "ROA and Profit Margin always move together, so this scenario is impossible",
            "The firm's interest expense increased",
        ],
        "explain": "ROA = Profit Margin × Asset Turnover. If margin rises but ROA stays flat, turnover must have fallen (Sales/Assets dropped). Firm is more profitable per sale but less efficient at using assets.",
    },
    {
        "category": "Profitability",
        "stem": "Firm A has ROE = 18% with Debt Ratio = 0.60. Firm B has ROE = 18% with Debt Ratio = 0.30. Which firm's ROE is riskier?",
        "choices": [
            "Firm A — its ROE is achieved using higher leverage (60% debt vs 30%), which amplifies both returns and risk. A profit decline would hurt Firm A's ROE more severely",
            "Firm B — lower leverage means it's not using financial tools effectively",
            "Neither — identical ROE means identical risk",
            "Firm B — lower debt always increases risk",
        ],
        "explain": "ROE = ROA × Equity Multiplier. Firm A uses more leverage to achieve the same ROE, meaning its returns are more volatile. Leverage amplifies both gains and losses.",
    },
    {
        "category": "Profitability",
        "stem": "A tech startup has ROE = 25% but ROA = 8%. What does this tell you about the firm's capital structure?",
        "choices": [
            "The firm uses significant leverage (debt or preferred stock) — the gap between ROE and ROA indicates the equity multiplier is high",
            "The firm has no debt because ROE > ROA",
            "The firm's profit margin is negative",
            "This scenario is impossible — ROE cannot exceed ROA",
        ],
        "explain": "ROE = ROA × Equity Multiplier. If ROE (25%) > ROA (8%), the multiplier must be >1, which means Total Assets > Equity, which means the firm has liabilities (debt). The gap shows leverage.",
    },

    # ===================================================================
    # DUPONT IDENTITY
    # ===================================================================
    {
        "category": "DuPont Identity",
        "stem": "Using DuPont decomposition, a firm's ROE = 15% breaks down as: Profit Margin = 5%, Asset Turnover = 2.0x, Equity Multiplier = 1.5x. Management wants to improve ROE to 18%. Which lever is most directly under operational control?",
        "choices": [
            "Profit Margin or Asset Turnover — these are operational (cost control, sales efficiency). Equity Multiplier is a financing decision, not an operational one",
            "Equity Multiplier — increasing leverage is the fastest way to boost ROE",
            "All three are equally controllable",
            "None — ROE is determined by market conditions, not management decisions",
        ],
        "explain": "PM and Asset Turnover are operational (improve margins via cost cuts, improve turnover via sales/asset management). Equity Multiplier is financing (debt vs equity). Operations = day-to-day control.",
    },
    {
        "category": "DuPont Identity",
        "stem": "Two retailers have identical ROE = 12%. Retailer X: PM = 2%, Asset TO = 3.0x, EM = 2.0x. Retailer Y: PM = 6%, Asset TO = 1.0x, EM = 2.0x. Which business model is riskier in a recession?",
        "choices": [
            "Retailer Y — relies on high margins (6%), which compress quickly in recessions when customers become price-sensitive. Retailer X's low-margin/high-volume model is more resilient to pricing pressure",
            "Retailer X — high asset turnover means it's overextended",
            "Neither — identical ROE means identical risk",
            "Retailer Y — low asset turnover is always riskier",
        ],
        "explain": "High-margin business models (luxury, specialty retail) see margins collapse in downturns. High-turnover/low-margin models (discount retail) are more recession-resistant. Same ROE, different risk profile.",
    },
    {
        "category": "DuPont Identity",
        "stem": "A firm's ROE rose from 10% to 14% over one year. DuPont analysis shows: PM flat, Asset TO flat, Equity Multiplier rose from 1.5x to 2.1x. What happened?",
        "choices": [
            "The firm took on more debt (higher leverage), which amplified returns to equity holders without improving operational performance. This increases financial risk",
            "The firm improved operational efficiency across all metrics",
            "The firm's profit margin actually did improve despite appearing flat",
            "The Equity Multiplier cannot rise without PM or Asset TO changing",
        ],
        "explain": "ROE = PM × Asset TO × EM. If only EM changed, the ROE increase is purely from leverage (more debt), not operational improvement. This is riskier.",
    },

    # ===================================================================
    # MARKET VALUE RATIOS
    # ===================================================================
    {
        "category": "Market Value",
        "stem": "A firm's P/E ratio is 25x while the industry average is 15x. What does this indicate about investor expectations?",
        "choices": [
            "Investors expect this firm to grow earnings faster than peers in the future — they're willing to pay a premium (25x vs 15x) for expected growth",
            "The firm is overpriced and should be sold immediately",
            "The firm's current earnings are higher than peers",
            "P/E ratios above 20x always indicate a bubble",
        ],
        "explain": "P/E = Price / EPS. A high P/E means investors are paying more per dollar of current earnings, typically because they expect future earnings to grow. It's a forward-looking premium.",
    },
    {
        "category": "Market Value",
        "stem": "A firm's Market-to-Book ratio fell from 1.8x to 0.9x (below 1.0) over two years. What does this signal?",
        "choices": [
            "The market now values the firm below its accounting book value — investors believe the firm's assets are worth less than their balance-sheet carrying value, or expect future losses",
            "The firm is undervalued and a great buy",
            "Book value increased faster than market cap, which is always positive",
            "M/B ratios below 1.0 are normal for all mature firms",
        ],
        "explain": "M/B = Market Price per Share / Book Value per Share. M/B < 1.0 means the market thinks the firm's equity is worth less than its book value — often signals distress, write-downs expected, or poor future prospects.",
    },
    {
        "category": "Market Value",
        "stem": "Tech Firm A has P/E = 40x, M/B = 6.0x. Manufacturing Firm B has P/E = 12x, M/B = 1.2x. Both are profitable. Why the dramatic difference?",
        "choices": [
            "Tech firms typically have high expected growth rates and intangible assets (brands, IP, human capital) not fully captured on the balance sheet, commanding market premiums. Manufacturing is mature/capital-intensive with lower growth expectations",
            "Tech Firm A is definitely overvalued; Manufacturing Firm B is fairly valued",
            "Manufacturing firms always have low P/E ratios regardless of performance",
            "The tech firm's earnings are lower, which mechanically raises P/E",
        ],
        "explain": "P/E and M/B reflect growth expectations and asset composition. High-growth sectors (tech) trade at premiums. Mature capital-intensive sectors trade closer to book value. It's industry structure, not mispricing.",
    },

    # ===================================================================
    # INTERPRETATION & ANALYSIS
    # ===================================================================
    {
        "category": "Interpretation",
        "stem": "An analyst compares a U.S. firm (GAAP) to a European competitor (IFRS). Both appear similar operationally, but the European firm's Total Debt Ratio is 0.10 higher. What is a plausible non-operational explanation?",
        "choices": [
            "Accounting standard differences — IFRS and GAAP treat leases, pensions, and certain liabilities differently, which can inflate reported debt under one standard vs the other",
            "The European firm is definitely more leveraged operationally",
            "Exchange rate fluctuations distorted the ratio",
            "Total Debt Ratio is immune to accounting standard differences",
        ],
        "explain": "IFRS vs GAAP can create mechanical differences in reported liabilities (lease treatment, pension obligations, etc.). Before concluding 'Firm B has more debt,' check if accounting differences explain the gap.",
    },
    # ===================================================================
    # RATIO SELECTION (Which ratio answers which question?)
    # ===================================================================
    {
        "category": "Ratio Selection",
        "stem": "A banker evaluating a loan application wants to know: 'Can this firm cover its interest payments if earnings drop 20%?' Which ratio directly answers this?",
        "choices": [
            "Times Interest Earned (TIE) — shows how many times EBIT covers interest. If TIE = 5.0x, a 20% EBIT drop still leaves 4.0x coverage",
            "Total Debt Ratio — shows how much debt the firm has",
            "Current Ratio — shows liquidity",
            "Profit Margin — shows profitability per sale",
        ],
        "explain": "TIE = EBIT / Interest. If TIE = 5.0, EBIT is 5× interest owed. A 20% EBIT drop → 4× coverage, still comfortable. TIE directly measures interest coverage resilience.",
    },
    {
        "category": "Ratio Selection",
        "stem": "An equity investor wants to know: 'How much profit does this firm generate per dollar of my investment?' Which ratio answers this?",
        "choices": [
            "Return on Equity (ROE) — measures net income per dollar of shareholders' equity, which is what equity investors own",
            "Return on Assets (ROA) — measures profit per dollar of total assets",
            "Profit Margin — measures profit per dollar of sales",
            "P/E Ratio — measures market price per dollar of earnings",
        ],
        "explain": "ROE = Net Income / Total Equity. Equity investors care about returns on their equity investment. ROA includes debt-financed assets; ROE isolates the equity portion.",
    },
    {
        "category": "Ratio Selection",
        "stem": "A supplier deciding whether to extend Net 60 credit terms wants to know: 'Will this firm be able to pay me in 60 days?' Which ratio is most relevant?",
        "choices": [
            "Quick Ratio — measures liquid assets available to pay short-term obligations without relying on inventory sales",
            "Inventory Turnover — shows how fast inventory sells",
            "ROE — shows profitability",
            "Total Debt Ratio — shows overall leverage",
        ],
        "explain": "Quick Ratio = (Current Assets - Inventory) / Current Liabilities. Suppliers extending short-term credit care about near-term liquidity. Quick Ratio tests ability to pay without selling inventory.",
    },
    {
        "category": "Ratio Selection",
        "stem": "A manager wants to understand why ROE increased this year. Which analytical framework decomposes ROE into its operational and financial drivers?",
        "choices": [
            "DuPont Identity — breaks ROE into Profit Margin × Asset Turnover × Equity Multiplier, isolating operational performance from leverage effects",
            "Altman Z-Score — predicts bankruptcy risk",
            "Current Ratio analysis — shows liquidity trends",
            "P/E Ratio — shows market valuation",
        ],
        "explain": "DuPont: ROE = PM × Asset TO × EM. It shows whether ROE rose due to better margins (operations), better asset use (efficiency), or more debt (leverage). That's the diagnostic tool for ROE changes.",
    },

    # ===================================================================
    # INTEGRATED / APPLICATION
    # ===================================================================
    {
        "category": "Integration",
        "stem": "A firm reports: Current Ratio = 3.5x, Quick Ratio = 0.8x, Inventory Turnover = 2.1x (industry avg 5.5x), Profit Margin improving. What is the most urgent concern?",
        "choices": [
            "Inventory is both large (explains the Current/Quick gap) and slow-moving (low turnover) — the firm may have obsolete stock tying up cash despite appearing liquid on paper",
            "The firm is too profitable and should invest more",
            "Quick Ratio below 1.0x means bankruptcy is near",
            "No concern — Current Ratio is strong",
        ],
        "explain": "Current Ratio 3.5 looks great, but Quick is only 0.8 — huge gap means massive inventory. Turnover at 2.1x (vs 5.5x industry) means that inventory is slow-moving. This is a red flag hiding behind a good current ratio.",
    },
    {
        "category": "Integration",
        "stem": "A firm's ratios: Debt Ratio = 0.70, TIE = 2.0x, ROE = 22%, PM = 4%, Asset TO = 2.5x. An analyst says 'this firm is a high-risk, high-reward investment.' Which ratios support this characterization?",
        "choices": [
            "High debt (0.70) + low TIE (2.0x) = high financial risk. High ROE (22%) = high returns. The combination is leveraged returns with elevated default risk",
            "Low Profit Margin (4%) = high risk; everything else is fine",
            "ROE of 22% means low risk because the firm is very profitable",
            "Asset Turnover of 2.5x is the risk factor",
        ],
        "explain": "Debt ratio 0.70 is high leverage. TIE = 2.0x is weak coverage (industry often 5+). ROE = 22% is strong returns, but it's achieved via leverage (high EM). Classic high-risk/high-reward profile.",
    },
    {
        "category": "Integration",
        "stem": "You're analyzing two oil companies. Exxon has PM = 9.9%, Asset TO = 0.75x. Chevron has PM = 8.7%, Asset TO = 0.79x. Both have EM ≈ 1.7x. Which firm has higher ROE, and what does the DuPont breakdown reveal?",
        "choices": [
            "Exxon has higher ROE (≈12.8% vs ≈11.5%) driven by its stronger profit margin (9.9% vs 8.7%), which offsets its slightly lower asset turnover",
            "Chevron has higher ROE because its asset turnover is higher",
            "They have identical ROE because their leverage is the same",
            "Cannot determine without knowing total assets",
        ],
        "explain": "ROE = PM × Asset TO × EM. Exxon: 9.9% × 0.75 × 1.7 ≈ 12.6%. Chevron: 8.7% × 0.79 × 1.7 ≈ 11.7%. Exxon's margin advantage (1.2 ppt) outweighs Chevron's slight turnover edge.",
    },

    # ===================================================================
    # PITFALLS & LIMITATIONS
    # ===================================================================
    {
        "category": "Limitations",
        "stem": "Two firms have identical operations but one uses FIFO inventory accounting and the other uses LIFO. In a period of rising prices, how does this affect their reported ratios?",
        "choices": [
            "FIFO firm reports higher inventory on the balance sheet (newer, more expensive units) → lower inventory turnover. LIFO firm reports lower inventory → higher turnover. Same operations, different ratios due to accounting choice",
            "No effect — inventory accounting doesn't affect ratios",
            "LIFO firm always looks more profitable",
            "FIFO firm has higher COGS, making it look less efficient",
        ],
        "explain": "In rising-price environments, FIFO leaves newer (expensive) inventory on balance sheet. LIFO expenses it via COGS. Result: FIFO has higher inventory → lower turnover. Accounting distorts the comparison.",
    },
    {
        "category": "Limitations",
        "stem": "An analyst compares Amazon (diversified: e-commerce, AWS cloud, logistics) to Walmart (pure retail). Amazon's Total Asset Turnover is much lower. Does this mean Amazon is less efficient?",
        "choices": [
            "Not necessarily — AWS requires massive data center investments (capital-intensive), dragging down turnover. Retail has high turnover. Amazon's diversification makes single-ratio comparisons misleading",
            "Yes — lower turnover always means lower efficiency",
            "No — Amazon's turnover is actually higher when properly calculated",
            "Asset turnover is irrelevant for tech companies",
        ],
        "explain": "Amazon spans high-turnover (retail) and low-turnover (cloud infrastructure) businesses. Comparing its blended turnover to pure-play Walmart is meaningless. This is the 'diversified conglomerate' pitfall from Slide 28.",
    },
    {
        "category": "Limitations",
        "stem": "A firm's ratios improved across the board from 2024 to 2025. An analyst notices the firm changed its depreciation method from accelerated to straight-line in 2025. Why does this matter?",
        "choices": [
            "Straight-line depreciation records lower expenses in early years than accelerated methods, mechanically inflating reported earnings and asset values. The ratio 'improvement' may be an accounting artifact, not operational improvement",
            "Depreciation methods don't affect financial ratios",
            "This change proves the firm is manipulating earnings illegally",
            "Accelerated depreciation is always better for ratios",
        ],
        "explain": "Straight-line spreads depreciation evenly; accelerated front-loads it. Switching to straight-line reduces current-year expense → higher earnings → better profitability ratios, even with zero operational change. Accounting choice distorts trends.",
    },

    # ===================================================================
    # CONCEPTUAL (Why does this ratio exist? What problem does it solve?)
    # ===================================================================
    {
        "category": "Conceptual",
        "stem": "Why do liquidity ratios (Current, Quick) use a 1-year threshold to define 'current' assets and liabilities?",
        "choices": [
            "One year matches the typical operating cycle for most businesses — assets convert to cash and liabilities come due within that window, making it the relevant horizon for short-term solvency analysis",
            "It's an arbitrary accounting convention with no economic meaning",
            "Anything longer than 1 year would make all firms look liquid",
            "Banks require it for loan covenants",
        ],
        "explain": "The 1-year threshold aligns with the operating cycle (inventory → sales → receivables → cash → pay bills). It's the natural horizon for 'can you pay your bills this year?'",
    },
    {
        "category": "Conceptual",
        "stem": "The Altman Z-Score was developed in 1968 and is still used today by credit agencies. What makes a 56-year-old model remain relevant?",
        "choices": [
            "The fundamental relationships between liquidity, profitability, leverage, and bankruptcy risk are economically stable — the same factors that predicted distress in 1968 still predict it today",
            "The model is required by law for credit ratings",
            "Altman updates the coefficients every year",
            "It's not actually used anymore — it's just taught for historical interest",
        ],
        "explain": "The Z-Score works because the underlying economics (firms with weak earnings, high debt, and poor liquidity tend to fail) haven't changed. The model captures stable economic relationships.",
    },

]


# ===========================================================================
# App state management
# ===========================================================================

def init_state():
    if "init" in st.session_state:
        return
    st.session_state.init = True
    st.session_state.current = 0
    st.session_state.answers = {}
    st.session_state.choice_orders = {}
    st.session_state.flagged = set()
    st.session_state.submitted = False
    for qid in range(len(QUESTIONS)):
        order = list(range(len(QUESTIONS[qid]["choices"])))
        random.shuffle(order)
        st.session_state.choice_orders[qid] = order


def reset_all():
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    init_state()


# ===========================================================================
# App
# ===========================================================================

st.set_page_config(
    page_title="Financial Ratios Practice Test",
    page_icon="📊",
    layout="wide"
)
init_state()

# Sidebar
with st.sidebar:
    st.title("📊 Financial Ratios Practice")
    st.caption(f"{len(QUESTIONS)} questions testing conceptual understanding")

    answered = len(st.session_state.answers)
    flagged = len(st.session_state.flagged)

    st.metric("Progress", f"{answered}/{len(QUESTIONS)}")
    if flagged:
        st.caption(f"🚩 {flagged} flagged")
    st.progress(answered / len(QUESTIONS))

    st.divider()
    st.subheader("By Category")
    cats = {}
    for q in QUESTIONS:
        cats[q["category"]] = cats.get(q["category"], 0) + 1
    for cat in sorted(cats):
        st.text(f"{cat}: {cats[cat]} Qs")

    st.divider()
    st.subheader("Navigator")
    cols = st.columns(5)
    for i in range(len(QUESTIONS)):
        col = cols[i % 5]
        label = f"{i + 1}"
        if i in st.session_state.answers:
            label = f"✓{i + 1}"
        if i in st.session_state.flagged:
            label = f"🚩{i + 1}"
        if col.button(label, key=f"nav{i}", use_container_width=True):
            st.session_state.current = i
            st.rerun()

    st.divider()
    if not st.session_state.submitted:
        if st.button("✅ Submit", type="primary", use_container_width=True,
                     disabled=answered == 0):
            st.session_state.submitted = True
            st.rerun()
    if st.button("🔄 Reset", use_container_width=True):
        reset_all()
        st.rerun()

# Main content
if not st.session_state.submitted:
    qid = st.session_state.current
    q = QUESTIONS[qid]
    order = st.session_state.choice_orders[qid]

    st.caption(f"{q['category']}")
    st.subheader(f"Question {qid + 1} of {len(QUESTIONS)}")
    st.markdown(q["stem"])

    prior = st.session_state.answers.get(qid)
    display_choices = [q["choices"][i] for i in order]
    picked_display = st.radio(
        "Select one:",
        options=list(range(len(display_choices))),
        format_func=lambda i: display_choices[i],
        index=prior if prior is not None else None,
        key=f"radio_{qid}",
    )
    if picked_display is not None:
        st.session_state.answers[qid] = picked_display

    # Navigation
    left, mid, right = st.columns([1, 1, 1])
    with left:
        if st.button("⬅ Previous", disabled=qid == 0, use_container_width=True):
            st.session_state.current = qid - 1
            st.rerun()
    with mid:
        flagged_now = qid in st.session_state.flagged
        btn = "🚩 Unflag" if flagged_now else "🚩 Flag"
        if st.button(btn, use_container_width=True):
            if flagged_now:
                st.session_state.flagged.discard(qid)
            else:
                st.session_state.flagged.add(qid)
            st.rerun()
    with right:
        if st.button("Next ➡", disabled=qid == len(QUESTIONS) - 1, use_container_width=True):
            st.session_state.current = qid + 1
            st.rerun()

else:
    # Review mode
    st.title("📊 Results")

    total_correct = 0
    for qid, q in enumerate(QUESTIONS):
        order = st.session_state.choice_orders[qid]
        picked = st.session_state.answers.get(qid)
        if picked is not None:
            if order[picked] == 0:
                total_correct += 1

    answered_count = len(st.session_state.answers)
    pct = (total_correct / len(QUESTIONS) * 100) if len(QUESTIONS) else 0

    c1, c2 = st.columns(2)
    c1.metric("Score", f"{total_correct}/{len(QUESTIONS)}", f"{pct:.0f}%")
    c2.metric("Answered", f"{answered_count}/{len(QUESTIONS)}")

    st.divider()
    st.subheader("By Category")
    by_cat = {}
    for qid, q in enumerate(QUESTIONS):
        cat = q["category"]
        by_cat.setdefault(cat, {"c": 0, "t": 0})
        by_cat[cat]["t"] += 1
        picked = st.session_state.answers.get(qid)
        if picked is not None and st.session_state.choice_orders[qid][picked] == 0:
            by_cat[cat]["c"] += 1

    for cat in sorted(by_cat):
        st.text(f"{cat}: {by_cat[cat]['c']}/{by_cat[cat]['t']}")

    st.divider()
    st.subheader("Review")

    filter_opt = st.radio("Show:", ["All", "Incorrect only", "Correct only"], horizontal=True)

    for qid, q in enumerate(QUESTIONS):
        order = st.session_state.choice_orders[qid]
        picked = st.session_state.answers.get(qid)
        picked_orig = order[picked] if picked is not None else None
        correct = picked_orig == 0
        unanswered = picked is None

        if filter_opt == "Incorrect only" and (correct or unanswered):
            continue
        if filter_opt == "Correct only" and not correct:
            continue

        header = f"**Q{qid + 1}**. {q['category']} — "
        if unanswered:
            header += "⚪ unanswered"
        elif correct:
            header += "✅ correct"
        else:
            header += "❌ incorrect"

        with st.expander(header, expanded=not correct and not unanswered):
            st.markdown(q["stem"])
            correct_idx = order.index(0)
            for i, ch in enumerate([q["choices"][k] for k in order]):
                marker = ""
                if i == correct_idx:
                    marker = "✅"
                elif i == picked and not correct:
                    marker = "❌"
                st.markdown(f"{marker} {ch}")
            st.info(f"**Why:** {q['explain']}")

    st.divider()
    if st.button("🔁 Retake", type="primary"):
        reset_all()
        st.rerun()