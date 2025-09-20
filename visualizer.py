import matplotlib.pyplot as plt
import pandas as pd

def plot_genres(df):
    """generates a bar chart showing the number of games by genre"""
    df["genre"].value_counts().plot(kind="bar")
    plt.title("Games by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Quantity")
    plt.tight_layout()
    plt.savefig("games_by_genre.png")
    plt.close()

def plot_years(df):
    """generates a line chart showing games released by year"""
    df["year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year
    df["year"].value_counts().sort_index().plot(kind="line", marker="o")
    plt.title("Games Released by Year")
    plt.xlabel("Year")
    plt.ylabel("Quantity")
    plt.tight_layout()
    plt.savefig("games_by_year.png")
    plt.close()