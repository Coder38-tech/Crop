# 🌾 CropWise – AI-Based Crop Yield Prediction System

## 1. Project Overview

CropWise is a Machine Learning-based web application designed to predict agricultural crop yield using historical crop production data from India.

The system uses historical agricultural information such as state, district, crop, season, and cultivation year to estimate crop yield. It aims to help users understand agricultural production patterns and make more informed decisions through data-driven predictions.

The application provides a simple and interactive interface developed using Streamlit, allowing users to enter agricultural details and obtain predicted crop yield.

## 2. Problem Statement

Agricultural production depends on several factors, including geographical location, crop type, season, and cultivation patterns.

Traditional estimation methods may not always provide reliable predictions. CropWise addresses this challenge by applying machine learning techniques to historical agricultural data to estimate crop yield and support data-driven agricultural planning.

## 3. Project Objectives

- Predict crop yield using historical agricultural data.
- Analyze crop production patterns across Indian states and districts.
- Understand the relationship between crops, seasons, and agricultural regions.
- Apply machine learning techniques to agricultural prediction.
- Develop an interactive and user-friendly prediction platform.
- Support informed agricultural planning through data-driven insights.

## 4. Dataset Description

The project uses an Indian Crop Production dataset containing historical agricultural records.

**Dataset details:**

| Attribute | Description |
|---|---|
| Total records | 242,361 |
| Total columns | 8 |
| States/UTs | 33 |
| Districts | 646 |
| Crop varieties | 124 |
| Year range | 1997–2015 |

**Dataset features:**

- `State_Name` – Name of the Indian state.
- `District_Name` – Name of the district.
- `Crop_Year` – Year of cultivation.
- `Season` – Agricultural season.
- `Crop` – Name of the cultivated crop.
- `Area` – Land area used for cultivation.
- `Production` – Total crop production.
- `Yield` – Crop yield.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model development |
| Joblib | Saving and loading trained models |
| Streamlit | Interactive web application |
| Google Colab | Model development and experimentation |
| GitHub | Version control and project hosting |
| Streamlit Cloud | Application deployment |

## 6. Project Workflow

1. **Data Collection:** Collect historical Indian crop production data.
2. **Data Preprocessing:** Handle missing values, clean data, and prepare features.
3. **Exploratory Data Analysis:** Analyze crop production and yield patterns.
4. **Feature Preparation:** Prepare relevant input features for model training.
5. **Model Training:** Train a machine learning model using the prepared dataset.
6. **Model Evaluation:** Evaluate prediction performance using appropriate regression metrics.
7. **Model Serialization:** Save the trained model using Joblib.
8. **Application Development:** Develop an interactive prediction interface using Streamlit.
9. **Deployment:** Deploy the application using Streamlit Cloud.

## 7. Key Features

- Interactive crop yield prediction.
- State-wise and district-wise selection.
- Crop and agricultural season selection.
- Year-based prediction input.
- Machine learning-based yield estimation.
- User-friendly Streamlit interface.
- Web-based access without requiring local installation.

## 8. Project Structure

```text
CropWise/
│
├── app.py                 # Streamlit application
├── predict.py             # Crop yield prediction logic
├── requirements.txt       # Project dependencies
├── crop_production.csv    # Agricultural dataset
├── *.pkl                  # Trained model artifacts (if applicable)
└── README.md              # Project documentation
```

## 9. Installation and Execution

**Step 1: Clone the repository**

```bash
git clone <https://github.com/Coder38-tech/Crop>
```

**Step 2: Navigate to the project directory**

```bash
cd crop
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the application**

```bash
streamlit run app.py
```

The application will open in your local browser.

## 10. Live Application

Explore the deployed application:

https://crop-wise-prediction-28.streamlit.app/

## 11. Future Enhancements

- Integration of real-time weather information.
- Incorporation of rainfall, temperature, and soil-related parameters.
- Improved prediction accuracy through advanced machine learning models.
- Interactive agricultural data visualizations.
- Crop recommendations based on geographical and seasonal conditions.
- Integration of additional agricultural datasets.

## 12. Conclusion

CropWise demonstrates the application of machine learning in the agricultural domain. By analyzing historical crop production data and providing yield predictions through an interactive web application, the project aims to make agricultural data more accessible and useful.

The project highlights how data science and machine learning can contribute to smarter agricultural analysis and informed decision-making.

---

**Project Name:** CropWise – Crop Yield Prediction System  
**Domain:** Machine Learning | Predictive Analytics | Agriculture  
**Deployment:** Streamlit Cloud
