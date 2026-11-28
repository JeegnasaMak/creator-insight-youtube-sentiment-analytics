# CREATOR INSIGHT
## A YouTube Creator and Sentiment Analytics Platform

**Creator Insight** is a YouTube analytics platform designed to analyze creator performance and understand audience reactions through sentiment analysis of YouTube comments.

The platform collects creator, video, and comment data using the **YouTube Data API v3**, processes the collected information using **Python and Pandas**, and performs sentiment analysis using **NLTK VADER**. The processed data is stored in a MySQL database and accessed through a Flask backend, while the frontend provides an interface to explore creator and audience insights.

---

## Project Overview

Understanding audience reactions is important for evaluating the performance and reach of digital content creators.

Creator Insight provides an analytical approach to this problem by collecting YouTube data, processing audience comments, classifying their sentiment, and presenting meaningful insights through a web-based platform.

The project integrates data acquisition, data preprocessing, Natural Language Processing (NLP), database management, backend development, and data visualization.

## Key Features

- **YouTube Data Collection:** Collect creator, channel, video, and comment information using YouTube Data API v3.
- **Data Preprocessing:** Clean, organize, and transform collected data using Python and Pandas.
- **Sentiment Analysis:** Analyze audience comments using NLTK VADER.
- **Sentiment Classification:** Categorize comments into Positive, Neutral, and Negative sentiments.
- **Database Management:** Store and manage creator, video, and comment information using MySQL.
- **Backend Integration:** Use Flask to handle backend operations and database connectivity.
- **Interactive Frontend:** Explore creator information and audience insights through a web interface.
- **Visual Analytics:** Understand sentiment patterns and creator performance through analytical visualizations.

---

## Technology Stack

| Component | Technologies |
|---|---|
| Data Collection | YouTube Data API v3 |
| Programming Language | Python |
| Data Processing | Pandas |
| Sentiment Analysis | NLTK VADER |
| Backend | Flask |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| Data Visualization | Tableau, where applicable |

---

## System Architecture and Database Design

The following diagram illustrates the proposed system architecture and database design of Creator Insight.

[Proposed System Architecture and Database Design.png](https://github.com/JeegnasaMak/creator-insight-youtube-sentiment-analytics/blob/main/Proposed%20System%20Architecture%20and%20Database%20Design.png "Proposed System Architecture and Database Design.png")

---

## Project Workflow

### 1. Data Collection
The YouTube Data API v3 is used to retrieve creator/channel information, video details, and audience comments.

### 2. Data Preprocessing
Python and Pandas are used to clean, organize, and prepare the collected datasets for further analysis.

### 3. Sentiment Analysis
NLTK VADER analyzes the textual comments and calculates sentiment scores. Based on these scores, comments are classified into:

- Positive
- Neutral
- Negative

### 4. Database Storage
The processed information is loaded into a MySQL database for structured storage and retrieval.

### 5. Backend Processing
The Flask backend connects the application with the database and handles the required application operations.

### 6. Frontend and Visualization
The frontend provides an interface to explore creator and audience information, while visual analytics help interpret sentiment patterns.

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

## Running the Project

### Prerequisites

- Python installed on your system
- MySQL Server
- YouTube Data API v3 API key
- Required Python libraries used by the project
- Visual Studio Code or another code editor

### Setup Instructions

**1. Clone the repository**

```bash
git clone https://github.com/JeegnasaMak/creator-insight-youtube-sentiment-analytics.git
```

**2. Navigate to the project directory**

```bash
cd creator-insight-youtube-sentiment-analytics
```

**3. Create and activate a virtual environment**

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

Install the Python packages required by the project. Refer to the imports in the source files or the project's dependency file, if included.

**5. Configure credentials**

Configure the YouTube Data API key and MySQL connection settings using environment variables. Do not place actual API keys or database passwords in the source code.

**6. Run the data collection and processing scripts**

The scripts in the `src/` directory handle data collection, preprocessing, sentiment analysis, image downloading, and database loading.

**7. Start the Flask backend**

Run the Flask application from the `backend/` directory using the configuration required by the application.

**8. Launch the frontend**

Open `frontend/index.html` using Visual Studio Code Live Server or another local web server.

---

## Data Privacy and Security

- API keys and database credentials must not be committed to GitHub.
- Store sensitive configuration values in environment variables.
- Do not upload `.env` files or private credentials.
- Review datasets before publishing them.
- Avoid exposing commenter usernames or other personal information.
- Ensure that images and other third-party assets are shared only when permitted.

---

## Project Objective

The objective of Creator Insight is to demonstrate the practical integration of data acquisition, data preprocessing, Natural Language Processing, sentiment analysis, relational database management, backend development, and data visualization to generate meaningful insights from YouTube audience interactions.

---

## Project Status

Academic project developed to explore YouTube creator analytics and audience sentiment analysis.

This repository contains the project source code, data-processing workflow, application components, and system architecture documentation.

---

## Contributors

Add the names of the project contributors here.
