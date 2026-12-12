# Hotel Booking Analysis | Python

## Business objective
Understand hotel reservation cancellations and pricing patterns to support booking and revenue management decisions.

## Tools
Python, pandas, Matplotlib, Seaborn, Jupyter Notebook.

## Dataset
The original CSV contains 119,390 records and 32 columns covering city and resort hotel bookings, reservation status, average daily rate (ADR), country and market segment.

## Analysis workflow
- Inspect data types, missing values and descriptive statistics.
- Convert reservation status dates, drop company and agent columns, remove remaining missing values and filter ADR values to below 5,000.
- Compare cancellations across hotel types and reservation-status months.
- Explore ADR trends, cancellation counts by country and market-segment composition.
- Compare daily average ADR for canceled and non-canceled reservations.

## Key finding
The notebook's saved output shows that 37.13% of reservations in the cleaned analysis dataset were canceled and 62.87% were not canceled. This is a descriptive result, not a prediction or a causal estimate.

## Project files
- [Analysis notebook](Data%20Analysis%20%28Hotel%20Booking%29.ipynb)
- [Booking dataset](hotel_bookings%202.csv)
- [Project report](Report.pdf)
- [Additional resources](Hotel%20Booking%20End%20to%20End%20Project%20Resources.zip)

## How to run
Download the notebook and CSV into the same folder. Install dependencies with `pip install pandas matplotlib seaborn notebook`, open the notebook in Jupyter and run cells in order. Some plotting calls may require adjustment for newer Seaborn versions.

## Business application
Use cancellation and ADR patterns to guide further investigation of booking policies, seasonal pricing and market segments. No predictive model is claimed.

**Author:** Ravi Navapariya
