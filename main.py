from api_client import fetch_games
from data_handler import to_dataframe, basic_stats, save_csv
from visualizer import plot_genres, plot_years

def main():
    print("-fetching data from the API...............")
    games = fetch_games()

    print("-converting to a table...............")
    df = to_dataframe(games)

    print("-calculating statistics...............")
    stats = basic_stats(df)
    for key, value in stats.items():
        print(key, ":", value if not isinstance(value, dict) else len(value))

    print("-saving CSV...............")
    elapsed_time = save_csv(df)
    print(f"CSV saved in {elapsed_time:.4f} seconds")

    print("-generating charts...")
    plot_genres(df)
    plot_years(df)
    print("charts saved as PNG")

if __name__ == "__main__":
    main()