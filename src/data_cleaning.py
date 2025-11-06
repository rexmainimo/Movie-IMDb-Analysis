import pandas as pd
import numpy as np
import re
from datetime import datetime

## Functions for cleaning specific columns

def clean_runtime(runtime_str):
    if pd.isna(runtime_str):
        return None
    runtime_str = runtime_str.strip().lower()
    hours = 0
    minutes = 0
    matched_hours = re.search(r'(\d+)h', runtime_str)
    if matched_hours:
        hours = int(matched_hours.group(1))

    matched_minutes = re.search(r'(\d+)min', runtime_str)
    if matched_minutes:
        minutes = int(matched_minutes.group(1))

    total_minutes = hours * 60 + minutes
    return total_minutes

def clean_genres(genres_str):
    if pd.isna(genres_str):
        return []
    return [genre.strip() for genre in genres_str.split(';') if genre is not None and genre.strip() != '']



def clean_data(input_path, output_path):
    df = pd.read_csv(input_path)
   
    # Clean columns
    df['runtime_min'] = df['run_length'].apply(clean_runtime)
    df['release_date'] = df['release_date'].str.replace(r"\s*\(.*\)", "", regex=True)
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce') 
    df = df.dropna(subset=['release_date']).reset_index(drop=True)
    df['release_year'] = df['release_date'].dt.year.astype('Int64')
    df['release_month'] = df['release_date'].dt.month.astype('Int64')
    df['genres_list'] = df['genres'].apply(clean_genres)
    
    # Explode genres for analysis
    df_exploded = df.explode('genres_list') 
    
    # Drop duplicates & low-rated movies
    df_clean = df_exploded.dropna(subset=['rating', 'runtime_min'])
    df_clean = df_clean[df_clean['num_raters'] >= 100]  # credibility filter
    
    df_clean.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")
  
    return df_clean

if __name__ == "__main__":
    clean_data('data/raw/movies_raw.csv', 'data/processed/movies_clean.csv')