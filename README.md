# Financial Data Aggregator

This project transforms daily stock price data into monthly summaries and calculates key technical indicators (SMA and EMA) for analysis. It was built as part of the data engineering assessment for FamPay.

## Project Structure
- `solution.py`: The main script containing the logic for data loading, resampling, and processing.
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
   python solution.py