import pandas as pd
import mysql.connector

# ==============================
# MYSQL CONFIGURATION
# ==============================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "SQL_PASSWORD",
    "database": "youtube_analytics"
}

# ==============================
# LOAD DATA
# ==============================

channel_df = pd.read_csv(
    "data/raw/channel_data.csv"
)

video_df = pd.read_csv(
    "data/processed/video_data_with_images.csv"
)

comments_df = pd.read_csv(
    "data/processed/comments_with_sentiment.csv"
)

# ==============================
# CONVERT DATES
# ==============================

video_df["upload_date"] = pd.to_datetime(
    video_df["upload_date"],
    utc=True
).dt.strftime("%Y-%m-%d %H:%M:%S")

comments_df["comment_date"] = pd.to_datetime(
    comments_df["comment_date"],
    utc=True
).dt.strftime("%Y-%m-%d %H:%M:%S")

# ==============================
# CONNECT TO MYSQL
# ==============================

connection = mysql.connector.connect(**DB_CONFIG)
cursor = connection.cursor()

print("Connected to MySQL successfully!")

# ==============================
# CLEAR OLD DATA
# ==============================

cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

cursor.execute("DELETE FROM comments")
cursor.execute("DELETE FROM videos")
cursor.execute("DELETE FROM creators")

cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

connection.commit()

print("Old data cleared!")

# ==============================
# INSERT CREATORS
# ==============================

creator_ids = {}

for _, row in channel_df.iterrows():

    query = """
        INSERT INTO creators
        (
            channel_id,
            creator_name,
            creator_description,
            creator_image,
            subscribers,
            total_views,
            total_videos
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        row["channel_id"],
        row["creator_name"],
        row["creator_description"],
        row["creator_image"],
        int(row["subscribers"]),
        int(row["total_views"]),
        int(row["total_videos"])
    )

    cursor.execute(query, values)

    creator_ids[row["channel_id"]] = cursor.lastrowid

connection.commit()

print("Creators inserted:", len(creator_ids))

# ==============================
# INSERT VIDEOS
# ==============================

for _, row in video_df.iterrows():

    creator_id = creator_ids[row["channel_id"]]

    query = """
        INSERT INTO videos
        (
            video_id,
            creator_id,
            video_title,
            video_thumbnail,
            upload_date,
            views,
            likes,
            comment_count
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        row["video_id"],
        creator_id,
        row["video_title"],
        row["video_thumbnail"],
        row["upload_date"],
        int(row["views"]),
        int(row["likes"]),
        int(row["comment_count"])
    )

    cursor.execute(query, values)

connection.commit()

print("Videos inserted:", len(video_df))

# ==============================
# INSERT COMMENTS
# ==============================

for _, row in comments_df.iterrows():

    query = """
        INSERT INTO comments
        (
            video_id,
            comment_text,
            comment_date,
            comment_likes,
            sentiment,
            sentiment_score
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        row["video_id"],
        row["comment_text"],
        row["comment_date"],
        int(row["comment_likes"]),
        row["sentiment"],
        float(row["sentiment_score"])
    )

    cursor.execute(query, values)

connection.commit()

print("Comments inserted:", len(comments_df))

# ==============================
# CLOSE CONNECTION
# ==============================

cursor.close()
connection.close()

print("\n====================================")
print("DATABASE LOADING COMPLETED")
print("====================================")
print("Creators :", len(creator_ids))
print("Videos   :", len(video_df))
print("Comments :", len(comments_df))