# E-commerce Recommendation System

**Project Status:** In Development

## Project Overview

An end-to-end, production-style machine learning recommendation system designed to deliver personalized product recommendations using large-scale customer interaction and product data.

The project implements a multi-stage recommendation architecture consisting of candidate retrieval, ranking and re-ranking, supported by real-time event streaming, distributed data processing, automated model training, experiment tracking and MLOps monitoring.

## Technologies

### Programming and Data Processing

- Python
- SQL
- PySpark
- Pandas
- NumPy

### Machine Learning and Deep Learning

- Scikit-learn
- TensorFlow
- Keras
- LightGBM
- PySpark MLlib
- FAISS

### Data Engineering and Storage

- Apache Kafka
- SeaweedFS (S3-compatible object storage)
- Redis
- Apache Airflow

### MLOps and Deployment

- MLflow
- FastAPI
- Docker Compose
- Prometheus
- Grafana
- GitHub Actions
- Git

## Dataset

Amazon Reviews 2023 - Video Games

- Approximately 4.6 million ratings
- Approximately 2.8 million users
- Approximately 137,000 products
- User and product identifiers
- Product ratings
- Interaction timestamps
- Product titles and categories

The dataset contains historical ratings rather than actual shopping cart or clickstream events. Historical interactions will be replayed through Kafka to simulate streaming behavior.

## Machine Learning Algorithms

- Popularity-Based Recommendation
- Content-Based Filtering
- Item-to-Item Collaborative Filtering
- Alternating Least Squares (ALS)
- FP-Growth Association Rule Mining
- Two-Tower Neural Recommendation Model
- SASRec Sequential Recommendation
- LightGBM Ranking
- Deep & Cross Network (DCN)

## Project Objectives

- Process millions of customer-product interactions
- Implement Kafka-based event streaming
- Build an S3-compatible data lake
- Develop distributed PySpark processing pipelines
- Perform data cleaning and feature engineering
- Prevent temporal data leakage
- Implement multiple recommendation algorithms
- Compare models against a popularity baseline
- Build a multi-stage recommendation system
- Handle new-user and new-product cold-start scenarios
- Store online features in Redis
- Automate model training and retraining
- Track experiments and model versions using MLflow
- Deploy recommendation endpoints using FastAPI
- Monitor application and model performance

## Project Architecture

### Offline Machine Learning Pipeline

Amazon Reviews Dataset
→ Apache Kafka
→ SeaweedFS Data Lake
→ PySpark Data Processing
→ Feature Engineering
→ Model Training
→ Model Evaluation
→ MLflow Model Registry

### Online Recommendation Pipeline

User Request
→ Candidate Retrieval using FAISS and ALS
→ Retrieve approximately 200 candidates
→ Ranking using LightGBM or DCN
→ Business Rules and Re-ranking
→ Return Top 10 Recommendations using FastAPI

Redis will provide online user and item features.

A popularity-based fallback will support new users.

## ML Pipeline Orchestration

Apache Airflow will orchestrate:

- Data ingestion workflows
- Data validation
- Data preprocessing
- Feature engineering
- Model training
- Model evaluation
- Model registration
- Scheduled model retraining

## Model Evaluation Metrics

- Recall@100
- NDCG@10
- Performance lift over popularity baseline

Evaluation will use chronological data splits to prevent data leakage.

## Deployment and Monitoring

- FastAPI for recommendation inference
- MLflow for experiment tracking and model versioning
- Redis for low-latency feature retrieval
- Docker Compose for local infrastructure
- Prometheus for metrics collection
- Grafana for monitoring dashboards
- GitHub Actions for continuous integration

## Monitoring Objectives

- API response latency
- API error rates
- Kafka consumer lag
- Data quality
- Model drift
- Recommendation performance
- Pipeline execution reliability

The target API p95 latency is below 100 milliseconds. Actual performance will be measured after implementation.

## Implementation Roadmap

### Phase 1 - Infrastructure and Setup

- Local development environment
- GitHub repository
- Docker infrastructure
- Dataset acquisition
- Configuration and dependency management

### Phase 2 - Data Engineering

- Kafka producers and consumers
- SeaweedFS data lake
- PySpark feature engineering
- SQL validation
- Redis feature storage

### Phase 3 - Machine Learning

- Recommendation algorithms
- Model training
- Ranking and retrieval
- Model evaluation
- MLflow experiment tracking

### Phase 4 - MLOps and Deployment

- Airflow DAGs
- FastAPI deployment
- Model retraining
- Prometheus and Grafana monitoring

## Implementation Status

Project status : In Development.

Source code, pipeline configurations, architecture diagrams, evaluation reports and deployment documentation will be added progressively.

All performance metrics will be reported based on actual measured results.
