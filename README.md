# 🚖 Uber Data Engineering Project

An end-to-end Data Engineering pipeline built using **Mage AI**, **Python**, **Google Cloud Platform (GCP)**, **BigQuery**, and **DBT** for processing and transforming Uber trip data into analytics-ready datasets.

---

## 📖 Overview

This project demonstrates the implementation of a modern data engineering workflow. The pipeline automates data ingestion, transformation, and loading processes while leveraging cloud technologies for scalable storage and analytics.

The primary objective is to process Uber trip data and prepare it for downstream analytics, reporting, and business intelligence applications.

---

## 📊 Dataset

The project uses Uber trip data containing information such as:

- Pickup Location
- Dropoff Location
- Trip Distance
- Passenger Count
- Fare Amount
- Pickup Date & Time
- Dropoff Date & Time
- Vendor Information

The raw dataset is transformed into structured, analytics-ready tables.

---

## 🛠️ Tech Stack

### Programming Languages
- Python
- SQL

### Data Engineering Tools
- Mage AI
- DBT (Data Build Tool)

### Cloud Platform
- Google Cloud Platform (GCP)
- Google BigQuery

### Version Control
- Git
- GitHub

---

## 🏗️ Project Architecture

```text
Raw Uber Data
       │
       ▼
 Data Loaders
       │
       ▼
 Data Transformation
       │
       ▼
 Data Exporters
       │
       ▼
 Google BigQuery
       │
       ▼
      DBT
       │
       ▼
 Analytics Ready Tables
```

---

## 📂 Project Structure

```text
uber-data-engineering-project
│
├── charts/
├── custom/
├── data_exporters/
├── data_loaders/
├── dbt/
├── extensions/
├── interactions/
├── pipelines/
├── scratchpads/
├── transformers/
├── utils/
│
├── io_config.yaml
├── metadata.yaml
├── requirements.txt
└── README.md
```

---

## ⚙️ Workflow

### 1. Data Ingestion
- Load Uber trip data using Mage AI.
- Validate schema and input data.

### 2. Data Transformation
- Clean missing and inconsistent values.
- Standardize data formats.
- Create derived features for analytics.

### 3. Data Export
- Export processed data to Google BigQuery.

### 4. Data Modeling
- Use DBT to create analytical models.
- Build structured datasets for reporting.

### 5. Analytics Layer
- Generate final tables optimized for dashboards and business analysis.

---

## ✨ Key Features

- End-to-End ETL Pipeline
- Automated Data Processing
- Cloud-Based Data Warehousing
- BigQuery Integration
- DBT Data Modeling
- Modular Pipeline Architecture
- Scalable Data Engineering Workflow

---

## 📈 Results

Successfully developed a complete data pipeline capable of:

- Processing raw Uber trip data
- Performing automated transformations
- Loading data into Google BigQuery
- Creating analytics-ready datasets using DBT
- Supporting reporting and business intelligence workflows

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/Garv87654/uber-data-engineering-project.git
```

### Navigate to the Project Directory

```bash
cd uber-data-engineering-project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Mage AI

```bash
mage start uber_de_project
```

### Run the Pipeline

Open the Mage AI interface and execute the pipeline blocks in sequence.

---

## 🔮 Future Enhancements

- Real-Time Data Streaming
- Apache Airflow Orchestration
- Docker Containerization
- CI/CD Integration
- Data Quality Monitoring
- Automated Pipeline Scheduling

---

## 👨‍💻 Author

**Garv Mahajan**

B.Tech Computer Engineering  
Thapar Institute of Engineering & Technology (TIET)

GitHub: https://github.com/Garv87654

---

## ⭐ Acknowledgements

This project was developed as a hands-on implementation of modern Data Engineering concepts including ETL pipelines, cloud data warehousing, and data modeling practices.
