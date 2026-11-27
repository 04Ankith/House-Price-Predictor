
# House Price Prediction

## Project Overview

This project aims to predict house prices based on various property characteristics using Machine Learning regression algorithms.

The project follows an end-to-end Machine Learning workflow, starting from data exploration and preprocessing to model training, evaluation, model selection, and deployment through a Streamlit web application.

Users can enter house details through the web interface and receive an estimated house price.

## Problem Statement

Predicting house prices manually can be difficult because property prices depend on several factors, such as:

- Area of the property
- Number of bedrooms and bathrooms
- Number of stories
- Parking availability
- Main road access
- Guestroom and basement availability
- Hot water heating and air conditioning
- Preferred area
- Furnishing status

The objective is to build a regression model that learns the relationship between these features and house prices.

## Dataset

The project uses `Housing.csv`.

- Number of records: 545
- Target variable: `price`
- Numerical features: 5
- Categorical features: 7

### Features

**Numerical Features**
- area
- bedrooms
- bathrooms
- stories
- parking

**Categorical Features**
- mainroad
- guestroom
- basement
- hotwaterheating
- airconditioning
- prefarea
- furnishingstatus

**Target Variable**
- price

## Machine Learning Workflow

### 1. Data Exploration and Preprocessing

- Inspected dataset structure and data types.
- Checked for missing values and duplicate records.
- Separated independent variables and target variable.
- Identified numerical and categorical features.
- Applied One-Hot Encoding to categorical features.
- Used StandardScaler for numerical features in Ridge Regression.
- Used ColumnTransformer and Pipeline to combine preprocessing and model training.

### 2. Train-Test Split

- Training data: 80%
- Testing data: 20%
- Random state: 42

### 3. Models Implemented

The following regression algorithms were implemented and evaluated:

1. Multiple Linear Regression
2. Ridge Regression
3. Random Forest Regression

Hyperparameter tuning was also performed using:

- GridSearchCV for Ridge Regression
- RandomizedSearchCV for Random Forest Regression

### 4. Model Evaluation

Models were evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)
- 5-Fold Cross-Validation

Residual analysis and actual-versus-predicted visualizations were also performed.

## Model Comparison

The following results were obtained on the test dataset:

| Model | R² Score | MAE | RMSE |
|---|---:|---:|---:|
| Multiple Linear Regression | 0.6529 | 970,043 | 1,324,507 |
| Ridge Regression | 0.6521 | 971,370 | 1,326,096 |
| Tuned Ridge Regression | 0.6455 | 979,664 | 1,338,647 |
| Random Forest Regression | 0.6172 | 1,010,224 | 1,391,037 |
| Tuned Random Forest | 0.6031 | 1,047,961 | 1,416,342 |

### Final Model Selection

Multiple Linear Regression was selected as the final model because it achieved the best test-set performance among the evaluated models.

- R² Score: 0.6529
- MAE: 970,043
- RMSE: 1,324,507

The complete preprocessing and prediction pipeline was saved using Joblib.

## Streamlit Application

A web application was developed using Streamlit to make the trained model accessible through an interactive interface.

### Application Features

- Input house characteristics through interactive widgets.
- Select categorical property features.
- Predict house prices using the saved ML pipeline.
- Display the estimated house price.

## Project Structure

```text
house price predictor/
│
├── data/
│   └── Housing.csv
│
├── models/
│   └── linear_regression_model.pkl
│
├── app.py
├── linear_regression.py
├── ridge_regression.py
├── random_forest.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the project directory

```bash
cd "house price predictor"
```

### 3. Create a virtual environment

```bash
python -m venv ml_env
```

### 4. Activate the environment

Windows:

```bash
ml_env\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## Limitations

- The dataset contains only 545 records.
- The model's predictive performance is limited by the available features and dataset size.
- Important factors such as exact location, property age, nearby amenities, and neighbourhood characteristics are not included.
- Predictions are estimates and should not be treated as actual market valuations.
- Predictions for unusual property combinations may be unreliable.

## Future Improvements

- Explore additional regression algorithms.
- Collect a larger and more diverse housing dataset.
- Include location-based and neighbourhood features.
- Improve model performance through feature engineering.
- Deploy the application publicly using Streamlit Community Cloud.

## Conclusion

This project demonstrates an end-to-end Machine Learning regression workflow, including data preprocessing, model training, cross-validation, hyperparameter tuning, model evaluation, model persistence, and deployment preparation using Streamlit.


## you can use the deloyed app from this link
https://house-price-predictor-9j9v32amcvr9acdrpvcsto.streamlit.app/ 