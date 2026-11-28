from googleapiclient.discovery import build
import pandas as pd
import os

API_KEY = "YOUR_API_KEY"

youtube = build("youtube", "v3", developerKey=API_KEY)

CHANNEL_HANDLES = [
    "@FukraInsaan",
    "@triggeredinsaan",
    "@SarthakkSachdeva",
    "@Mythpat",
    "@urmilaaa"
]

videos = []
creators = []

for handle in CHANNEL_HANDLES:

    print("\n====================================")
    print("Processing:", handle)
    print("====================================")

    response = youtube.channels().list(
        part="snippet,statistics,contentDetails",
        forHandle=handle
    ).execute()

    if not response.get("items"):
        print("Channel not found:", handle)
        continue

    channel = response["items"][0]

    channel_id = channel["id"]
    snippet = channel["snippet"]
    statistics = channel.get("statistics", {})
    uploads_playlist = channel["contentDetails"]["relatedPlaylists"]["uploads"]

    creator_name = snippet["title"]
    creator_image = snippet["thumbnails"]["high"]["url"]

    creators.append({
        "channel_id": channel_id,
        "creator_name": creator_name,
        "creator_description": snippet.get("description", ""),
        "creator_image": creator_image,
        "subscribers": statistics.get("subscriberCount", 0),
        "total_views": statistics.get("viewCount", 0),
        "total_videos": statistics.get("videoCount", 0)
    })

    print("Creator:", creator_name)
    print("Channel ID:", channel_id)

    video_ids = []
    next_page_token = None

    while len(video_ids) < 20:

        request = youtube.playlistItems().list(
            part="contentDetails",
            playlistId=uploads_playlist,
            maxResults=50,
            pageToken=next_page_token
        )

        result = request.execute()

        for item in result.get("items", []):

            video_ids.append(
                item["contentDetails"]["videoId"]
            )

            if len(video_ids) >= 20:
                break

        next_page_token = result.get("nextPageToken")

        if not next_page_token:
            break

    print("Videos found:", len(video_ids))

    for i in range(0, len(video_ids), 50):

        result = youtube.videos().list(
            part="snippet,statistics",
            id=",".join(video_ids[i:i + 50])
        ).execute()

        for video in result.get("items", []):

            video_snippet = video["snippet"]
            video_statistics = video.get("statistics", {})

            videos.append({
                "channel_id": channel_id,
                "creator_name": creator_name,
                "creator_image": creator_image,
                "video_id": video["id"],
                "video_title": video_snippet["title"],
                "video_thumbnail": video_snippet["thumbnails"]["high"]["url"],
                "upload_date": video_snippet["publishedAt"],
                "views": video_statistics.get("viewCount", 0),
                "likes": video_statistics.get("likeCount", 0),
                "comment_count": video_statistics.get("commentCount", 0)
            })


creator_df = pd.DataFrame(creators)
video_df = pd.DataFrame(videos)

os.makedirs("data/raw", exist_ok=True)

creator_df.to_csv(
    "data/raw/channel_data.csv",
    index=False
)

video_df.to_csv(
    "data/raw/video_data.csv",
    index=False
)

print("\n====================================")
print("DATA COLLECTION COMPLETED")
print("====================================")

print("Creators collected:", len(creator_df))
print("Videos collected:", len(video_df))

print("\nCreators:")
print(creator_df["creator_name"].to_string(index=False))

print("\nFiles saved successfully!")