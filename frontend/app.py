import streamlit as st
import requests

st.set_page_config(page_title="Healthcare Clinical Assistant", page_icon="🏥")

st.title("🏥 Healthcare Clinical Assistant (Non-Diagnostic)")

BACKEND_URL = "http://127.0.0.1:8000"

patients = []
try:
    res = requests.get(f"{BACKEND_URL}/patients")
    if res.status_code == 200:
        patients = res.json()
except:
    st.error("Backend not running. Start FastAPI first.")


if patients:
    patient_display = [f"{p['patient_id']} - {p['name']}" for p in patients]
    selected = st.selectbox("Select Patient", patient_display)

    selected_patient_id = selected.split(" - ")[0].strip()

    question = st.text_input("Ask a question about the selected patient")

    if st.button("Ask"):
        if question.strip() == "":
            st.warning("Please type a question.")
        else:
            final_question = f"{question} (Patient ID: {selected_patient_id})"

            response = requests.post(
                f"{BACKEND_URL}/ask",
                json={"question": final_question}
            )

            if response.status_code == 200:
                data = response.json()

                st.subheader("✅ Answer")
                st.write(data["answer"])

                with st.expander("Debug"):
                    st.code(data["sql_query"])
                    st.code(data["sql_result"])
            else:
                st.error("Backend error. Check FastAPI logs.")
else:
    st.info("No patients found in database. Run seed again.")
