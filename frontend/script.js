const API = "http://127.0.0.1:5000";


// ==============================
// SUMMARY
// ==============================

async function loadSummary() {

    const response = await fetch(`${API}/api/summary`);
    const data = await response.json();

    document.getElementById("totalCreators").textContent =
        data.total_creators;

    document.getElementById("totalVideos").textContent =
        data.total_videos;

    document.getElementById("totalComments").textContent =
        Number(data.total_comments).toLocaleString();

    document.getElementById("totalViews").textContent =
        Number(data.total_views).toLocaleString();

    document.getElementById("totalLikes").textContent =
        Number(data.total_likes).toLocaleString();
}


// ==============================
// CREATOR IMAGE PATH
// ==============================

function getCreatorImage(creatorName) {

    if (creatorName === "Mythpat") {
        return "images/creators/Mythpat_new.jpg";
    }

    return `images/creators/${encodeURIComponent(creatorName)}.jpg`;
}


// ==============================
// CREATORS
// ==============================

async function loadCreators() {

    const response = await fetch(`${API}/api/creators`);
    const creators = await response.json();

    const container =
        document.getElementById("creatorContainer");

    container.innerHTML = "";

    creators.forEach(creator => {

        const card = document.createElement("div");

        card.className = "creator-card";

        card.innerHTML = `

            <img
                src="${getCreatorImage(creator.creator_name)}"
                alt="${creator.creator_name}"
            >

            <h3>${creator.creator_name}</h3>

            <div class="creator-stat">
                <span>Subscribers</span>
                <strong>
                    ${Number(creator.subscribers).toLocaleString()}
                </strong>
            </div>

            <div class="creator-stat">
                <span>Total Views</span>
                <strong>
                    ${Number(creator.total_views).toLocaleString()}
                </strong>
            </div>

            <div class="creator-stat">
                <span>Videos</span>
                <strong>
                    ${Number(creator.total_videos).toLocaleString()}
                </strong>
            </div>

        `;

        container.appendChild(card);
    });
}


// ==============================
// OVERALL SENTIMENT
// ==============================

async function loadSentiment() {

    const response = await fetch(`${API}/api/sentiment`);
    const data = await response.json();

    const labels = data.map(item => item.sentiment);
    const values = data.map(item => item.count);

    new Chart(
        document.getElementById("sentimentChart"),
        {
            type: "doughnut",

            data: {
                labels: labels,

                datasets: [{
                    data: values,
                    backgroundColor: [
                        "#10b981",
                        "#94a3b8",
                        "#ef4444"
                    ],
                    borderWidth: 0
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                cutout: "68%",

                plugins: {
                    legend: {
                        position: "bottom",

                        labels: {
                            padding: 20,
                            usePointStyle: true
                        }
                    }
                }
            }
        }
    );
}


// ==============================
// CREATOR-WISE SENTIMENT
// ==============================

async function loadCreatorSentiment() {

    const response =
        await fetch(`${API}/api/creator-sentiment`);

    const data = await response.json();

    const creators = [
        ...new Set(
            data.map(item => item.creator_name)
        )
    ];

    const sentiments = [
        "Positive",
        "Neutral",
        "Negative"
    ];

    const colors = [
        "#10b981",
        "#94a3b8",
        "#ef4444"
    ];

    const datasets = sentiments.map((sentiment, index) => {

        return {
            label: sentiment,

            data: creators.map(creator => {

                const item = data.find(
                    x =>
                        x.creator_name === creator &&
                        x.sentiment === sentiment
                );

                return item ? item.count : 0;
            }),

            backgroundColor: colors[index],

            borderRadius: 5
        };
    });

    new Chart(
        document.getElementById("creatorSentimentChart"),
        {
            type: "bar",

            data: {
                labels: creators,
                datasets: datasets
            },

            options: {

                responsive: true,
                maintainAspectRatio: false,

                interaction: {
                    mode: "index",
                    intersect: false
                },

                plugins: {

                    legend: {
                        position: "bottom",

                        labels: {
                            usePointStyle: true,
                            padding: 15
                        }
                    }
                },

                scales: {

                    x: {
                        grid: {
                            display: false
                        }
                    },

                    y: {
                        beginAtZero: true,

                        grid: {
                            color: "#eef2f7"
                        }
                    }
                }
            }
        }
    );
}


// ==============================
// TOP VIDEOS
// ==============================

async function loadTopVideos() {

    const response =
        await fetch(`${API}/api/top-videos`);

    const videos = await response.json();

    const container =
        document.getElementById("videoContainer");

    container.innerHTML = "";

    videos.forEach(video => {

        const card = document.createElement("div");

        card.className = "video-card";

        card.innerHTML = `

            <img
                src="${video.video_thumbnail}"
                alt="Video Thumbnail"
            >

            <div class="video-card-content">

                <h3>
                    ${video.video_title}
                </h3>

                <div class="video-creator">
                    ${video.creator_name}
                </div>

                <div class="video-stats">

                    <span>
                        👁 ${Number(video.views).toLocaleString()}
                    </span>

                    <span>
                        ❤️ ${Number(video.likes).toLocaleString()}
                    </span>

                    <span>
                        💬 ${Number(video.comment_count).toLocaleString()}
                    </span>

                </div>

            </div>
        `;

        container.appendChild(card);
    });
}


// ==============================
// RECENT COMMENTS
// ==============================

async function loadComments() {

    const response =
        await fetch(`${API}/api/comments`);

    const comments = await response.json();

    const container =
        document.getElementById("commentContainer");

    container.innerHTML = "";

    comments.slice(0, 10).forEach(comment => {

        const card = document.createElement("div");

        card.className = "comment-card";

        let sentimentClass = "sentiment-neutral";

        if (comment.sentiment === "Positive") {
            sentimentClass = "sentiment-positive";
        }

        if (comment.sentiment === "Negative") {
            sentimentClass = "sentiment-negative";
        }

        card.innerHTML = `

            <div class="comment-author">
                ${comment.creator_name}
            </div>

            <div class="comment-text">
                ${comment.comment_text}
            </div>

            <div class="comment-footer">

                <span>
                    ❤️ ${Number(comment.comment_likes).toLocaleString()}
                </span>

                <span class="sentiment-badge ${sentimentClass}">
                    ${comment.sentiment}
                </span>

            </div>

        `;

        container.appendChild(card);
    });
}


// ==============================
// LOAD EVERYTHING
// ==============================

loadSummary();
loadCreators();
loadSentiment();
loadCreatorSentiment();
loadTopVideos();
loadComments();