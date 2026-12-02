# Swiggy-Delivery-Time-Prediction
## Project Overview
This project aims to predict food delivery time using Machine Learning techniques. It uses historical Swiggy delivery data to estimate the time required to deliver an order based on various factors related to the delivery process.

The project uses an XGBoost Regression model integrated into a Scikit-learn pipeline and deployed using Streamlit.

## Problem Statement
Accurately predicting food delivery time helps improve customer satisfaction, delivery planning, and operational efficiency.

## Dataset
- Total records: 45,502
- Target variable: `time_taken`
- Includes restaurant location, delivery partner details, order information, and other delivery-related features.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- SciPy
- Scikit-Optimize
- Streamlit

## Project Workflow
1. Data Loading
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Building using XGBoost Regression
6. Hyperparameter Optimization
7. Model Evaluation
8. Model Saving using Pickle
9. Deployment using Streamlit

## Machine Learning Model
- Algorithm: XGBoost Regressor
- Objective: Regression
- Random State: 42
- Hyperparameter tuning: GridSearchCV and Bayesian Optimization

## Model Deployment
The trained machine learning pipeline is saved as `swiggy_model.pkl` and integrated into a Streamlit application for delivery-time predictions.

## Installation and Setup

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## Project Structure

```text
Swiggy Project/
│
├── app.py
├── swiggy_model.pkl
├── requirements.txt
├── README.md
└── test_model.py
```

## Future Improvements
- Improve prediction accuracy through further feature engineering.
- Experiment with additional regression algorithms.
- Enhance the Streamlit user interface.
- Integrate real-time delivery data.

## Author
Machine Learning and Data Science Enthusiast
