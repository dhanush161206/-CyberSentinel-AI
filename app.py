
import streamlit as st
import pandas as pd
import numpy as np
import xgboost as xgb
import plotly.express as px
#import shap
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CyberSentinel-AI",
    page_icon="🛡️",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

.stMetric {
    background-color: #172033;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# MODEL CONFIGURATION
# --------------------------------------------------

CLASS_NAMES = [
    "Benign",
    "Bot",
    "DDoS",
    "DoS GoldenEye",
    "DoS Hulk",
    "DoS Slowhttptest",
    "DoS slowloris",
    "FTP-Patator",
    "Heartbleed",
    "Infiltration",
    "PortScan",
    "SSH-Patator",
    "Web Attack - Brute Force",
    "Web Attack - SQL Injection",
    "Web Attack - XSS"
]


@st.cache_resource
def load_model():
    model = xgb.Booster()
    model.load_model(
        "models/cybersentinel_xgboost.json"
    )
    return model


try:
    model = load_model()
    model_loaded = True
except Exception as e:
    model_loaded = False
    model_error = str(e)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🛡️ CyberSentinel-AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Threat Detection",
        "Model Information",
        "Explainable AI",
        "Model Comparison"
    ]
)

st.sidebar.markdown("---")

st.markdown("""
<style>

/* MAIN PAGE */
.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #0B1120;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] > div:first-child {
    background-color: #0B1120;
}

/* SIDEBAR TEXT */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p {
    color: #E2E8F0;
}

/* NAVIGATION */
[data-testid="stSidebar"] .stRadio > div {
    gap: 8px;
}

[data-testid="stSidebar"] .stRadio label {
    background-color: #111C30;
    border: 1px solid #263449;
    border-radius: 10px;
    padding: 10px 14px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background-color: #172A43;
    border-color: #38BDF8;
}

[data-testid="stSidebar"] .stRadio label:has(input:checked) {
    background-color: #083344;
    border: 1px solid #0891B2;
}

[data-testid="stSidebar"] input[type="radio"] {
    accent-color: #38BDF8;
}

/* HEADINGS */
h1, h2, h3 {
    color: #38BDF8;
}

/* METRICS */
.stMetric {
    background-color: #172033;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263449;
}

/* BUTTONS */
.stButton button {
    background-color: #0891B2;
    color: white;
    border-radius: 8px;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background-color: #172033;
    border-radius: 12px;
    padding: 15px;
}

/* DIVIDERS */
hr {
    border-color: #263449;
}

</style>
""", unsafe_allow_html=True)



# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("🛡️ CyberSentinel-AI")

st.subheader(
    "AI-Powered Network Intrusion Detection System"
)

st.markdown("""
<div style="background:linear-gradient(90deg,#102A35,#132238);
padding:20px;border-radius:12px;border:1px solid #0891B2;">
<h3 style="color:#38BDF8;">🛡️ SECURITY OPERATIONS CENTER</h3>
<p style="color:#22C55E;">● SYSTEM STATUS: ONLINE</p>
<p style="color:#22C55E;">● AI ENGINE: ACTIVE</p>
<p style="color:#38BDF8;">● MONITORING MODE: CSV-BASED ANALYSIS</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------


if page == "Overview":

    st.header("Executive Security Overview")

    st.caption(
        "CyberSentinel-AI | Intelligent Network Threat "
        "Detection and Security Analytics Platform"
    )

    # ==========================================
    # SYSTEM STATUS
    # ==========================================

    st.markdown("---")
    st.subheader("System Health")

    col1, col2 = st.columns(2)

    with col1:
        if model_loaded:
            st.success("AI ENGINE: ONLINE")
            st.write("XGBoost model loaded successfully.")
        else:
            st.error("AI ENGINE: OFFLINE")
            st.write(f"Model error: {model_error}")

    with col2:
        st.success("DASHBOARD: ACTIVE")
        st.write("Streamlit interface is running.")

    # ==========================================
    # PLATFORM METRICS
    # ==========================================

    st.markdown("---")
    st.subheader("Platform Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("AI Models", "3")
    col2.metric("Input Features", "69")
    col3.metric("Attack Classes", "14")
    col4.metric("Primary Model", "XGBoost")

    # ==========================================
    # MODEL PERFORMANCE
    # ==========================================

    st.markdown("---")
    st.subheader("AI Model Performance")

    performance = pd.DataFrame({
        "Model": [
            "Random Forest",
            "XGBoost",
            "Deep Learning"
        ],
        "Accuracy (%)": [
            98.54,
            98.63,
            96.49
        ]
    })

    fig = px.bar(
        performance,
        x="Model",
        y="Accuracy (%)",
        color="Model",
        title="Model Accuracy Comparison",
        text="Accuracy (%)",
        range_y=[90, 100]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Accuracy values are from the project's "
        "stratified test-set evaluation."
    )

    # ==========================================
    # ATTACK CATEGORIES
    # ==========================================

    st.markdown("---")
    st.subheader("Supported Attack Categories")

    attack_categories = [
        "DDoS",
        "DoS GoldenEye",
        "DoS Hulk",
        "DoS Slowhttptest",
        "DoS slowloris",
        "Bot",
        "FTP-Patator",
        "SSH-Patator",
        "Heartbleed",
        "Infiltration",
        "PortScan",
        "Web Attack - Brute Force",
        "Web Attack - SQL Injection",
        "Web Attack - XSS"
    ]

    attack_col1, attack_col2 = st.columns(2)

    for index, attack in enumerate(attack_categories):

        if index < 7:
            attack_col1.write(f"🛡️ {attack}")
        else:
            attack_col2.write(f"🛡️ {attack}")

    # ==========================================
    # PLATFORM CAPABILITIES
    # ==========================================

    st.markdown("---")
    st.subheader("Platform Capabilities")

    cap1, cap2 = st.columns(2)

    with cap1:
        st.markdown("### AI Intelligence")
        st.write(
            "• Machine learning intrusion detection\n\n"
            "• Multi-class attack classification\n\n"
            "• XGBoost prediction engine\n\n"
            "• Deep learning model comparison\n\n"
            "• SHAP explainable AI"
        )

    with cap2:
        st.markdown("### Security Operations")
        st.write(
            "• Network traffic analysis\n\n"
            "• Threat severity classification\n\n"
            "• SOC threat intelligence summary\n\n"
            "• Attack distribution visualization\n\n"
            "• Security report generation"
        )

    # ==========================================
    # PROJECT ARCHITECTURE
    # ==========================================

    st.markdown("---")
    st.subheader("System Architecture")

    st.code(
        """
        CIC-IDS2017 Dataset
                |
                v
        Data Preprocessing
                |
                v
        Feature Selection (69 Features)
                |
                v
        XGBoost AI Detection Engine
                |
                v
        Multi-Class Prediction
                |
                v
        Threat Severity Classification
                |
                v
        SHAP Explainable AI
                |
                v
        Streamlit SOC Dashboard
                |
                v
        Security Incident Report
        """,
        language="text"
    )

    # ==========================================
    # FOOTER
    # ==========================================

    st.markdown("---")

    st.info(
        "CyberSentinel-AI is an AI-powered network "
        "intrusion detection research platform built "
        "using the CIC-IDS2017 dataset."
    )


# --------------------------------------------------
# THREAT DETECTION PAGE
# --------------------------------------------------



elif page == "Threat Detection":

    st.header("Network Threat Detection")

    st.write(
        "Upload a network traffic CSV file containing "
        "the 69 features used during model training."
    )

    uploaded_file = st.file_uploader(
        "Upload Network Traffic CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            data = pd.read_csv(uploaded_file)

            st.success("Dataset uploaded successfully!")

            st.subheader("Dataset Preview")

            st.dataframe(
                data.head(10),
                use_container_width=True
            )

            st.write(
                f"Dataset Shape: {data.shape[0]} rows, "
                f"{data.shape[1]} columns"
            )

            if not model_loaded:
                st.error("XGBoost model could not be loaded.")
                st.stop()

            features = model.feature_names

            if not features:
                st.error("Model feature names are missing.")
                st.stop()

            missing_features = [
                feature for feature in features
                if feature not in data.columns
            ]

            if missing_features:
                st.error(
                    f"Missing {len(missing_features)} required features."
                )
                st.write(missing_features)
                st.stop()

            X = data[features].copy()

            for column in features:
                X[column] = pd.to_numeric(
                    X[column],
                    errors="coerce"
                )

            X = X.replace([np.inf, -np.inf], np.nan)

            invalid_count = int(X.isna().sum().sum())

            if invalid_count > 0:
                st.error(
                    f"Found {invalid_count} invalid or missing values."
                )
                st.stop()

            if len(X) == 0:
                st.error("The uploaded CSV contains no records.")
                st.stop()

            st.session_state["shap_data"] = X.copy()

            # XGBoost prediction
            dmatrix = xgb.DMatrix(
                X,
                feature_names=features
            )

            predictions = model.predict(dmatrix)

            if predictions.ndim == 2:

                if predictions.shape[1] != len(CLASS_NAMES):
                    st.error("Model output classes do not match.")
                    st.stop()

                predicted_ids = np.argmax(predictions, axis=1)
                confidence = np.max(predictions, axis=1) * 100

            else:
                predicted_ids = predictions.astype(int)
                confidence = np.full(len(predicted_ids), np.nan)

            if (
                predicted_ids.min() < 0
                or predicted_ids.max() >= len(CLASS_NAMES)
            ):
                st.error("Invalid prediction class ID.")
                st.stop()

            predicted_labels = [
                CLASS_NAMES[int(i)]
                for i in predicted_ids
            ]

            results = pd.DataFrame({
                "Predicted Class": predicted_labels,
                "Confidence (%)": np.round(confidence, 2)
            })

            results["Status"] = np.where(
                results["Predicted Class"] == "Benign",
                "Normal",
                "Threat"
            )

            # ==========================================
            # THREAT SEVERITY CLASSIFICATION
            # ==========================================

            severity_mapping = {
                "DDoS": "Critical",
                "Heartbleed": "Critical",
                "Web Attack - SQL Injection": "Critical",
                "Infiltration": "Critical",

                "Bot": "High",
                "FTP-Patator": "High",
                "SSH-Patator": "High",
                "Web Attack - Brute Force": "High",
                "DoS GoldenEye": "High",
                "DoS Hulk": "High",
                "DoS Slowhttptest": "High",
                "DoS slowloris": "High",

                "PortScan": "Medium",
                "Web Attack - XSS": "Medium",

                "Benign": "Normal"
            }

            results["Severity"] = (
                results["Predicted Class"]
                .map(severity_mapping)
                .fillna("Low")
            )

            # ==========================================
            # MAIN METRICS
            # ==========================================

            st.markdown("---")
            st.subheader("AI Threat Detection Results")

            st.success("Network traffic prediction completed!")

            total = len(results)

            benign_count = int(
                (results["Status"] == "Normal").sum()
            )

            attack_count = total - benign_count

            threat_percentage = attack_count / total * 100

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Traffic", f"{total:,}")
            col2.metric("Benign Traffic", f"{benign_count:,}")
            col3.metric("Detected Attacks", f"{attack_count:,}")
            col4.metric(
                "Threat Percentage",
                f"{threat_percentage:.2f}%"
            )

            # ==========================================
            # SOC THREAT INTELLIGENCE SUMMARY
            # ==========================================

            st.markdown("---")
            st.subheader("SOC Threat Intelligence Summary")

            attack_results = results[
                results["Status"] == "Threat"
            ]

            if not attack_results.empty:

                attack_distribution = (
                    attack_results["Predicted Class"].value_counts()
                )

                top_threat = attack_distribution.idxmax()

                threat_col1, threat_col2, threat_col3 = (
                    st.columns(3)
                )

                threat_col1.metric(
                    "Unique Threat Types",
                    attack_results["Predicted Class"].nunique()
                )

                threat_col2.metric(
                    "Most Detected Threat",
                    top_threat
                )

                threat_col3.metric(
                    "Highest Threat Count",
                    f"{int(attack_distribution.max()):,}"
                )

                st.dataframe(
                    attack_distribution.rename("Detections")
                    .rename_axis("Threat Type")
                    .reset_index(),
                    use_container_width=True
                )

            else:
                st.success("No malicious traffic detected!")

            # ==========================================
            # SEVERITY ANALYSIS
            # ==========================================

            st.markdown("---")
            st.subheader("Threat Severity Analysis")

            severity_order = [
                "Critical", "High", "Medium", "Low", "Normal"
            ]

            severity_counts = (
                results["Severity"]
                .value_counts()
                .reindex(severity_order, fill_value=0)
            )

            sev1, sev2, sev3, sev4 = st.columns(4)

            sev1.metric("Critical", int(severity_counts["Critical"]))
            sev2.metric("High", int(severity_counts["High"]))
            sev3.metric("Medium", int(severity_counts["Medium"]))
            sev4.metric("Low", int(severity_counts["Low"]))

            severity_chart = (
                severity_counts[severity_counts > 0]
                .rename("Count")
                .rename_axis("Severity")
                .reset_index()
            )

            fig = px.bar(
                severity_chart,
                x="Severity",
                y="Count",
                color="Severity",
                title="Threat Severity Distribution",
                category_orders={"Severity": severity_order}
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # ==========================================
            # THREAT DISTRIBUTION
            # ==========================================

            st.markdown("---")
            st.subheader("Threat Distribution")

            distribution = (
                results["Predicted Class"]
                .value_counts()
                .rename("Count")
                .rename_axis("Attack Type")
                .reset_index()
            )

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:

                fig = px.pie(
                    distribution,
                    names="Attack Type",
                    values="Count",
                    title="Network Traffic Classification",
                    hole=0.45
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with chart_col2:

                fig = px.bar(
                    distribution,
                    x="Attack Type",
                    y="Count",
                    title="Attack Type Distribution"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            # ==========================================
            # SOC ACTIVITY LOG
            # ==========================================

            st.markdown("---")
            st.subheader("SOC Activity Log")

            import datetime

            current_time = datetime.datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            activity_log = []

            activity_log.append({
                "Time": current_time,
                "Event": "Network traffic analysis completed",
                "Details": f"{total} records processed",
                "Status": "SUCCESS"
            })

            activity_log.append({
                "Time": current_time,
                "Event": "Benign traffic analysis",
                "Details": f"{benign_count} benign records",
                "Status": "COMPLETED"
            })

            activity_log.append({
                "Time": current_time,
                "Event": "Threat detection",
                "Details": f"{attack_count} threats detected",
                "Status": "ALERT" if attack_count > 0 else "NORMAL"
            })

            for threat_name, count in (
                results[results["Status"] == "Threat"]
                ["Predicted Class"].value_counts().items()
            ):

                activity_log.append({
                    "Time": current_time,
                    "Event": "Attack identified",
                    "Details": f"{threat_name}: {count} records",
                    "Status": "ALERT"
                })

            activity_df = pd.DataFrame(activity_log)

            st.dataframe(
                activity_df,
                use_container_width=True,
                hide_index=True
            )

            if attack_count > 0:
                st.warning(
                    f"SOC ALERT: {attack_count} malicious "
                    "network records identified."
                )
            else:
                st.success(
                    "SOC STATUS: No malicious traffic identified."
                )

            # ==========================================
            # DETAILED PREDICTION RESULTS
            # ==========================================

            st.markdown("---")
            st.subheader("Detailed Prediction Results")

            st.dataframe(
                results,
                use_container_width=True
            )

            # ==========================================
            # DOWNLOAD SECURITY REPORT
            # ==========================================

            st.markdown("---")
            st.subheader("Download Security Report")

            report = results.copy()

            report.insert(
                0,
                "Record ID",
                range(1, len(report) + 1)
            )

            csv_report = report.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Security Incident Report",
                data=csv_report,
                file_name="CyberSentinel_Security_Report.csv",
                mime="text/csv"
            )

            st.caption(
                "Generated by CyberSentinel-AI using "
                "the trained XGBoost classification model."
            )

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")



# --------------------------------------------------
# MODEL INFORMATION PAGE
# --------------------------------------------------


elif page == "Model Information":

    st.header("AI Model Intelligence")
    st.caption(
        "Technical details, architecture and evaluation "
        "of the CyberSentinel-AI detection engine."
    )

    # MODEL CONFIGURATION
    st.markdown("---")
    st.subheader("Model Configuration")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Primary Algorithm:** XGBoost")
        st.write("**Model Type:** Multi-class Classification")
        st.write("**Model Role:** Network Intrusion Detection")
        st.write("**Dataset:** CIC-IDS2017")

    with col2:
        st.write("**Input Features:** 69")
        st.write("**Output Classes:** 15")
        st.write("**Training Framework:** XGBoost")
        st.write("**Prediction Engine:** CPU-based inference")

    # DATASET INFORMATION
    st.markdown("---")
    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Dataset Records", "2.31 Million")
    col2.metric("Selected Features", "69")
    col3.metric("Traffic Classes", "15")

    st.write(
        "The CIC-IDS2017 dataset contains benign network "
        "traffic and multiple categories of simulated "
        "cyberattacks for intrusion detection research."
    )

    # CLASS INFORMATION
    st.markdown("---")
    st.subheader("Supported Traffic Classes")

    for index, attack in enumerate(CLASS_NAMES, start=1):
        st.write(f"**{index}.** {attack}")

    # MODEL PERFORMANCE
    st.markdown("---")
    st.subheader("Model Evaluation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Accuracy", "98.63%")
    col2.metric("Macro F1-score", "90.49%")
    col3.metric("Weighted F1-score", "98.64%")

    performance_metrics = pd.DataFrame({
        "Metric": [
            "Accuracy",
            "Macro F1-score",
            "Weighted F1-score"
        ],
        "Score (%)": [
            98.63,
            90.49,
            98.64
        ]
    })

    fig = px.bar(
        performance_metrics,
        x="Metric",
        y="Score (%)",
        color="Metric",
        text="Score (%)",
        title="XGBoost Model Performance",
        range_y=[0, 105]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Evaluation results from the project's stratified "
        "test split. These results do not guarantee "
        "real-world detection performance."
    )

    # MODEL ARCHITECTURE
    st.markdown("---")
    st.subheader("Detection Pipeline")

    st.code(
        """
        Network Traffic Dataset
                  |
                  v
           Data Preprocessing
                  |
                  v
          Feature Transformation
                  |
                  v
          69 Selected Features
                  |
                  v
           XGBoost Classifier
                  |
                  v
          15-Class Prediction
                  |
                  v
         Threat Classification
                  |
                  v
          Security Dashboard
        """,
        language="text"
    )

    # MODEL LIMITATIONS
    st.markdown("---")
    st.subheader("Evaluation Considerations")

    st.info(
        "The current model was evaluated using a stratified "
        "random train-test split. Further validation using "
        "separate capture days and unseen network traffic "
        "is required before production deployment."
    )


# --------------------------------------------------
# EXPLAINABLE AI PAGE
# --------------------------------------------------


elif page == "Explainable AI":

    st.header("🔍 Explainable AI - SHAP")

    st.caption(
        "Understand how network traffic features influence "
        "CyberSentinel-AI predictions."
    )

    if not model_loaded:
        st.error("XGBoost model is not loaded.")

    elif "shap_data" not in st.session_state:
        st.warning(
            "First upload a CSV in the Threat Detection page "
            "to generate SHAP explanations."
        )

    else:
        try:
            X_shap = st.session_state["shap_data"].head(100)

            explainer = shap.TreeExplainer(model)

            with st.spinner("Calculating SHAP values..."):
                shap_values = explainer.shap_values(X_shap)

            if isinstance(shap_values, list):
                shap_values = np.stack(shap_values, axis=-1)

            if shap_values.ndim == 3:
                importance = np.abs(shap_values).mean(axis=(0, 2))
            else:
                importance = np.abs(shap_values).mean(axis=0)

            importance_df = pd.DataFrame({
                "Feature": X_shap.columns,
                "Importance": importance
            }).sort_values(
                "Importance", ascending=False
            ).head(10)

            st.success("SHAP analysis completed successfully!")

            # SUMMARY METRICS
            st.markdown("---")
            st.subheader("Explainability Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Analyzed Records", len(X_shap))
            col2.metric("Analyzed Features", X_shap.shape[1])
            col3.metric("Top Features", len(importance_df))

            # GLOBAL FEATURE IMPORTANCE
            st.markdown("---")
            st.subheader("Global Feature Importance")

            st.write(
                "These features have the highest average absolute "
                "SHAP impact across the analyzed records."
            )

            fig = px.bar(
                importance_df.sort_values("Importance"),
                x="Importance",
                y="Feature",
                orientation="h",
                title="Top 10 SHAP Feature Importance",
                color="Importance"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                importance_df,
                use_container_width=True
            )


            # FEATURE IMPACT ANALYSIS
            st.markdown("---")
            st.subheader("Feature Impact Analysis")

            st.write(
                "Analyze whether network features positively "
                "or negatively influence the model's output."
            )

            impact_df = pd.DataFrame({
                "Feature": X_shap.columns,
                "Mean SHAP Impact": shap_values.mean(
                    axis=(0, 2)
                ) if shap_values.ndim == 3 else shap_values.mean(axis=0),
                "Mean Absolute Impact": importance
            })

            impact_df = impact_df.sort_values(
                "Mean Absolute Impact",
                ascending=False
            ).head(10)

            impact_df["Impact Direction"] = np.where(
                impact_df["Mean SHAP Impact"] > 0,
                "Positive",
                np.where(
                    impact_df["Mean SHAP Impact"] < 0,
                    "Negative",
                    "Neutral"
                )
            )

            fig = px.bar(
                impact_df.sort_values("Mean SHAP Impact"),
                x="Mean SHAP Impact",
                y="Feature",
                orientation="h",
                color="Impact Direction",
                title="Average SHAP Impact by Feature"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                impact_df,
                use_container_width=True
            )


            # INDIVIDUAL PREDICTION EXPLANATION
            st.markdown("---")
            st.subheader("Individual Prediction Explanation")

            selected_record = st.selectbox(
                "Select a network record",
                range(len(X_shap)),
                format_func=lambda x: f"Record {x + 1}"
            )

            if shap_values.ndim == 3:

                predicted_class = int(
                    model.predict(
                        xgb.DMatrix(X_shap.iloc[[selected_record]])
                    )[0]
                )

                record_shap = shap_values[
                    selected_record, :, predicted_class
                ]

            else:
                record_shap = shap_values[selected_record]

            explanation_df = pd.DataFrame({
                "Feature": X_shap.columns,
                "SHAP Impact": record_shap,
                "Feature Value": X_shap.iloc[selected_record].values
            })

            explanation_df["Absolute Impact"] = (
                explanation_df["SHAP Impact"].abs()
            )

            explanation_df = explanation_df.sort_values(
                "Absolute Impact",
                ascending=False
            ).head(10)

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Predicted Traffic Class",
                    CLASS_NAMES[predicted_class]
                )

            with col2:
                st.metric(
                    "Record Number",
                    selected_record + 1
                )

            st.write(
                "The following features contributed most strongly "
                "to the selected class output."
            )

            fig = px.bar(
                explanation_df.sort_values("SHAP Impact"),
                x="SHAP Impact",
                y="Feature",
                orientation="h",
                color="SHAP Impact",
                color_continuous_midpoint=0,
                title="Individual Record SHAP Impact"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                explanation_df,
                use_container_width=True
            )

            st.caption(
                "Positive and negative SHAP values indicate the "
                "direction of contribution to the selected class "
                "output. They do not directly represent attack "
                "probability or causal relationships."
            )

        except Exception as e:
            st.error(f"SHAP analysis failed: {e}")


# --------------------------------------------------
# MODEL COMPARISON PAGE
# --------------------------------------------------


elif page == "Model Comparison":

    st.header("📊 AI Model Performance Comparison")

    st.caption(
        "Comparative evaluation of machine learning and "
        "deep learning models used in CyberSentinel-AI."
    )

    # MODEL PERFORMANCE DATA
    comparison = pd.DataFrame({
        "Model": [
            "Random Forest",
            "XGBoost",
            "Deep Learning"
        ],
        "Accuracy": [
            98.54,
            98.63,
            96.49
        ],
        "Macro F1": [
            89.47,
            90.49,
            80.51
        ],
        "Weighted F1": [
            98.48,
            98.64,
            96.24
        ]
    })

    # PERFORMANCE SUMMARY
    st.markdown("---")
    st.subheader("Performance Summary")

    best_accuracy = comparison.loc[
        comparison["Accuracy"].idxmax()
    ]

    best_macro = comparison.loc[
        comparison["Macro F1"].idxmax()
    ]

    best_weighted = comparison.loc[
        comparison["Weighted F1"].idxmax()
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Best Accuracy",
        f"{best_accuracy['Accuracy']:.2f}%",
        best_accuracy["Model"]
    )

    col2.metric(
        "Best Macro F1",
        f"{best_macro['Macro F1']:.2f}%",
        best_macro["Model"]
    )

    col3.metric(
        "Best Weighted F1",
        f"{best_weighted['Weighted F1']:.2f}%",
        best_weighted["Model"]
    )

    # COMPARISON TABLE
    st.markdown("---")
    st.subheader("Detailed Performance Metrics")

    st.dataframe(
        comparison.style.format({
            "Accuracy": "{:.2f}%",
            "Macro F1": "{:.2f}%",
            "Weighted F1": "{:.2f}%"
        }).highlight_max(
            axis=0,
            subset=["Accuracy", "Macro F1", "Weighted F1"]
        ),
        use_container_width=True
    )

    # ACCURACY COMPARISON
    st.markdown("---")
    st.subheader("Accuracy Comparison")

    fig = px.bar(
        comparison,
        x="Model",
        y="Accuracy",
        color="Model",
        text="Accuracy",
        title="Model Accuracy (%)",
        range_y=[90, 100]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # MACRO F1 COMPARISON
    st.markdown("---")
    st.subheader("Macro F1-score Comparison")

    fig = px.bar(
        comparison,
        x="Model",
        y="Macro F1",
        color="Model",
        text="Macro F1",
        title="Macro F1-score (%)",
        range_y=[0, 100]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # WEIGHTED F1 COMPARISON
    st.markdown("---")
    st.subheader("Weighted F1-score Comparison")

    fig = px.bar(
        comparison,
        x="Model",
        y="Weighted F1",
        color="Model",
        text="Weighted F1",
        title="Weighted F1-score (%)",
        range_y=[90, 100]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # MODEL INSIGHTS
    st.markdown("---")
    st.subheader("Model Evaluation Insights")

    st.success(
        "XGBoost achieved the highest Accuracy, Macro F1-score "
        "and Weighted F1-score in the project's evaluation."
    )

    st.write(
        "**Random Forest:** Achieved strong overall classification "
        "performance."
    )

    st.write(
        "**XGBoost:** Delivered the strongest measured performance "
        "across all three reported metrics."
    )

    st.write(
        "**Deep Learning:** Achieved competitive accuracy, but its "
        "Macro F1-score indicates weaker performance across "
        "minority classes."
    )

    st.info(
        "Evaluation results are from the project's stratified "
        "random test split. Additional testing on unseen capture "
        "days and independent network traffic is required before "
        "production deployment."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "CyberSentinel-AI | AI-Powered Cybersecurity Platform"
)
