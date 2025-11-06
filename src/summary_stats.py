import pandas as pd
import numpy as np

def get_key_findings(clean_csv_path: str = "data/processed/movies_clean.csv") -> dict:
    df = pd.read_csv(clean_csv_path)

    # -------------------------------------------------
    # 1. Top genres by average rating (min 50 movies)
    # -------------------------------------------------
    genre_stats = (
        df.groupby("genres_list")["rating"]
        .agg(["mean", "count"])
        .round(2)
    )
    genre_stats = genre_stats[genre_stats["count"] >= 50]
    top_genres = genre_stats.sort_values("mean", ascending=False).head(2).index.tolist()
    top_genre_str = " & ".join(top_genres)

    # -------------------------------------------------
    # 2. Create runtime bins + stats
    # -------------------------------------------------
    bins = [0, 90, 100, 110, 120, 130, 140, 160, 300]
    labels = ['<90', '90–100', '100–110', '110–120', '120–130', '130–140', '140–160', '>160']
    df['runtime_bin'] = pd.cut(df['runtime_min'], bins=bins, labels=labels, right=False)

    # Count movies per bin
    bin_counts = df['runtime_bin'].value_counts().sort_index()
    valid_bins = bin_counts[bin_counts >= 200].index  # ← Define valid_bins HERE

    # Compute avg rating per bin (only valid ones)
    bin_stats = (
        df[df['runtime_bin'].isin(valid_bins)]
        .groupby('runtime_bin', observed=False)
        .agg({'rating': 'mean', 'runtime_bin': 'count'})
    )
    bin_stats.columns = ['avg_rating', 'count']
    bin_stats = bin_stats.sort_values('avg_rating', ascending=False)

    # Pick best reliable bin
    if len(bin_stats[bin_stats['count'] >= 500]) > 0:
        best_row = bin_stats[bin_stats['count'] >= 500].iloc[0]
    else:
        best_row = bin_stats[bin_stats['count'] >= 200].iloc[0]

    best_bin = best_row.name
    best_rating = best_row['avg_rating'].round(2)

    # -------------------------------------------------
    # 3. Strongest predictor (exclude self-correlation!)
    # -------------------------------------------------
    df["log_raters"] = np.log1p(df["num_raters"])
    corr_matrix = df[["rating", "runtime_min", "log_raters"]].corr()
    correlations = corr_matrix["rating"].drop("rating")  # ← Prevents corr=1.0
    strongest_predictor = correlations.abs().idxmax()
    strongest_corr = correlations[strongest_predictor].round(3)

    # -------------------------------------------------
    # Return
    # -------------------------------------------------
    return {
        "top_genres": top_genre_str,
        "best_runtime": f"{best_bin} min (avg rating {best_rating}, n≥200)",
        "strongest_predictor": f"{strongest_predictor.replace('_', ' ')} (corr = {strongest_corr})",
    }




def print_findings():
    findings = get_key_findings()
    print("## Key Findings")
    print(f"- **{findings['top_genres']}** dominate high ratings")
    print(f"- **{findings['best_runtime']}** get the best scores")
    print(f"- **{findings['strongest_predictor']}** is the strongest predictor")


if __name__ == "__main__":
    print_findings()