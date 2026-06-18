# Bank Analytics & Fraud Detection System

## Project Description

The Bank Analytics & Fraud Detection System is a data analytics project that generates banking data, stores it in SQL Server, and performs customer segmentation, fraud detection, loan risk analysis, and business reporting using SQL, Python, and PySpark. The project also includes data visualization to provide meaningful insights from banking operations. Docker is used to create a consistent and portable execution environment.

## Features

* Customer Segmentation
* Fraud Detection
* Loan Risk Analysis
* Transaction Analysis
* Banking Data Analytics
* Data Visualization
* SQL Server Integration
* PySpark Processing
* Docker Containerization

## Technologies Used

* Python
* SQL Server
* PySpark
* Docker
* JupyterLab
* VS Code
* Git
* GitHub

## Libraries Used

* pandas
* numpy
* pyodbc
* matplotlib
* pyspark
* findspark
* pyarrow
* jupyterlab

## Project Structure

```text
project/
│
├── generate_data.py
├── queries and visualization on vs code.py
├── queries and visualization on pyspark.ipynb
├── customers.csv
├── accounts.csv
├── loans.csv
├── transactions.csv
├── Dockerfile
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run Project

Start JupyterLab:

```bash
python -m jupyter lab
```

Open and run:

* generate_data.py
* queries and visualization on pyspark.ipynb

## Docker Commands

Build Docker Image:

```bash
docker build -t bank-analytics .
```

Run Docker Container:

```bash
docker run bank-analytics
```

## Author

Sakshi Agarwal
