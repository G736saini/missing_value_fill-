import streamlit as st
import pandas as pd

st.set_page_config(page_title="Missing Value Handler", page_icon="🧠", layout="wide")

st.title(" Missing Value Handler in Data set")

# Upload CSV
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader(" Dataset Preview")
    st.dataframe(df.head())

    # 🔍 Missing value statistics
    st.subheader(" Missing Value Analysis")
    total_missing = df.isnull().sum().sum()
    st.metric("❌ Total Missing Values", total_missing)

    missing_per_col = df.isnull().sum()
    missing_per_col = missing_per_col[missing_per_col > 0].sort_values(ascending=False)

    if len(missing_per_col) > 0:
        st.write("📊 Missing values per column:")
        st.dataframe(missing_per_col.to_frame("Missing Count"))

        # Filling strategy
        st.subheader("🛠️ Fill Missing Values")
        strategy = st.selectbox(
            "Choose Imputation Method",
            ["Mean", "Median", "Mode"]
        )

        df_filled = df.copy()
        for col in df.columns:
            if df[col].isnull().sum() > 0:
                if strategy == "Mean":
                    if pd.api.types.is_numeric_dtype(df[col]):
                        df_filled[col].fillna(df[col].mean(), inplace=True)
                elif strategy == "Median":
                    if pd.api.types.is_numeric_dtype(df[col]):
                        df_filled[col].fillna(df[col].median(), inplace=True)
                elif strategy == "Mode":
                    df_filled[col].fillna(df[col].mode()[0], inplace=True)

        # Show results
        st.success("✅ Missing values filled successfully!")
        st.subheader("📊 Dataset After Imputation")
        st.dataframe(df_filled.head())

        # Compare missing before vs after
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Before Imputation", total_missing)
        with col2:
            st.metric("After Imputation", df_filled.isnull().sum().sum())

        # Download option
        st.download_button(
            "💾 Download Imputed Dataset",
            df_filled.to_csv(index=False),
            file_name="imputed_dataset.csv",
            mime="text/csv"
        )
    else:
        st.success("🎉 No missing values found in this dataset!")
