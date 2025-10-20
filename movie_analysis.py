import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk, Button

df = pd.read_csv("movies.csv")

def show_genre_average_chart():
    avg_by_genre = df.groupby("Genre")["Rating"].mean()
    plt.figure(figsize=(8, 5))
    avg_by_genre.plot(kind="bar", color="skyblue", edgecolor="black")
    plt.title("Average Rating by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Average Rating")
    plt.ylim(0, 10)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.show()

def show_highly_rated_chart():
    highly_rated = df[df["Rating"] > 8][["Title", "Rating"]]
    plt.figure(figsize=(10, 5))
    plt.barh(highly_rated["Title"], highly_rated["Rating"], color="lightgreen", edgecolor="black")
    plt.title("Films Rated Above 8")
    plt.xlabel("Rating")
    plt.xlim(8, 10)
    plt.grid(axis="x", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.show()

def show_best_film():
    best = df.sort_values("Rating", ascending=False).iloc[0]
    print(f"\nBest rated film: {best['Title']} ({best['Rating']})")

window = Tk()
window.title("Movie Ratings Analyzer")
window.geometry("300x200")

Button(window, text="Genre Average Chart", command=show_genre_average_chart).pack(pady=10)
Button(window, text="Highly Rated Films", command=show_highly_rated_chart).pack(pady=10)
Button(window, text="Best Rated Film (Console)", command=show_best_film).pack(pady=10)

window.mainloop()