import pandas as pd
import os

# Load datasets
video_df = pd.read_csv(
    "data/processed/video_data_with_images.csv"
)

sentiment_df = pd.read_csv(
    "data/processed/comments_with_sentiment.csv"
)

creator_df = pd.read_csv(
    "data/raw/channel_data.csv"
)

# Select creator information only
creator_info = creator_df[
    [
        "channel_id",
        "creator_image",
        "creator_description",
        "subscribers",
        "total_views",
        "total_videos"
    ]
]

# Add creator information using channel_id
video_df = video_df.merge(
    creator_info,
    on="channel_id",
    how="left",
    suffixes=("", "_creator")
)

# If creator_image already existed in video_df,
# keep the original one and remove duplicate columns
if "creator_image_creator" in video_df.columns:
    video_df["creator_image"] = video_df["creator_image"].fillna(
        video_df["creator_image_creator"]
    )
    video_df.drop(columns=["creator_image_creator"], inplace=True)

if "creator_description_creator" in video_df.columns:
    video_df["creator_description"] = video_df[
        "creator_description_creator"
    ]
    video_df.drop(columns=["creator_description_creator"], inplace=True)

if "subscribers_creator" in video_df.columns:
    video_df["subscribers"] = video_df["subscribers_creator"]
    video_df.drop(columns=["subscribers_creator"], inplace=True)

if "total_views_creator" in video_df.columns:
    video_df["total_views"] = video_df["total_views_creator"]
    video_df.drop(columns=["total_views_creator"], inplace=True)

if "total_videos_creator" in video_df.columns:
    video_df["total_videos"] = video_df["total_videos_creator"]
    video_df.drop(columns=["total_videos_creator"], inplace=True)

# Combine comments + video information
final_df = sentiment_df.merge(
    video_df[
        [
            "video_id",
            "channel_id",
            "creator_image",
            "video_thumbnail",
            "thumbnail_image_path",
            "upload_date",
            "views",
            "likes",
            "comment_count",
            "creator_description",
            "subscribers",
            "total_views",
            "total_videos"
        ]
    ],
    on="video_id",
    how="left"
)

# Create processed folder
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/final_processed_data.csv"

# Save final dataset
final_df.to_csv(
    output_path,
    index=False
)

print("\n====================================")
print("FINAL DATASET CREATED")
print("====================================")

print("Rows:", len(final_df))
print("Columns:", len(final_df.columns))

print("\nCreator distribution:")
print(
    final_df["creator_name"].value_counts()
)

print("\nSentiment distribution:")
print(
    final_df["sentiment"].value_counts()
)

print("\nCreator images available:")
print(
    final_df["creator_image"].notna().sum(),
    "out of",
    len(final_df)
)

print("\nColumns:")
print(final_df.columns.tolist())

print("\nFile saved at:")
print(os.path.abspath(output_path))