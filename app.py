
import streamlit as st
import pandas as pd
import joblib

bundle = joblib.load("laptop_price_model.pkl")

model = bundle["model"]
feature_columns = bundle["feature_columns"]
category_options = bundle["category_options"]
numeric_ranges = bundle["numeric_ranges"]

st.set_page_config(page_title="Laptop Price Prediction",page_icon="💻",layout="wide")

st.title("Laptop Price Prediction System")

st.write(
    "Enter the laptop specifications below "
    "to predict its price category."
)

st.divider()

user_inputs = {}

col1, col2 = st.columns(2)

for i, feature in enumerate(feature_columns):

    current_column = col1 if i % 2 == 0 else col2

    with current_column:

        if feature in category_options:

            user_inputs[feature] = st.selectbox(
                feature,
                category_options[feature]
            )

        elif feature in numeric_ranges:

            values = numeric_ranges[feature]

            if isinstance(values, dict):
                minimum = float(values["min"])
                maximum = float(values["max"])
                median = float(values["median"])

            else:
                minimum = float(values[0])
                maximum = float(values[1])
                median = float(values[2])

            user_inputs[feature] = st.number_input(
                feature,
                min_value=minimum,
                max_value=maximum,
                value=median
            )

if st.button("Predict Laptop Price Category"):

    input_data = pd.DataFrame(
        [user_inputs],
        columns=feature_columns
    )

    prediction = model.predict(input_data)

    st.divider()

    st.subheader("Prediction Result")

    st.success(
        f"Predicted Laptop Price Category: {prediction[0]}"
    )

st.divider()

st.caption("Laptop Price Prediction | Machine Learning Project")
