A dozen large eggs cost a record $6.23 in US cities in March 2025, more than three times the 2010s average of about $1.80. By November 2026 they were back to $2.30. This dataset has the monthly average retail price of 160 foods and fuels, from eggs, bread and milk to gasoline, diesel and electricity: since 1980 for food and since the 1970s for fuels. The prices are the U.S. city average that the Bureau of Labor Statistics collects for the Consumer Price Index.

## What stands out

- **Eggs spiked three times in ten years.** A dozen peaked at about $3 in 2015, $4.80 in January 2023 and $6.23 in March 2025, each time falling back within a year or two. In November 2026 they cost 20% less than a year earlier.
- **Diesel hit a record.** A gallon of diesel reached $6.50 in October 2026, the highest in dollars of the day since the series began in 1998, and in November cost 60% more than a year earlier ($6.25 against $3.91). Regular gasoline was $3.95, up 22% on the year, still below its June 2022 peak of $5.06.
- **Milk set a record in dollars of the day in 2026,** at $4.32 a gallon for whole milk in June; white bread, at $1.88 a pound in November, is a little below its January 2024 high of $2.03.

## Data

`data/us-average-prices.csv`: one row per item per month, with the BLS item code, the item name (which includes the unit the price is for, such as per dozen, per pound or per gallon), a category (Food, Motor fuel or Household energy) and the price in dollars. Useful codes: 708111 eggs, 702111 white bread, 709112 whole milk (gallon), 74714 regular gasoline, 74717 diesel, 72610 electricity per kWh.

## Caveats

- **Prices are in dollars of the day,** not adjusted for inflation, so prices decades apart are not directly comparable.
- **Items come and go.** Of the 160 items, 57 had a price for November 2026; the others were discontinued or redefined over the years (for example leaded gasoline, or coffee in can sizes no longer sold), so check an item's dates before comparing.
- **October 2025 is missing** for all but three gasoline series: BLS collected almost no prices during the federal government shutdown.

## Source and licence

U.S. Bureau of Labor Statistics, [Consumer Price Index average price data](https://www.bls.gov/cpi/factsheets/average-prices.htm), from the [AP database files](https://download.bls.gov/pub/time.series/ap/), retrieved 19 December 2026 and archived in `archive/`.

BLS data are US Government works in the public domain; BLS asks to be cited ("Source: U.S. Bureau of Labor Statistics").

Changes made here: kept the U.S. city average series (BLS also publishes regional averages), joined the Food, Gasoline and Household Fuels files into one long table, and dropped months with no published price.

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads the BLS files a few days after each month's CPI release, rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
