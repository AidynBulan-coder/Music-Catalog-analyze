import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# #1
df = pd.read_excel("music_catalog.xlsx")
# print(df[0:10])
is_favorite_1_count = (df["Is_Favorite"] == 1).sum()
# print("Количество исфаворит 1: "+ str(is_favorite_1_count))
Avg_User_Rating = (df["User_Rating"]).mean()
# print("Средний рейтинг пользовательей: "+str(Avg_User_Rating))
# #2
# print(df[((df["Streams_million"] >= 200) & (df["User_Rating"] >= 8))
# ])

# def popular_tracks(df):
#     filtered = df[df["Genre"] == "Pop"]
#     for _, row in filtered.iterrows():
#         yield row
# def popular_15_tracks(df):
#     for _, row in df.head(15).iterrows():
#         yield {
#             "Title": row["Title"],
#             "Artist": row["Artist"],
#             "Streams_million": row["Streams_million"],
#             "User_Rating": row["User_Rating"]
#         }
# for track in popular_15_tracks(df):
#     print(track)
# #3
# df["success_per_award"] = df.apply(
#     lambda row: row["Streams_million"] / (row["Awards_won"] + 1),
#     axis=1
# )
# print(df["success_per_award"].sort_values(ascending=False).head(10))
# #4
# artist_is_favorite_1_count = (
#     df[df["Is_Favorite"] == 1]
#     .groupby("Artist")["Title"]
#     .count()
#     .sort_values(ascending=False)
#     .head(5)
#     )
# print(artist_is_favorite_1_count)
# #5
# print("Количество уникальных комбинаций: " + str(len(set(zip(df["Artist"], df["Genre"])))))
# #6
# num_data = df[["Streams_million","User_Rating","Duration_sec","BPM","Awards_won","Awards_nominated"]]
# num_data = num_data.to_numpy()
# favorite_streams = df[df["Is_Favorite"] == 1]["Streams_million"]
# streams_mean = np.mean(favorite_streams)
# streams_median = np.median(favorite_streams)
# streams_std = np.std(favorite_streams)
# max_streams_index = np.argmax(df["Streams_million"])
# #7
# favorite = df[df["Is_Favorite"] == 1]
# users_rating_df = favorite.pivot_table(
#     index="Genre",
#     columns="Country",
#     values="User_Rating",
#     aggfunc="mean"
# )
# success_per_award_df = favorite.pivot_table(
#     index="Genre",
#     columns="Country",
#     values="success_per_award",
#     aggfunc="mean"
# )
# users_rating_df.to_csv("student4_rating_pivot.csv")
# success_per_award_df.to_csv("student4_success_pivot.csv")
# #8
# sorted_fv_streams = df.sort_values("Streams_million",ascending=False)
# print(sorted_fv_streams.head(10))
# sorted_fv_by_rating = df.sort_values("User_Rating",ascending=False)
# print(sorted_fv_by_rating.head(10))
# #9
# fav = df[df["Is_Favorite"] == 1]
# plt.hist(fav["Streams_million"], bins=20)
# plt.title("Streams distribution (Favorite tracks)")
# plt.xlabel("Streams (million)")
# plt.ylabel("Count")
# plt.grid(True)

# plt.savefig("streams_hist.png")
# plt.show()
# plt.figure()

# plt.scatter(
#     fav["Streams_million"],
#     fav["User_Rating"],
#     c=fav["Genre"].astype("category").cat.codes
# )

# plt.title("Streams vs User Rating")
# plt.xlabel("Streams (million)")
# plt.ylabel("User Rating")
# plt.grid(True)

# plt.savefig("streams_scatter.png")
# plt.show()
#10
fav = df[df["Is_Favorite"] == 1]

# 1. Countplot Genre
plt.figure(figsize=(10,5))
sns.countplot(data=fav, x="Genre")
plt.title("Favorite tracks by Genre")
plt.xticks(rotation=45)
plt.savefig("genre_countplot.png")
plt.show()

# 2. Boxplot success_per_award
plt.figure(figsize=(10,5))
sns.boxplot(data=fav, x="Genre", y="success_per_award")
plt.title("Success per Award by Genre")
plt.xticks(rotation=45)
plt.savefig("genre_boxplot.png")
plt.show()

# 3. Heatmap correlation
cols = [
    "Streams_million",
    "User_Rating",
    "Duration_sec",
    "BPM",
    "Popularity",
    "Awards_won",
    "Awards_nominated"
]

corr = df[cols].corr()

plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()