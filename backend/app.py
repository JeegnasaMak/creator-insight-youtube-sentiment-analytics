from flask import Flask, jsonify
from flask_cors import CORS
from db import get_connection

app = Flask(__name__)
CORS(app)


# ==============================
# HOME
# ==============================

@app.route("/")
def home():
    return jsonify({
        "message": "YouTube Creator & Sentiment Analytics Platform",
        "status": "Backend is running"
    })


# ==============================
# SUMMARY
# ==============================

@app.route("/api/summary")
def summary():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT COUNT(*) AS total_videos
        FROM videos
    """)
    total_videos = cursor.fetchone()["total_videos"]

    cursor.execute("""
        SELECT COUNT(*) AS total_comments
        FROM comments
    """)
    total_comments = cursor.fetchone()["total_comments"]

    cursor.execute("""
        SELECT
            COALESCE(SUM(views), 0) AS total_views,
            COALESCE(SUM(likes), 0) AS total_likes
        FROM videos
    """)
    result = cursor.fetchone()

    cursor.execute("""
        SELECT COUNT(*) AS total_creators
        FROM creators
    """)
    total_creators = cursor.fetchone()["total_creators"]

    connection.close()

    return jsonify({
        "total_creators": total_creators,
        "total_videos": total_videos,
        "total_comments": total_comments,
        "total_views": result["total_views"],
        "total_likes": result["total_likes"]
    })


# ==============================
# ALL CREATORS
# ==============================

@app.route("/api/creators")
def creators():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            id,
            channel_id,
            creator_name,
            creator_description,
            creator_image,
            subscribers,
            total_views,
            total_videos
        FROM creators
        ORDER BY total_views DESC
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# ALL VIDEOS
# ==============================

@app.route("/api/videos")
def videos():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            v.video_id,
            c.creator_name,
            v.video_title,
            v.video_thumbnail,
            v.upload_date,
            v.views,
            v.likes,
            v.comment_count
        FROM videos v
        JOIN creators c
        ON v.creator_id = c.id
        ORDER BY v.views DESC
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# ALL COMMENTS
# ==============================

@app.route("/api/comments")
def comments():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            c.id,
            c.video_id,
            v.video_title,
            cr.creator_name,
            c.comment_text,
            c.comment_likes,
            c.sentiment,
            c.sentiment_score,
            c.comment_date
        FROM comments c
        JOIN videos v
        ON c.video_id = v.video_id
        JOIN creators cr
        ON v.creator_id = cr.id
        ORDER BY c.comment_date DESC
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# OVERALL SENTIMENT
# ==============================

@app.route("/api/sentiment")
def sentiment():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            sentiment,
            COUNT(*) AS count
        FROM comments
        GROUP BY sentiment
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# CREATOR-WISE SENTIMENT
# ==============================

@app.route("/api/creator-sentiment")
def creator_sentiment():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            cr.creator_name,
            c.sentiment,
            COUNT(*) AS count
        FROM comments c
        JOIN videos v
        ON c.video_id = v.video_id
        JOIN creators cr
        ON v.creator_id = cr.id
        GROUP BY cr.creator_name, c.sentiment
        ORDER BY cr.creator_name
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# TOP VIDEOS
# ==============================

@app.route("/api/top-videos")
def top_videos():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            v.video_id,
            c.creator_name,
            v.video_title,
            v.video_thumbnail,
            v.views,
            v.likes,
            v.comment_count
        FROM videos v
        JOIN creators c
        ON v.creator_id = c.id
        ORDER BY v.views DESC
        LIMIT 10
    """)

    data = cursor.fetchall()

    connection.close()

    return jsonify(data)


# ==============================
# RUN SERVER
# ==============================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )