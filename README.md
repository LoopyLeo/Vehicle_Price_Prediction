# 🚗 Vehicle Price Prediction using Machine Learning

## 📌 Project Overview
This project focuses on building a **Machine Learning regression model** to predict the **price of a vehicle** based on its specifications such as make, model, year, mileage, fuel type, transmission, drivetrain, and more.

The project demonstrates an **end-to-end ML workflow**, including data preprocessing, feature engineering, model training, evaluation, and prediction.

---

## 🎯 Objective
To accurately predict vehicle prices using historical vehicle data and machine learning techniques.

---

## 📂 Dataset Description
The dataset contains information about various vehicles and their prices.

### Key Features:
- `make` – Manufacturer of the vehicle  
- `model` – Vehicle model  
- `year` – Manufacturing year  
- `mileage` – Distance driven  
- `fuel` – Fuel type  
- `transmission` – Transmission type  
- `body` – Body style  
- `doors` – Number of doors  
- `drivetrain` – Drive type  
- `cylinders` – Engine cylinders  

🎯 **Target Variable:**  
- `price` – Vehicle price in USD

---

## 🧠 Machine Learning Approach

### 🔹 Data Preprocessing
- Removed irrelevant columns
- Converted text-based numeric values to numeric format
- Handled missing values using `SimpleImputer`
- Removed rows with missing target values
- Applied One-Hot Encoding for categorical features

### 🔹 Feature Engineering
- Created a new feature: **vehicle_age**

---

## 🤖 Models Used
- **Linear Regression** (baseline model)
- **Random Forest Regressor** (final model)

Random Forest performed better and was selected as the final model.

---

## 📊 Model Evaluation Metrics
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

---

## 🔮 Sample Prediction
Example output for a test vehicle:
Predicted Vehicle Price: $27,472.60

---

## 📁 Project Structure
Vehicle_Price_Prediction/
│
├── dataset.csv
├── Vehicle_Price_Prediction.ipynb
├── requirements.txt
└── README.md

---


---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Vehicle_Price_Prediction.git

### 2️⃣ Navigate to the project folder
cd Vehicle_Price_Prediction


### 3️⃣ Install dependencies 
pip install -r requirements.txt

### 4️⃣ Open Jupyter Notebook:
jupyter notebook

### 5️⃣ Run Vehicle_Price_Prediction.ipynb
Vehicle_Price_Prediction.ipynb



🚀 Future Improvements

Hyperparameter tuning

Feature importance visualization

NLP on text-based columns

Deployment using Streamlit or Flask


👤 Author

Name: Nikhil Anand
Project: Vehicle Price Prediction using Machine Learning
