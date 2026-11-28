# CREATOR INSIGHT
### A YouTube Creator and Sentiment Analytics Platform

**Creator Insight** is a data analytics platform developed to study YouTube creator performance and understand audience reactions through sentiment analysis.

The project collects channel, video and comment data using the **YouTube Data API v3**, processes it using **Python and Pandas**, and analyzes audience comments using **NLTK VADER**. The processed data is stored in **MySQL** and presented through a web-based dashboard and interactive Tableau visualizations.

---

## Project Overview

Understanding audience engagement and reactions is important when evaluating digital content creators.

Creator Insight brings creator statistics, video performance and audience sentiment together in one platform. It transforms raw YouTube data into structured information and meaningful visual insights.

### Project Highlights

| Metric | Project Data |
|---|---:|
| YouTube Creators | 5 |
| Videos Collected | 100 |
| Comments Analyzed | 2,000 |
| Positive Comments | 527 |
| Neutral Comments | 1,341 |
| Negative Comments | 132 |

---

## Key Features

- **YouTube Data Collection:** Collects creator, channel, video and comment information using YouTube Data API v3.
- **Data Preprocessing:** Cleans and organizes collected datasets using Python and Pandas.
- **Sentiment Analysis:** Uses NLTK VADER to analyze audience comments.
- **Sentiment Classification:** Categorizes comments into Positive, Neutral and Negative.
- **MySQL Database:** Stores creator, video and comment information in relational tables.
- **Flask Backend:** Provides APIs to retrieve and serve database information.
- **Web Dashboard:** Displays creator statistics, video performance and audience insights.
- **Tableau Visualization:** Provides additional analytical dashboards for exploring creator performance and audience sentiment.

---

## Technology Stack

| Component | Technology |
|---|---|
| Data Collection | YouTube Data API v3 |
| Programming Language | Python |
| Data Processing | Pandas |
| Natural Language Processing | NLTK |
| Sentiment Analysis | VADER |
| Database | MySQL |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Browser Charts | Chart.js |
| Data Visualization | Tableau |

---

## System Architecture

The project follows a data pipeline that connects data collection, processing, storage and visualization.

**YouTube Data API → Python ETL Pipeline → MySQL Database → Flask Backend → Web Dashboard**

Tableau is also used to create additional analytical visualizations.

### Architecture and Database Design

![Proposed System Architecture and Database Design](./Proposed%20System%20Architecture%20and%20Database%20Design.png)

---

## Project Workflow

**1. Data Collection**

YouTube Data API v3 is used to collect channel information, video statistics and audience comments from five selected creators.

**2. Data Preprocessing**

Python and Pandas are used to clean, organize and prepare the collected data for analysis.

**3. Sentiment Analysis**

NLTK VADER analyzes the text of YouTube comments and generates sentiment scores. Comments are classified into three categories:

- Positive
- Neutral
- Negative

**4. Database Storage**

The processed information is stored in MySQL using three main tables:

- `creators` – stores creator and channel information.
- `videos` – stores video details and performance statistics.
- `comments` – stores comment text, likes and sentiment results.

**5. Backend Development**

Flask connects the frontend with the MySQL database through API endpoints.

**6. Dashboard and Visualization**

The frontend displays creator performance, video analytics and audience sentiment. Tableau provides additional interactive visualizations.

---

## Sentiment Analysis Results

The sentiment analysis was performed on 2,000 YouTube comments.

| Sentiment | Number of Comments |
|---|---:|
| Positive | 527 |
| Neutral | 1,341 |
| Negative | 132 |
| **Total** | **2,000** |

These results provide an overview of audience reactions across the selected creators and their videos.

---

## Project Directory Structure

```text
YouTube_Creator_Sentiment_Analytics/
│
├── backend/
│   ├── app.py
│   └── db.py
│
├── data/
│   ├── raw/
│   │   ├── channel_data.csv
│   │   ├── comments_data.csv
│   │   └── video_data.csv
│   │
│   └── processed/
│       ├── comments_with_sentiment.csv
│       ├── final_processed_data.csv
│       └── video_data_with_images.csv
│
├── frontend/
│   ├── images/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── images/
│   ├── creators/
│   └── thumbnails/
│
├── src/
│   ├── collect_data.py
│   ├── collect_comments.py
│   ├── create_processed_dataset.py
│   ├── download_images.py
│   ├── load_database.py
│   └── sentiment_analysis.py
│
├── Proposed System Architecture and Database Design.png
├── README.md
├── .gitignore
└── LICENSE
```

---

## Running the Project Locally

### Prerequisites

- Python
- MySQL Server
- YouTube Data API v3 API key
- Required Python libraries
- A code editor such as Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/JeegnasaMak/creator-insight-youtube-sentiment-analytics.git
```

### 2. Navigate to the Project

```bash
cd creator-insight-youtube-sentiment-analytics
```

### 3. Set Up the Database

Create a MySQL database named:

```sql
CREATE DATABASE youtube_analytics;
```

Create the required tables: `creators`, `videos` and `comments`, using the database schema provided with the project.

### 4. Configure Credentials

Configure the YouTube API key and MySQL connection details according to the project configuration.

Do not upload API keys, passwords or other private credentials to GitHub.

### 5. Start the Flask Backend

Open a terminal:

```powershell
cd backend
python app.py
```

The Flask application runs locally at:

```text
http://127.0.0.1:5000
```

### 6. Start the Frontend

Open a second terminal:

```powershell
cd frontend
python -m http.server 5500
```

Open the dashboard in your browser:

```text
http://localhost:5500
```

Keep both terminals running while using the application.

---

## Tableau Dashboard

The project also includes an interactive Tableau dashboard for analyzing creator performance, video statistics and audience sentiment.

**View the Tableau Dashboard:**

[YouTube Creator & Sentiment Analytics – Tableau Public](https://public.tableau.com/views/YouTubeCreatorSentimentAnalyticsDashboard_68/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

---

## Project Objective

The objective of Creator Insight is to demonstrate how data engineering and analytics technologies can be integrated to collect, process, store and analyze real-world YouTube data.

The project combines API-based data acquisition, data preprocessing, Natural Language Processing, relational database management, backend development and data visualization in one application.

---

## Project Status

**Completed – Academic Data Engineering Mini Project**

The project includes a complete data collection and processing workflow, sentiment analysis, MySQL database integration, Flask backend, web-based analytics dashboard and Tableau visualizations.

The current implementation analyzes data collected from five YouTube creators, covering 100 videos and 2,000 audience comments.

---

## Future Scope

- Add more YouTube creators and videos.
- Schedule automated data collection and database updates.
- Analyze audience sentiment over different time periods.
- Introduce additional engagement and performance metrics.
- Explore advanced sentiment analysis and predictive analytics.

---

## Author

**Jeegnasa Makwana**

Data Engineering Mini Project  
Department of Computer Engineering
