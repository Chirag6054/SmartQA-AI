import streamlit as st
import requests

# 1. Configure Browser Window Metadata
st.set_page_config(
    page_title="NetGuard AI Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Define target endpoint matching active FastAPI configuration
BACKEND_URL = "http://127.0.0.1:8000/api/chat"

# 2. Main Interface Layout
st.title("NetGuard AI Network Intelligence Terminal")
st.markdown("---")

# Initialize persistent message stream array in browser session state memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display entire dialogue matrix block sequentially
for dynamic_message in st.session_state.chat_history:
    with st.chat_message(dynamic_message["role"]):
        st.markdown(dynamic_message["content"])

# 3. Handle Inbound User Input Strings
if user_query := st.chat_input("Enter hardware configuration or network security question..."):
    
    # Render user prompt immediately onto screen interface
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.chat_history.append({"role": "user", "content": user_query})

    # Render loading container while streaming data over network socket
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        response_placeholder.markdown("SYSTEM INFO: Querying local index database and calling generation engine...")
        
        try:
            # Construct and execute high-speed POST request payload to backend engine
            network_payload = {"question": user_query}
            api_response = requests.post(
                BACKEND_URL, 
                json=network_payload,
                timeout=30.0  # Prevents infinite UI hanging if engine blocks
            )
            
            # Verify HTTP Status code accuracy
            if api_response.status_code == 200:
                parsed_data = api_response.json()
                final_answer = parsed_data.get("answer", "CRITICAL ERROR: Null text sequence payload returned.")
                
                # Render clean finalized text to dashboard interface
                response_placeholder.markdown(final_answer)
                st.session_state.chat_history.append({"role": "assistant", "content": final_answer})
            else:
                error_detail = api_response.json().get("detail", "Unknown server fault.")
                response_placeholder.error(f"BACKEND FAULT [HTTP {api_response.status_code}]: {error_detail}")
                
        except requests.exceptions.ConnectionError:
            response_placeholder.error("CRITICAL CONNECTION FAULT: Unable to verify contact with FastAPI engine. Ensure server is active on port 8000.")
        except Exception as general_error:
            response_placeholder.error(f"RUNTIME EXCEPTION: {str(general_error)}")