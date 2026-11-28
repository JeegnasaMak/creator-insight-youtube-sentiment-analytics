from googleapiclient.discovery import build
import pandas as pd
import os

API_KEY = "YOUR_API_KEY"

youtube = build("youtube", "v3", developerKey=API_KEY)

videos = pd.read_csv("data/raw/video_data.csv")

comments = []

for index, row in videos.iterrows():

    video_id = row["video_id"]

    print(
        f"Processing video {index + 1}/{len(videos)}: "
        f"{row['video_title']}"
    )

    try:

        response = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=20,
            textFormat="plainText"
        ).execute()

        for item in response.get("items", []):

            comment = item["snippet"]["topLevelComment"]["snippet"]

            comments.append({
                "video_id": video_id,
                "video_title": row["video_title"],
                "creator_name": row["creator_name"],
                "comment_text": comment["textDisplay"],
                "comment_date": comment["publishedAt"],
                "comment_likes": comment["likeCount"]
            })

    except Exception as e:

        print(
            f"Could not collect comments for "
            f"{row['video_title']}"
        )

        print("Reason:", e)

df = pd.DataFrame(comments)

os.makedirs("data/raw", exist_ok=True)

file_path = "data/raw/comments_data.csv"

df.to_csv(
    file_path,
    index=False
)

print("\n====================================")
print("COMMENTS COLLECTION COMPLETED")
print("====================================")

print("Videos processed:", len(videos))
print("Comments collected:", len(df))

print("\nComments by creator:")
print(
    df["creator_name"]
    .value_counts()
)

print("\nFile saved at:")
print(os.path.abspath(file_path))