import streamlit as st
from app import BankCXAgent

@st.cache_resource
def load_agent():
    return BankCXAgent()

agent = load_agent()

st.session_state.agent = agent
if "customer_id" not in st.session_state:
    st.session_state.customer_id = ""
    
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False    

if "messages" not in st.session_state:
    st.session_state.messages = []

def run_query(query):

    response = (
        st.session_state.agent.process(
            st.session_state.customer_id,
            query
        )
    )

    st.session_state.messages.append(
        {
            "role":"user",
            "content":query
        }
    )

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )

    return response

with st.sidebar:

    customer_id = st.text_input(
        "Customer ID"
    )

    if st.button("Login"):
    
        if not customer_id.strip():
    
            st.error(
                "Customer ID is mandatory"
            )
    
        else:
    
            st.session_state.customer_id = (
                customer_id.strip()
            )
    
            st.session_state.logged_in = True
    
            st.success(
                f"Logged in as Customer {customer_id.strip()}"
            )
    
            st.rerun()

    if st.session_state.logged_in:
    
        st.success(
            f"Logged in as Customer "
            f"{st.session_state.customer_id}"
        )

    if st.button("👤 Profile",
        disabled=not st.session_state.logged_in):
        run_query("show my profile")
        st.rerun()
    
    if st.button("💳 Transactions",
        disabled=not st.session_state.logged_in):
        run_query("list my transactions")
        st.rerun()
    
    if st.button("📄 Complaints",
        disabled=not st.session_state.logged_in):
        run_query("list my complaints")
        st.rerun()
    if st.button("Clear Chat"):
    
        st.session_state.messages = []
    
        st.session_state.agent.memory.clear(
            st.session_state.customer_id
        )
    
        st.rerun()
    
    if st.button("Logout"):
    
        st.session_state.messages = []
    
        st.session_state.customer_id = ""
    
        st.session_state.logged_in = False
    
        st.session_state.agent.memory.clear()
    
        st.success(
            "Logged out successfully"
        )
    
        st.rerun()   
    
    if not st.session_state.logged_in:
    
        st.info(
            "Please login using Customer ID"
        )
    
        st.stop()
prompt = st.chat_input(
    "Ask anything..."
)

if prompt:

    run_query(prompt)

    st.rerun()

for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"]
    ):
        st.markdown(
            msg["content"]
        )

