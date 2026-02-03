import streamlit as st
from agents.router_agent import router_agent
from agents.symptom_agent import symptom_agent
from agents.appointment_agent import appointment_agent
from agents.info_agent import info_agent

# ----------------------------
# Page config
# ----------------------------
st.set_page_config(
    page_title="🏥 Hospital Help Desk",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# Custom CSS for colors, cards, and gradients
# ----------------------------
st.markdown("""
<style>
/* Page background gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #e0f7fa 0%, #f1f8e9 50%, #ffe0b2 100%);
}

/* Header style */
h1, h2, h3 {
    color: #0D47A1;
    font-family: 'Arial', sans-serif;
}

/* Button style */
.stButton>button {
    background-color: #5DB8E6;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px;
}

/* Text area style */
textarea {
    border-radius: 10px;
    padding: 10px;
    font-size: 16px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #B3E5FC;
}

/* Card style */
.stInfo, .stSuccess, .stWarning {
    border-radius: 15px;
    padding: 15px;
    font-size: 16px;
}

/* JSON display style */
.stJson {
    border: 2px solid #0D47A1;
    border-radius: 10px;
    padding: 10px;
    background-color: #E3F2FD;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header with logo
# ----------------------------
st.image("https://upload.wikimedia.org/wikipedia/commons/7/7b/Hospital_icon.png", width=120)
# Add your logo file
st.markdown("<h1 style='text-align: center;'>🏥 Hospital Help Desk Agent</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px;'>AI-powered multi-agent system for hospital assistance</p>", unsafe_allow_html=True)
st.markdown("---")

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.title("🏥 Welcome")
st.sidebar.info(
    """
    This system routes queries to the correct hospital agent:
    
    - 💊 Symptom advice
    - 📅 Appointment booking
    - 🏢 Hospital info

    **Instructions:**
    1. Type your query in the text box.
    2. Click 'Submit'.
    3. View routed agent and response.
    """
)

# ----------------------------
# Columns for stats / info cards
# ----------------------------
col1, col2, col3 = st.columns(3)
col1.metric("Symptom Queries", "💊")
col2.metric("Appointments Booked", "📅")
col3.metric("Hospital Info Queries", "🏢")

# ----------------------------
# User Input
# ----------------------------
st.subheader("Ask your query below:")
user_input = st.text_area(
    "Type symptoms, appointment requests, or info queries...",
    placeholder="e.g., I want to book an appointment for cardiology on Monday. My name is Sravanthi.",
    height=120
)

# ----------------------------
# Submit Button with spinner
# ----------------------------
if st.button("Submit"):
    if not user_input.strip():
        st.warning("⚠️ Please enter a query first!")
    else:
        with st.spinner("Processing your query..."):
            route = router_agent(user_input)

        st.markdown(f"**🧠 Routed to:** {route}")

        # ----------------------------
        # Display agent response in cards
        # ----------------------------
        if route == "symptom_agent":
            response = symptom_agent(user_input)
            st.subheader("💊 Symptom Advice:")
            st.info(response)
        elif route == "appointment_agent":
            response = appointment_agent(user_input)
            st.subheader("📋 Appointment Details:")
            if isinstance(response, dict):
                st.json(response)
            else:
                st.info(response)
        else:
            response = info_agent(user_input)
            st.subheader("🏢 Hospital Info:")
            st.success(response)

# ----------------------------
# Footer
# ----------------------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center;'>Made by <b>Sravanthi</b> | Hackathon Project | Offline GenAI-powered Hospital System</p>",
    unsafe_allow_html=True
)