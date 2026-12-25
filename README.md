# Where does Azerbaijan stand in its region?

**Business question:** an investment report needs Azerbaijan compared with four neighbouring economies: Georgia, Kazakhstan, Türkiye and Uzbekistan. On which indicators is the gap really large, and has it widened or narrowed since 1995?

**Tools:** Python (pandas, matplotlib)

![Three biggest gaps](charts/three_biggest_gaps.png)

## Key findings

In 2023, Azerbaijan differed most from the median of its neighbours on three indicators:

| Indicator | Azerbaijan | Neighbours' median | Gap |
|---|---:|---:|---:|
| Foreign direct investment, net inflows (% of GDP) | 0.35 | 2.10 | −1.75 points |
| GDP growth (annual %) | 1.35 | 5.71 | −4.35 points |
| Industry (% of GDP) | 45.84 | 29.67 | +16.17 points |

1. **The investment lead is gone.** In 2003, during the oil boom, investment inflows were 51 points of GDP above the neighbours' median. They have been below it every year since 2020.
2. **Growth has trailed since 2010.** Azerbaijan grew 26 points faster than the median in 2006, but slower in every year from 2010 to 2025.
3. **The economy is still unusually industrial.** The industry gap peaked at 39.5 points in 2007 and was 11.3 points in 2025. Services made up 39.8% of GDP in 2023, against a median of 55.4%.
4. **Income is mid-to-low for the region.** GDP per capita was $7,133 in 2023, fourth of the five countries and ahead of Uzbekistan only.

For an investor, the main risk is weak growth and low foreign investment in an economy that still leans on industry.

![GDP per capita](charts/gdp_per_capita.png)

## Method

- Azerbaijan is compared with the **median** of the four neighbours, so one extreme country does not distort the result.
- Indicators are ranked by the gap as a percentage of that median. Only GDP growth and shares of GDP are ranked. Absolute sizes such as total GDP mostly reflect how big a country is.
- **Missing values** (363 of 6,045 rows) were neither deleted nor filled in. The median uses the values available, and the output shows how many countries were counted. All three headline indicators have data for all four neighbours in 2023.

## Limitations

- The ranking uses one year. GDP growth and investment move a lot from year to year, so the full series is in `output/top3_gap_by_year.csv`.
- "Industry" includes construction and is not a direct measure of oil.
- Many 2024 and 2025 values are not published yet.

## Run it

```bash
pip install -r requirements.txt
python analysis.py
```

| Path | Contents |
|---|---|
| `analysis.py` | The full analysis |
| `data/` | World Bank data, 39 indicators, 1995–2025 |
| `output/` | Result tables (CSV) |
| `charts/` | Charts |

## Data

[World Bank Open Data](https://data.worldbank.org), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The case and the prepared dataset come from [Statix Data Lab](https://www.statix.az/services/data-lab).
