# Seasonal Headcount Forecasting using Linear Regression

## Project Overview

Seasonal Headcount Forecasting is a Machine Learning project that predicts the number of seasonal employees required in a retail warehouse based on operational data. This project uses the Linear Regression algorithm to forecast workforce requirements, helping organizations optimize staffing during peak business seasons.

---

## Problem Statement

Retail companies experience fluctuations in customer demand during festivals and seasonal sales. Hiring too many employees increases labor costs, while hiring too few affects customer service and business operations.

This project predicts the required seasonal headcount using historical operational data.

---

## Objective

- Predict the required seasonal workforce.
- Reduce overstaffing and understaffing.
- Improve workforce planning using Machine Learning.

---

## Dataset

Dataset Name:

`retail_hr_seasonal_labor_forecasting_80k.csv`

Number of Records:
- 80,000

Number of Features:
- 8 Columns

### Dataset Columns

- Shift_ID
- Warehouse_Location
- Projected_Order_Volume
- Avg_Orders_Per_Worker_Hr
- Shift_Duration_Hrs
- Calculated_Labor_Gap
- Required_Seasonal_Headcount (Target Variable)
- Recruitment_Urgency

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn

---

## Machine Learning Algorithm

Linear Regression

---

## Project Workflow

1. Load Dataset
2. Data Exploration
3. Feature Selection
4. Train-Test Split
5. Train Linear Regression Model
6. Predict Seasonal Headcount
7. Evaluate Model
8. Visualize Results

---

## Features Used

Input Features

- Projected_Order_Volume
- Avg_Orders_Per_Worker_Hr
- Shift_Duration_Hrs
- Calculated_Labor_Gap

Target Variable

- Required_Seasonal_Headcount

---

## Model Performance

Evaluation Metric

- R² Score

Model Accuracy

```
R² Score = 1.0000
```

The model achieved excellent prediction accuracy on the provided dataset.

---

## Output

The project predicts the required seasonal headcount and displays:

- Model Accuracy
- Sample Prediction
- Actual vs Predicted Scatter Plot

---

## Project Structure

```
Seasonal_Headcount_Forecasting/
│
├── main.py
├── retail_hr_seasonal_labor_forecasting_80k.csv
├── requirements.txt
├── README.md
```

---

## Installation

Install the required libraries:

```bash
pip install pandas matplotlib scikit-learn
```

---

## Run the Project

```bash
python main.py
```

---

## Sample Output

```
Seasonal Headcount Forecasting using Linear Regression

R² Score : 1.0000

Sample Prediction

Projected Order Volume : 4500
Average Orders Per Worker Hour : 22
Shift Duration : 10
Calculated Labor Gap : 18

Predicted Seasonal Headcount : 128 Employees
```

---

## Future Enhancements

- Deploy using Streamlit or Flask
- Add interactive web interface
- Use advanced regression algorithms
- Support real-time workforce forecasting

---

## Conclusion

This project successfully predicts seasonal workforce requirements using Linear Regression. The model demonstrates excellent performance on the provided dataset and can assist retail organizations in making informed staffing decisions during seasonal demand.

---

## Author

Manasa K

SkillShone Machine Learning Project
