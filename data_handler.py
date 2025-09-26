import pandas as pd
import time

def to_dataframe(data):
    """Transforms a list of games into a DataFrame"""
    return pd.DataFrame(data)

def basic_stats(df):
    """Calculates basic statistics for the games"""
    if "release_date" not in df.columns:
        raise ValueError("The 'release_date' column is not present in the DataFrame.")

    df["year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year

    
    stats = {
        "total_games": len(df),
        "games_by_genre": df["genre"].value_counts().to_dict() if "genre" in df.columns else {},
        "games_by_platform": df["platform"].value_counts().to_dict() if "platform" in df.columns else {},
        "games_by_year": df["year"].value_counts().sort_index().to_dict()
        
    #Sort_index order from largest to smallest, to dic transforms value into dictionary
    }
    return stats

def save_csv(df, filename="games.csv"):
    """Saves the DataFrame to a CSV file and measures execution time"""
    start = time.time()
    df.to_csv(filename, index=False)
    end = time.time()
    return end - start