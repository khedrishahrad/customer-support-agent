# Customer Support Policy Agent - Streamlit Application
# A simple UI for interacting with the policy-driven support agent

import streamlit as st
import json
from agent import PolicyAgent
from tools import check_order_status, create_ticket


@st.cache_resource
def get_agent():
    """Cache the agent to avoid reinitializing it on every run."""
    return PolicyAgent()


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "agent" not in st.session_state:
        st.session_state.agent = get_agent()
    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []
    if "latest_decision" not in st.session_state:
        st.session_state.latest_decision = None


def format_tool_result(tool_name, result):
    """Format the result of a tool call for display."""
    return f"**Tool Result ({tool_name}):**\n```json\n{json.dumps(result, indent=2)}\n```"


def handle_decision(decision, customer_message):
    """
    Process the agent's decision and execute any necessary actions.
    
    Args:
        decision (dict): The agent's decision
        customer_message (str): The original customer message
    """
    action = decision.get("action", "unknown")
    tool_result = None
    
    # Execute actions based on decision
    if action == "call_tool":
        if "check_order_status" in decision.get("response", "").lower() or \
           "order" in customer_message.lower():
            # Extract order ID from the message (simple approach)
            words = customer_message.split()
            order_id = None
            for i, word in enumerate(words):
                if word.lower() in ["order", "#"] and i + 1 < len(words):
                    order_id = words[i + 1].strip("#")
                    break
            
            if not order_id:
                # Look for numeric patterns
                for word in words:
                    if word.isdigit() and len(word) >= 4:
                        order_id = word
                        break
            
            if order_id:
                tool_result = check_order_status(order_id)
                decision["tool_used"] = "check_order_status"
                decision["tool_result"] = tool_result
        else:
            # Create ticket for other tool calls
            tool_result = create_ticket(customer_message)
            decision["tool_used"] = "create_ticket"
            decision["tool_result"] = tool_result
    
    return decision


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Customer Support Policy Agent",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Customer Support Policy Agent")
    st.markdown("""
    A demonstration of an AI agent that makes decisions based on business policies.
    The agent decides the best action for each customer inquiry and provides appropriate responses.
    """)
    
    # Initialize session state
    initialize_session_state()
    
    # Sidebar for information
    with st.sidebar:
        st.subheader("ℹ️ About This Agent")
        st.markdown("""
        This agent demonstrates how an LLM can be guided by business policies
        to make consistent decisions about customer support inquiries.
        
        **Agent Actions:**
        - 📝 **Answer Directly**: Provide information from policy
        - ❓ **Ask Clarification**: Request missing information
        - 🔧 **Call Tool**: Use tools to check orders or create tickets
        - 📞 **Escalate**: Forward to support team
        """)
        
        st.divider()
        st.subheader("📋 Quick Examples")
        examples = {
            "Policy Question": "What is your refund policy?",
            "Order Tracking": "Where is order 12345?",
            "Damaged Item": "My order arrived damaged",
            "Incomplete Request": "Where is my order?"
        }
        
        for label, example in examples.items():
            if st.button(f"Try: {label}", key=f"example_{label}"):
                st.session_state.customer_input = example
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📧 Enter Customer Message")
        customer_message = st.text_area(
            "What is the customer asking?",
            value=st.session_state.get("customer_input", ""),
            height=100,
            key="message_input",
            placeholder="Enter a customer support inquiry...",
            label_visibility="collapsed"
        )
        
        if st.button("🚀 Process Message", type="primary", use_container_width=True):
            if not customer_message.strip():
                st.error("Please enter a customer message")
            else:
                with st.spinner("Agent is processing..."):
                    # If the agent previously asked for clarification, include that exchange
                    # in the prompt so the LLM can interpret the follow-up correctly.
                    latest_entry = st.session_state.get("latest_decision")
                    if latest_entry and latest_entry.get("decision", {}).get("action") == "ask_clarification":
                        prev_customer = latest_entry.get("customer", "")
                        prev_agent_resp = latest_entry.get("decision", {}).get("response", "")
                        context_message = (
                            f"Previous exchange:\nCustomer: {prev_customer}\nAgent: {prev_agent_resp}\n\nNow the customer replies: {customer_message}"
                        )
                        decision = st.session_state.agent.decide(context_message)
                    else:
                        # Normal single-message call
                        decision = st.session_state.agent.decide(customer_message)

                    # Handle any tool calls
                    decision = handle_decision(decision, customer_message)

                    # Append to conversation history and set latest
                    entry = {
                        "customer": customer_message,
                        "decision": decision
                    }
                    st.session_state.conversation_history.append(entry)
                    st.session_state.latest_decision = entry

                    # Clear input
                    st.session_state.customer_input = ""
    
    with col2:
        latest = st.session_state.get("latest_decision")
        if latest:
            decision = latest["decision"]

            st.subheader("🔍 Agent Decision")

            # Display action badge
            action = decision.get("action", "unknown")
            action_colors = {
                "answer_directly": "🟢",
                "ask_clarification": "🟡",
                "call_tool": "🔵",
                "escalate": "🔴"
            }

            st.markdown(f"**Action**: {action_colors.get(action, '⚪')} `{action}`")
            st.markdown(f"**Reason**: {decision.get('reason', 'N/A')}")

            st.divider()
            st.subheader("💬 Response")
            st.info(decision.get("response", "No response provided"))

            # Display tool result if present
            if "tool_result" in decision:
                st.divider()
                st.subheader("🔧 Tool Execution")
                tool_name = decision.get("tool_used", "Unknown")
                result = decision.get("tool_result", {})

                if result.get("error"):
                    st.error(f"Tool Error ({tool_name}): {result.get('error')}")
                else:
                    st.json(result)

            # Display error if present
            if "error" in decision:
                st.warning(f"⚠️ Error: {decision['error']}")
    
    # Conversation history
    if st.session_state.conversation_history:
        st.divider()
        st.subheader("📜 Conversation History")

        for i, entry in enumerate(st.session_state.conversation_history[::-1], 1):
            index = len(st.session_state.conversation_history) - i + 1
            with st.expander(f"Message {index}: {entry['customer'][:50]}..."):
                st.markdown(f"**Customer**: {entry['customer']}")

                decision = entry["decision"]
                st.markdown(f"**Agent Action**: `{decision.get('action', 'unknown')}`")
                st.markdown(f"**Reason**: {decision.get('reason', 'N/A')}")
                st.markdown(f"**Response**: {decision.get('response', 'N/A')}")

                if "tool_result" in decision:
                    st.json(decision.get("tool_result", {}))

        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.conversation_history = []
            st.rerun()


if __name__ == "__main__":
    main()
