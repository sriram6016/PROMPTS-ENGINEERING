import streamlit as st
import requests
import pandas as pd

BACKEND_URL = "http://127.0.0.1:5000/run_experiment"

st.set_page_config(page_title="Prompt Engineering Evaluation", layout="wide")

st.title("📊 Prompt Engineering for Math Reasoning")

st.sidebar.header("Experiment Settings")

num_questions = st.sidebar.selectbox(
    "Select Number of Questions",
    [2, 3, 5],  # ✅ Safe limits
    index=1
)

run_button = st.sidebar.button("🚀 Run Experiment")

if run_button:

    with st.spinner("Running experiment... Please wait..."):

        try:
            response = requests.post(
                BACKEND_URL,
                json={"num_questions": num_questions}
            )

            if response.status_code != 200:
                st.error(f"Backend Error:\n{response.text}")
                st.stop()

            data = response.json()

            if data["status"] == "success":

                summary = data["summary"]
                details = data["details"]

                st.success("Experiment completed successfully!")

                # ------------------------
                # Summary Table
                # ------------------------

                st.subheader("📈 Comparison Table")

                summary_df = pd.DataFrame(summary).T
                summary_df = summary_df.rename(columns={
                    "accuracy": "Accuracy",
                    "avg_latency": "Avg Latency (s)",
                    "avg_tokens": "Avg Tokens"
                })

                st.dataframe(summary_df, width='stretch')

                # ------------------------
                # Detailed Results
                # ------------------------

                st.subheader("📚 Detailed Results")

                for question, info in details.items():

                    st.markdown("---")
                    st.markdown("### 📝 Question")
                    st.write(question)

                    st.markdown(f"**Ground Truth:** {info['ground_truth']}")

                    for prompt_type, result in info["prompts"].items():

                        st.markdown(f"#### 🔹 {prompt_type.upper()}")

                        st.markdown("**Model Answer:**")
                        st.write(result["model_answer"])

                        st.markdown(
                            f"**Correct:** {'✅ Yes' if result['correct'] == 1 else '❌ No'}"
                        )

                        st.markdown("**Full Explanation:**")
                        st.code(result["full_output"])

            else:
                st.error(data["message"])

        except Exception as e:
            st.error(f"Connection Error: {str(e)}")

else:
    st.info("Select number of questions and click Run Experiment.")
