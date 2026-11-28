import pandas as pd
import requests
import os
import re

os.makedirs("images/creators", exist_ok=True)
os.makedirs("images/thumbnails", exist_ok=True)

creator_df = pd.read_csv("data/raw/channel_data.csv")
video_df = pd.read_csv("data/raw/video_data.csv")


def clean_filename(name):
    return re.sub(r'[<>:"/\\|?*]', '', name).strip()


# Download creator images
for _, row in creator_df.iterrows():

    creator_name = row["creator_name"]
    image_url = row["creator_image"]

    filename = clean_filename(creator_name) + ".jpg"
    image_path = os.path.join("images", "creators", filename)

    try:
        response = requests.get(image_url, timeout=15)
        response.raise_for_status()

        with open(image_path, "wb") as f:
            f.write(response.content)

        print("Creator image downloaded:", creator_name)

    except Exception as e:
        print("Could not download creator image:", creator_name)
        print(e)


# Download video thumbnails
thumbnail_paths = []

for _, row in video_df.iterrows():

    video_id = row["video_id"]
    thumbnail_url = row["video_thumbnail"]

    thumbnail_path = os.path.join(
        "images",
        "thumbnails",
        video_id + ".jpg"
    )

    try:
        response = requests.get(thumbnail_url, timeout=15)
        response.raise_for_status()

        with open(thumbnail_path, "wb") as f:
            f.write(response.content)

        thumbnail_paths.append(thumbnail_path)

    except Exception as e:
        print("Could not download thumbnail:", video_id)
        print(e)
        thumbnail_paths.append("")


# Add local image paths
video_df["thumbnail_image_path"] = thumbnail_paths

video_df.to_csv(
    "data/processed/video_data_with_images.csv",
    index=False
)

print("\n====================================")
print("IMAGE DOWNLOAD COMPLETED")
print("====================================")

print("Creator images:", len(creator_df))
print("Video thumbnails:", len(video_df))

print("\nProcessed video dataset saved successfully!")