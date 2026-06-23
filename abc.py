import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Forecasting Readiness Checker", layout="wide")

st.title("📊 Forecasting Readiness Checker")
st.write("Upload an Excel file and analyze numerical columns.")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx", "xls"]
)

if uploaded_file is not None:

    try:
        df = pd.read_excel(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        numerical_cols = df.select_dtypes(include=np.number).columns

        if len(numerical_cols) == 0:
            st.error("No numerical columns found.")
        else:

            st.success(f"Found {len(numerical_cols)} numerical columns.")

            for col in numerical_cols:

                st.markdown("---")
                st.subheader(f"Column: {col}")

                clean_data = df[col].dropna()

                mean_val = clean_data.mean()
                median_val = clean_data.median()

                st.write(f"**Mean:** {mean_val:.2f}")
                st.write(f"**Median:** {median_val:.2f}")

                # Histogram
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.hist(clean_data, bins=15)
                ax.set_title(f"Histogram - {col}")
                ax.set_xlabel(col)
                ax.set_ylabel("Frequency")

                st.pyplot(fig)

                # Forecasting Rule
                if mean_val != 0:
                    difference_percent = (
                        abs(mean_val - median_val)
                        / abs(mean_val)
                    ) * 100
                else:
                    difference_percent = 100

                st.write(
                    f"Difference Percentage: {difference_percent:.2f}%"
                )

                if difference_percent <= 10:
                    st.success(
                        "✅ Data can be used for forecasting."
                    )
                else:
                    st.warning(
                        "⚠️ Data may require further analysis before forecasting."
                    )

    except Exception as e:
        st.error(f"Error reading file: {e}")
