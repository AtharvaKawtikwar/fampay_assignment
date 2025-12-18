# Financial Data Aggregator

This project transforms daily stock price data into monthly summaries and calculates key technical indicators (SMA and EMA) for analysis. It was built as part of the data engineering assessment for FamPay.

## Project Structure
- `solutions.py`: The main script containing the logic for data loading, resampling, and processing.
- `input_data.csv`: (Expected) The source dataset containing daily stock records.
- `output_files/`: Directory where the processed CSV files are generated.

## Setup & Usage

1. **Install Dependencies**
   This script requires Python and Pandas.
   ```bash
   pip install pandas


## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/AtharvaKawtikwar/fampay_assignment.git
   cd fampay_assignment

2. Run the script:
   ```bash
   python solutions.py


## Practical Assumptions & Design Choices

In order to ensure data accuracy and meet the functional requirements, the following practical assumptions and design choices were made:

1.  **Date Parsing Strategy (`dayfirst=True`)**
    * The input date format is `DD-MM-YYYY` (e.g., 15-06-2018).
    * I explicitly enforced `dayfirst=True` during data ingestion. This prevents ambiguous dates (like 01-02-2018) from being incorrectly parsed as US format (January 2nd) instead of the intended International format (February 1st).

2.  **EMA Calculation Logic (`adjust=False`)**
    * For the Exponential Moving Average (EMA), I set `adjust=False`.
    * **Reasoning:** The standard Pandas default (`adjust=True`) calculates EMA using an infinite history approximation. However, most trading platforms and technical analysis standards calculate EMA recursively. Using `adjust=False` aligns the output with standard financial tools.

3.  **Monthly Aggregation Snapshots**
    * The `Open` and `Close` values are strict snapshots (the price on the very first and very last available trading day of the month), rather than averages. This ensures the OHLC data accurately reflects price movement boundaries.

4.  **Handling Initial Values (NaNs)**
    * The output files contain empty values (`NaN`) for the initial periods of the Moving Averages (e.g., the first 9 rows for SMA 10).
    * **Decision:** These are left as `NaN` rather than filled with `0`. Filling them with zero would falsify the indicators and provide incorrect data for the start of the timeline.