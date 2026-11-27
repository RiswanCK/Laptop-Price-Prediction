# Laptop-Price-Prediction
A Machine Learning project that predicts laptop price categories (Low, Medium, High) using laptop specifications. Implements Decision Tree, Random Forest, Gradient Boosting, PCA, and an interactive Streamlit web application.

# Laptop Price Prediction Using Machine Learning

## Project Overview

Laptop Price Prediction is a Machine Learning project designed to predict laptop price categories based on their technical specifications.

The project uses various Machine Learning algorithms to classify laptops into three price categories: **Low, Medium, and High**.

An interactive web application is developed using Streamlit, allowing users to enter laptop specifications and receive instant predictions.

## Objectives

- Analyze laptop specifications and their relationship with prices.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Apply feature encoding and feature scaling.
- Implement Principal Component Analysis (PCA).
- Train and evaluate multiple Machine Learning classification models.
- Deploy the trained model using Streamlit.

## Dataset Information

The project uses a laptop pricing dataset containing specifications such as:

- Company
- Product
- Laptop Type
- Screen Size
- Screen Resolution
- Processor
- RAM
- Storage
- Graphics Card
- Operating System
- Weight
- Price (Euros)

**Target Variable:** Price Category

The original numerical price is converted into three categories:

- Low
- Medium
- High

The categories are created using quantile-based price segmentation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Computing |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning |
| PCA | Dimensionality Reduction |
| Joblib | Model Serialization |
| Streamlit | Web Application |

## Machine Learning Algorithms

The following classification algorithms are implemented:

1. Decision Tree Classifier
2. Random Forest Classifier
3. Gradient Boosting Classifier

The models are evaluated using classification metrics such as:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

The best-performing model is selected for deployment.

## Project Workflow

1. Data Loading and Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Categorical Feature Encoding
5. Numerical Feature Scaling
6. Train-Test Splitting
7. Principal Component Analysis (PCA)
8. Model Building and Training
9. Model Evaluation and Comparison
10. Model Saving
11. Streamlit Application Development

## Streamlit Web Application

The project includes an interactive Streamlit application.

Users can enter laptop specifications through an easy-to-use interface and obtain a predicted price category.

**Prediction Categories:**
- Low
- Medium
- High

## Project Structure

```text
Laptop_Price_Prediction/
│
├── laptop_price.csv
├── Laptop_Price_Prediction.ipynb
├── laptop_price_model.pkl
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RiswanCK/Laptop-Price-Prediction
```

### 2. Navigate to the Project Folder

```bash
cd Laptop_Price_Prediction
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

### 5. Open the Application

Open your browser and visit:

```text
http://localhost:8501
```

## Key Features

- Complete Machine Learning workflow.
- Exploratory Data Analysis and visualization.
- Multiple classification algorithms.
- PCA-based dimensionality reduction.
- Model evaluation and comparison.
- Saved Machine Learning pipeline.
- Interactive Streamlit web application.
- Real-time laptop price category prediction.

## Future Improvements

- Implement regression models to predict exact laptop prices.
- Experiment with advanced hyperparameter optimization.
- Improve model performance through feature engineering.
- Deploy the application using a cloud hosting platform.
- Add additional laptop specifications and datasets.

## Conclusion

This project demonstrates the practical application of Machine Learning in laptop price classification. By combining data preprocessing, exploratory analysis, dimensionality reduction, classification algorithms, and Streamlit deployment, the project provides an end-to-end Machine Learning solution.

---

**Developed as a Data Science and Machine Learning Project.**
