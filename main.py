# main.py
from src.data_cleaning import clean_data
from src.summary_stats import print_findings

if __name__ == "__main__":
    print("Starting Movie Analysis Pipeline...\n")
    
    # Step 1: Clean data
    df = clean_data('data/raw/movies_raw.csv', 'data/processed/movies_clean.csv')
    
    # Step 2: Print key findings
    print_findings()
    
    print("\nPipeline Complete! Check notebooks/ for EDA & modeling.")