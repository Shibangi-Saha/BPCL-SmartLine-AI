import pandas as pd
import streamlit as st
from PIL import Image
from openai import OpenAI
import os
from dotenv import load_dotenv

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()
st.write(os.getenv("OPENROUTER_API_KEY"))

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# -----------------------------
# Load CSV Files
# -----------------------------
customers = pd.read_csv("data/customers.csv")
bookings = pd.read_csv("data/bookings.csv")
complaints = pd.read_csv("data/complaints.csv")
prices = pd.read_csv("data/price_history.csv")
faq = pd.read_csv("data/faq.csv")

# -----------------------------
# Streamlit Page Settings
# -----------------------------
st.set_page_config(
    page_title="BPCL SmartLine AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color: #f7f9fc;
}

h1 {
    color: #003366;
}

[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# BPCL Logo
# -----------------------------

logo = Image.open("images/bpcl_logo.png")

st.image(
    logo,
    width=150
)

# -----------------------------
# Sidebar Login
# -----------------------------
st.sidebar.title("🔐 Customer Login")

customer_id = st.sidebar.text_input("Customer ID").strip()
booking_id = st.sidebar.text_input("Booking ID").strip()

customer = None
booking = None

# -----------------------------
# Find Customer
# -----------------------------
if customer_id:

    customer_data = customers[
        customers["Customer ID"].astype(str) == customer_id
    ]

    if not customer_data.empty:
        customer = customer_data.iloc[0]
        st.sidebar.success(
            f"Welcome, {customer['Customer Name']}"
        )
    else:
        st.sidebar.error("Customer ID not found.") 

# -----------------------------
# Find Booking
# -----------------------------
if booking_id:

    booking_data = bookings[
        bookings["Booking ID"].astype(str) == booking_id
    ]

    if not booking_data.empty:

        booking = booking_data.iloc[0]

        st.sidebar.info(
            f"Booking Status: {booking['Delivery Status']}"
        )

    else:
        st.sidebar.error("Booking ID not found.")


# -----------------------------
# Main Page
# -----------------------------
col1, col2 = st.columns([1,5])

with col2:
    st.title("🤖 BPCL SmartLine AI Assistant")
    st.caption("AI Powered LPG Customer Support")
    with col2:
    st.title("🤖 BPCL SmartLine AI Assistant")
    st.caption("AI Powered LPG Customer Support")


# ==========================================
# Demo Credentials
# ==========================================

with st.expander("🧪 Demo Customer Details (Click to Test)"):

    st.markdown("""
### Test Customers

| Customer | Customer ID | Booking ID |
|----------|-------------|------------|
| Aarav Sharma | C001 | BP1001 |
| Priya Singh | C002 | BP1002 |
| Rahul Verma | C003 | BP1003 |

### Sample Questions

- What is my booking status?
- Track my LPG delivery.
- Why is my cylinder delayed?
- What is today's LPG price?
- What is my complaint status?
""")


st.info("""
👋 Welcome to BPCL SmartLine AI Assistant

I can help you with:

• LPG booking status
• Delivery tracking
• Delay reasons
• LPG price updates
• Complaint status
""")

st.info(
"""
👋 Welcome to BPCL SmartLine AI Assistant

I can help you with:

• LPG booking status  
• Delivery tracking  
• Delay reasons  
• LPG price updates  
• Complaint status
"""
)
# ===========================================
# Customer Dashboard
# ===========================================
if customer is not None:

    st.success("✅ Customer Logged In")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("👤 Customer", customer["Customer Name"])
        st.metric("🏙️ City", customer["City"])

    with c2:
        if booking is not None:
            st.metric("📦 Booking ID", booking["Booking ID"])
            st.metric("🚚 Status", booking["Delivery Status"])

    st.divider()

# ===========================================

with col1:
    st.write("✅ Booking Confirmation")
    st.write("✅ Delivery Tracking")
    st.write("✅ Delay Notifications")

with col2:
    st.write("✅ LPG Price Updates")
    st.write("✅ Complaint Registration")
    st.write("✅ General BPCL Queries")

st.divider()

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------
# Quick Action Buttons
# -----------------------------
col1, col2, col3 = st.columns(3)

button_query = None

with col1:
    if st.button("📦 Check Booking"):
        button_query = "What is my booking status?"

with col2:
    if st.button("🚚 Track Delivery"):
        button_query = "Track my LPG delivery."

with col3:
    if st.button("💰 LPG Price"):
        button_query = "What is today's LPG price?"

# -----------------------------
# Chat Input
# -----------------------------
user_input = st.chat_input("Ask me anything...")

# If a button is clicked, use that as the user input
if button_query:
    user_input = button_query

if user_input:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)
    # -----------------------------
    # Prepare Customer Information
    # -----------------------------
    customer_info = ""

    # Customer Details
    if customer is not None:

        customer_info += f"""
Customer Name: {customer['Customer Name']}
Customer ID: {customer['Customer ID']}
Mobile Number: {customer['Mobile Number']}
City: {customer['City']}
"""

    # Booking Details
    if booking is not None:

        customer_info += f"""
Booking ID: {booking['Booking ID']}
Booking Date: {booking['Booking Date']}
Delivery Status: {booking['Delivery Status']}
Delivery Window: {booking['Delivery Window']}
Delay Reason: {booking['Delay Reason']}
Expected Delivery Date: {booking['Expected Delivery Date']}
"""

    # Latest LPG Price
    latest_price = prices.iloc[-1]

    customer_info += f"""
Current Domestic LPG Price: ₹{latest_price['Domestic LPG Price']}
Effective Date: {latest_price['Effective Date']}
"""

    # Complaint Details
    if booking is not None:

        complaint = complaints[
            complaints["Booking ID"].astype(str) == str(booking["Booking ID"])
        ]

        if not complaint.empty:

            customer_info += "\nComplaint Details:\n"

            for _, row in complaint.iterrows():

                customer_info += f"""
Ticket ID: {row['Ticket ID']}
Complaint Type: {row['Complaint Type']}
Complaint Status: {row['Status']}
Raised On: {row['Raised On']}
"""

    # -----------------------------
    # AI Prompt
    # -----------------------------
        prompt = f"""
    You are BPCL SmartLine AI Assistant.

    You help customers with:

    • LPG Booking Confirmation
    • Delivery Tracking
    • Delivery Delay Information
    • LPG Price Updates
    • Complaint Registration
    • BPCL SmartLine App Support

    Customer Information:

    {customer_info}

    Customer Question:
    {user_input}

    Instructions:

    1. Answer ONLY using the information provided above.
    2. Never make up booking details.
    3. If Customer ID or Booking ID is missing, politely ask the user to enter them in the sidebar.
    4. Be professional, concise and friendly.
    5. Keep answers under 120 words.
    """
    # -----------------------------
    # Check FAQ First
    # -----------------------------

    faq_match = pd.DataFrame()

    # Check if the user's question exactly matches an FAQ

    # -----------------------------
    # Generate Response
    # -----------------------------
    if not faq_match.empty:

        # Return FAQ answer directly
        ai_response = faq_match.iloc[0]["Answer"]

    else:

        try:

            response = client.chat.completions.create(
                model="meta-llama/llama-3.1-8b-instruct",
                messages=[
                    {
                        "role": "system",
                        "content": """
    You are BPCL SmartLine AI Assistant.

    You ONLY answer questions related to:
    - LPG booking
    - Delivery status
    - LPG prices
    - Complaints
    - BPCL SmartLine support

    Use ONLY the customer information provided.
    Never make up booking details.
    If Customer ID or Booking ID is missing, politely ask the customer to enter them in the sidebar.
    Keep answers short, professional and friendly.
    """
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            ai_response = response.choices[0].message.content

        except Exception as e:

            ai_response = str(e)
            

    # -----------------------------
    # Save Assistant Response
    # -----------------------------
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

    # -----------------------------
    # Display Assistant Response
    # -----------------------------
    with st.chat_message("assistant"):
        st.write(ai_response)
