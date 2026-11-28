# BAN 6003 Term Project: Olist E-Commerce Orders

## Project Question
Which order, product, seller, and geographic characteristics are associated with orders being delivered after their estimated delivery date, and how much does late delivery lower customer review scores?

## Dataset
Brazilian E-Commerce Public Dataset by Olist (CC BY-NC-SA 4.0)
Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Repository Structure
- `data/raw/` : 9 original Olist CSV files
- `notebooks/milestone1_olist_data_profile_and_cleaning_plan.ipynb` : Milestone 1 (business problem, data profile, cleaning plan, ethics)
- `notebooks/milestone2_olist_data_integration_and_preliminary_abt.ipynb` : Milestone 2 (cleaning, aggregation, joins, validation, DuckDB SQL, preliminary ABT)
- `notebooks/milestone3_olist_final_abt_and_initial_model.ipynb` : Milestone 3 (final ABT checks, data dictionary, target/features/leakage, train/test split, initial classification models, evaluation, interpretation, review-score comparison)
- `outputs/olist_final_abt.csv` : final ABT, one row per order (43 columns; `in_model_sample` marks the 96,447 orders used for modeling)
- `outputs/olist_data_dictionary.csv` : data dictionary for the final ABT
- `outputs/m3_*.csv`, `outputs/figures/m3_*.png` : Milestone 3 checks, model results, and figures
- `data/processed/olist_order_abt.csv.gz` : preliminary ABT, one row per order (gzip CSV, load with `pd.read_csv`)
- `outputs/` : profiling (`m1_*`) and integration/validation (`m2_*`) summary tables, including the ABT data dictionary
- `outputs/sql_results/` : DuckDB SQL query results
- `requirements.txt` : Python packages

## How to Reproduce
1. Open this repository in GitHub Codespaces (or clone it locally).
2. Install packages: `pip install -r requirements.txt`
3. If `data/raw/` is empty, download the dataset from the Kaggle link above and extract the 9 CSV files into `data/raw/`.
4. Open the notebooks in `notebooks/` and run all cells from top to bottom (Milestone 1, then Milestone 2, then Milestone 3). No database account or `.env` is needed; SQL runs locally with DuckDB.

## Milestones
- [x] Milestone 1: Initial Data Profile and Basic Cleaning Plan
- [x] Milestone 2: Data Integration and Preliminary ABT (one row per order)
- [x] Milestone 3: Final ABT, data dictionary, and initial model (target `is_late`; logistic regression and gradient boosting)
- [ ] Final Submission
