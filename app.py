
import streamlit as st
import pandas as pd
import json
import os
import sys

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from predict import predict_crop_yield

st.set_page_config(
    page_title="CropWise | Agricultural Intelligence",
    page_icon="🌾",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    crop_data = pd.read_csv(
        os.path.join(BASE_DIR, "data", "crop_data.csv")
    )

    model_comparison = pd.read_csv(
        os.path.join(BASE_DIR, "data", "model_comparison.csv")
    )

    crop_comparison = pd.read_csv(
        os.path.join(BASE_DIR, "data", "crop_model_comparison.csv")
    )

    with open(os.path.join(BASE_DIR, "metadata.json")) as file:
        metadata = json.load(file)

    return crop_data, model_comparison, crop_comparison, metadata


data, model_comparison, crop_comparison, metadata = load_data()

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f7faf7;
}

h1, h2, h3 {
    color: #216b42;
}

.metric-card {
    background-color: #ffffff;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e9e2;
}

div.stButton > button {
    background-color: #237a4b;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #185d38;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🌾 CropWise")
st.sidebar.caption("Agricultural Decision Support System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Crop Yield Prediction",
        "Agricultural Analytics",
        "Model Performance",
        "About CropWise"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Machine Learning powered crop yield "
    "prediction using historical Indian agricultural data."
)

st.sidebar.caption("Dataset period: 1997–2015")

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.title("🌾 Welcome to CropWise")

    st.subheader(
        "Indian Crop Yield Prediction and Agricultural Analytics"
    )

    st.write(
        "CropWise is a machine learning based agricultural "
        "decision support system that estimates crop yield "
        "using historical agricultural data."
    )

    st.divider()

    st.header("Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Dataset Records", f"{len(data):,}")

    with col2:
        st.metric("States / Territories", data["State_Name"].nunique())

    with col3:
        st.metric("Crop Categories", data["Crop"].nunique())

    with col4:
        st.metric("Seasons", data["Season"].nunique())

    st.divider()

    st.header("What CropWise Offers")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🌱 Crop Yield Prediction")
        st.write(
            "Estimate crop yield using state, district, crop, "
            "season and year."
        )

        st.markdown("### 📊 Agricultural Analytics")
        st.write(
            "Explore historical crop production, seasonal "
            "patterns and crop distributions."
        )

    with col2:
        st.markdown("### 🧠 Hybrid ML Models")
        st.write(
            "Combines five crop-specific Random Forest models "
            "with one general Random Forest model."
        )

        st.markdown("### 📈 Model Evaluation")
        st.write(
            "Compare model performance using MAE, RMSE, "
            "R² and crop-wise error improvements."
        )

    st.divider()

    st.subheader("Explore Agricultural Data")

    top_crops = (
        data.groupby("Crop")["Production"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(top_crops)

    st.caption(
        "Top crops by recorded total production. "
        "Production-unit conventions may differ across crops."
    )

# --------------------------------------------------
# CROP YIELD PREDICTION
# --------------------------------------------------

elif page == "Crop Yield Prediction":

    st.title("🌱 Crop Yield Prediction")

    st.write(
        "Select agricultural details to estimate crop yield."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            state = st.selectbox(
                "Select State",
                metadata["states"]
            )

            districts = metadata["state_districts"][state]

            district = st.selectbox(
                "Select District",
                districts
            )

            crop = st.selectbox(
                "Select Crop",
                metadata["crops"]
            )

        with col2:

            season = st.selectbox(
                "Select Season",
                metadata["seasons"]
            )

            years = metadata["years"]

            year = st.selectbox(
                "Select Crop Year",
                years,
                index=len(years) - 1
            )

        submitted = st.form_submit_button(
            "🌾 Predict Crop Yield",
            use_container_width=True
        )

    if submitted:

        try:

            result = predict_crop_yield(
                state=state,
                district=district,
                crop=crop,
                season=season,
                year=year
            )

            st.success("Prediction generated successfully!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Predicted Yield",
                    f"{result['predicted_yield']:.4f}"
                )

            with col2:
                st.metric(
                    "Crop Year",
                    result["year"]
                )

            st.info(
                f"Model Used: {result['model_used']}"
            )

            st.subheader("Prediction Details")

            result_df = pd.DataFrame([result])

            st.dataframe(
                result_df,
                use_container_width=True,
                hide_index=True
            )

            csv = result_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Prediction",
                data=csv,
                file_name="cropwise_prediction.csv",
                mime="text/csv"
            )

        except Exception as error:
            st.error(f"Prediction failed: {error}")

    st.divider()

    st.caption(
        "Predictions are estimates based on historical data "
        "from 1997–2015."
    )

# --------------------------------------------------
# AGRICULTURAL ANALYTICS
# --------------------------------------------------

elif page == "Agricultural Analytics":

    st.title("📊 Agricultural Analytics")

    st.write(
        "Explore historical Indian agricultural production "
        "through interactive data visualizations."
    )

    st.divider()

    # Filters
    col1, col2 = st.columns(2)

    with col1:
        selected_state = st.selectbox(
            "Filter by State",
            ["All States"] + sorted(data["State_Name"].unique())
        )

    with col2:
        selected_season = st.selectbox(
            "Filter by Season",
            ["All Seasons"] + sorted(data["Season"].unique())
        )

    filtered_data = data.copy()

    if selected_state != "All States":
        filtered_data = filtered_data[
            filtered_data["State_Name"] == selected_state
        ]

    if selected_season != "All Seasons":
        filtered_data = filtered_data[
            filtered_data["Season"] == selected_season
        ]

    st.divider()

    # Summary
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Filtered Records", f"{len(filtered_data):,}")

    with col2:
        st.metric(
            "Unique Crops",
            filtered_data["Crop"].nunique()
        )

    with col3:
        st.metric(
            "Unique Districts",
            filtered_data["District_Name"].nunique()
        )

    # Top crops
    st.subheader("Top 10 Crops by Recorded Production")

    top_crops = (
        filtered_data.groupby("Crop")["Production"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(top_crops)

    st.caption(
        "Production totals are based on recorded values; "
        "different crops may have different measurement conventions."
    )

    st.divider()

    # Season analysis
    st.subheader("Season-wise Production Distribution")

    season_production = (
        filtered_data.groupby("Season")["Production"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(season_production)

    st.divider()

    # Year analysis
    st.subheader("Year-wise Production Trend")

    year_production = (
        filtered_data.groupby("Crop_Year")["Production"]
        .sum()
        .sort_index()
    )

    st.line_chart(year_production)

    st.divider()

    # Crop selection
    st.subheader("Individual Crop Analysis")

    selected_crop = st.selectbox(
        "Choose a Crop",
        sorted(filtered_data["Crop"].unique())
    )

    crop_data = filtered_data[
        filtered_data["Crop"] == selected_crop
    ]

    crop_year_trend = (
        crop_data.groupby("Crop_Year")["Yield"]
        .median()
        .sort_index()
    )

    st.write(f"Median yield trend for {selected_crop}")

    st.line_chart(crop_year_trend)

    st.caption(
        "Median yield is used to reduce the influence of "
        "extreme observations."
    )

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    st.title("🧠 Model Performance Analysis")

    st.write(
        "Evaluation of the General Random Forest and Hybrid "
        "Random Forest models on the held-out test dataset."
    )

    st.divider()

    # Overall comparison
    st.subheader("Overall Model Comparison")

    st.dataframe(
        model_comparison.style.format({
            "MAE": "{:.4f}",
            "RMSE": "{:.4f}",
            "R2 Score": "{:.4f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    col1, col2, col3 = st.columns(3)

    hybrid = model_comparison[
        model_comparison["Model"] == "Hybrid Model"
    ].iloc[0]

    with col1:
        st.metric("Hybrid MAE", f"{hybrid['MAE']:.4f}")

    with col2:
        st.metric("Hybrid RMSE", f"{hybrid['RMSE']:.4f}")

    with col3:
        st.metric("Hybrid R²", f"{hybrid['R2 Score']:.4f}")

    st.divider()

    # MAE comparison
    st.subheader("Overall MAE Comparison")

    mae_chart = model_comparison.set_index("Model")[["MAE"]]

    st.bar_chart(mae_chart)

    st.divider()

    # Crop-wise comparison
    st.subheader("Crop-wise Model Comparison")

    st.dataframe(
        crop_comparison.style.format({
            "General MAE": "{:.4f}",
            "Hybrid MAE": "{:.4f}",
            "MAE Improvement (%)": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("General vs Hybrid Model MAE")

    crop_mae_chart = crop_comparison.set_index("Crop")[
        ["General MAE", "Hybrid MAE"]
    ]

    st.bar_chart(crop_mae_chart)

    st.divider()

    st.subheader("MAE Improvement by Crop")

    improvement_chart = crop_comparison.set_index("Crop")[
        ["MAE Improvement (%)"]
    ]

    st.bar_chart(improvement_chart)

    st.success(
        "The hybrid model achieved lower MAE than the general "
        "model for all five evaluated specialized crops."
    )

    st.info(
        "The overall improvement is small. Crop-wise improvements "
        "are more substantial, so both overall and individual-crop "
        "metrics should be considered."
    )

# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About CropWise":

    st.title("🌾 About CropWise")

    st.subheader(
        "Machine Learning Based Agricultural Decision Support System"
    )

    st.write(
        "CropWise is designed to estimate crop yield using "
        "historical Indian agricultural production records."
    )

    st.divider()

    st.header("Dataset Information")

    st.write("""
    The dataset contains historical agricultural records with:

    - State and district
    - Crop year
    - Season
    - Crop category
    - Cultivated area
    - Recorded production
    - Calculated yield
    """)

    st.metric("Dataset Records", f"{len(data):,}")

    st.write("Dataset period: 1997–2015")

    st.divider()

    st.header("Machine Learning Methodology")

    st.markdown("""
    **Target Variable:** Yield = Production / Area

    **Algorithms:** Random Forest Regressor

    **Hybrid Architecture:**
    - Rice-specific Random Forest
    - Maize-specific Random Forest
    - Urad-specific Random Forest
    - Moong-specific Random Forest
    - Groundnut-specific Random Forest
    - General Random Forest for other crops

    **Evaluation Metrics:**
    - Mean Absolute Error (MAE)
    - Root Mean Squared Error (RMSE)
    - R² Score
    """)

    st.divider()

    st.header("Limitations")

    st.warning("""
    - The dataset covers 1997–2015 only.
    - The original dataset does not contain weather,
      soil or irrigation information.
    - Predictions are estimates and are not guaranteed
      agricultural outcomes.
    - The model should not be treated as a substitute
      for expert agricultural advice.
    """)

    st.divider()

    st.caption(
        "CropWise | Indian Crop Yield Prediction and "
        "Agricultural Decision Support System"
    )
