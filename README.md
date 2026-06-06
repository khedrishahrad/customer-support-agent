# Customer Support Policy Agent

A portfolio learning project demonstrating how an LLM can make intelligent decisions based on business policies. This project showcases key Agentic AI concepts including decision-making, tool calling, and escalation workflows.

**Perfect for**: Understanding LLM-driven decision making, policy-based agents, and structured AI outputs.

---

## 🎯 Project Overview

This application simulates a customer support agent that:

1. **Reads** a customer's message and a business policy document
2. **Decides** the appropriate action using an LLM
3. **Executes** the decision (answer, clarify, use tools, or escalate)
4. **Responds** professionally to the customer

Unlike a simple chatbot that just generates responses, this agent **first decides what action to take** based on policy, ensuring consistency and compliance.

---

## 🏗️ Architecture

```
Customer Message
      ↓
PolicyAgent (GPT-3.5 Turbo)
      ↓
    ┌─────────────────────────────────┐
    │   Decision Engine               │
    │   (Reads policy.md)             │
    └─────────────────────────────────┘
      ↓
    ┌─────────────────────────────────┐
    │   Action Decision               │
    └─────────────────────────────────┘
    ↙         ↓         ↓         ↘
Answer    Ask for   Call Tool  Escalate
Directly  Clarity

   ↓
Final Response to Customer
```

---

## 💡 Agent Decision Types

### 📝 **Answer Directly**
Provide information directly from the policy.

**Example:**
- **Customer**: "What is your refund policy?"
- **Agent Decision**: "answer_directly"
- **Response**: "Refunds are allowed within 30 days if the product is unused..."

### ❓ **Ask Clarification**
Request missing information needed to help.

**Example:**
- **Customer**: "Where is my order?"
- **Agent Decision**: "ask_clarification"
- **Response**: "Could you please provide your order ID?"

### 🔧 **Call Tool**
Use system tools to access information or create records.

**Example:**
- **Customer**: "Where is order 12345?"
- **Agent Decision**: "call_tool" (check_order_status)
- **Tool Result**: `{"order_id": "12345", "status": "Shipped", "tracking": "TRACK5"}`
- **Response**: "Your order 12345 is currently shipped with tracking number TRACK5. Estimated delivery: 2024-01-15"

### 📞 **Escalate**
Forward to support team for manual handling.

**Example:**
- **Customer**: "My order arrived damaged."
- **Agent Decision**: "escalate"
- **Tool**: create_ticket
- **Response**: "I'm sorry to hear that. I've created support ticket TICKET-54321 for our team. A specialist will contact you within 24 hours."

---

## 📋 Example Conversations

### Conversation 1: Policy Question
```
Customer:  "What is your refund policy?"
Agent:     Action: answer_directly
           "Refunds are allowed within 30 days of purchase. 
            The product must be unused and in original condition."
```

### Conversation 2: Missing Information
```
Customer:  "Where is my order?"
Agent:     Action: ask_clarification
           "Could you please provide your order number so I can check 
            the status for you?"
```

### Conversation 3: Order Status Check
```
Customer:  "Where is order 12345?"
Agent:     Action: call_tool (check_order_status)
           Tool Result: {order_id: "12345", status: "In Transit", 
                        estimated_delivery: "2024-01-15"}
           "Great news! Order 12345 is currently in transit and 
            should arrive by 2024-01-15."
```

### Conversation 4: Escalation
```
Customer:  "My order arrived damaged and I want compensation."
Agent:     Action: escalate (create_ticket)
           Tool Result: {ticket_id: "TICKET-12345"}
           "I'm sorry to hear that. I've created support ticket 
            TICKET-12345. Our specialist will contact you within 
            24 hours to help resolve this."
```

---

## 🔄 How Agent Decisions Work

### 1. Policy Loading
The agent loads `policy.md` which contains:
- Refund policies and conditions
- Order tracking requirements
- Escalation triggers
- Sensitive topics requiring human review

### 2. System Prompt
The LLM is given:
- The customer's message
- The full support policy
- Clear instructions on the four decision types
- Guidance on when to use each action

### 3. LLM Decision
GPT-3.5 Turbo analyzes the request and returns structured JSON:
```json
{
  "action": "answer_directly",
  "reason": "Customer is asking about our refund policy",
  "response": "Refunds are available within 30 days..."
}
```

### 4. Action Execution
Based on the action:
- **answer_directly**: Return the response to the customer
- **ask_clarification**: Ask for missing information
- **call_tool**: Execute `check_order_status()` or `create_ticket()`
- **escalate**: Create a support ticket

### 5. Response Delivery
The final response is delivered through the Streamlit UI.

---

## ✨ Key Features

- ✅ **Policy-Driven Decisions**: LLM decisions are guided by business rules
- ✅ **Structured Outputs**: JSON responses ensure consistency
- ✅ **Tool Integration**: Demonstrates tool calling patterns
- ✅ **Escalation Workflow**: Complex issues handled appropriately
- ✅ **Conversation History**: Track agent-customer interactions
- ✅ **Clean Code**: Well-commented, easy to understand
- ✅ **Portfolio-Ready**: Professional, interview-friendly implementation

---

## 🚀 Installation

### Prerequisites
- Python 3.8+
- OpenAI API key ([get one here](https://platform.openai.com/api-keys))

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/customer-support-policy-agent.git
cd customer-support-policy-agent
```

### Step 2: Create Virtual Environment
```bash
# On macOS/Linux
python -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
```bash
cp .env.example .env
```

Then edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-...
```

---

## ▶️ Running the Application

### Start the Streamlit App
```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

### Using the Interface

1. **Enter a customer message** in the text area
2. **Click "Process Message"** button
3. **View the agent's decision** showing:
   - Action type (Answer, Ask, Tool, Escalate)
   - Reason for the decision
   - Customer response
   - Any tool results
4. **Review conversation history** at the bottom

### Try These Examples

- "What is your refund policy?"
- "Where is my order?"
- "Where is order 12345?"
- "My order arrived damaged"

---

## 📁 Project Structure

```
customer-support-policy-agent/
├── README.md                  # This file
├── app.py                     # Streamlit UI application
├── agent.py                   # Policy-driven agent logic
├── tools.py                   # Mock business tools
├── policy.md                  # Business support policy
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
└── .gitignore                # Git ignore patterns
```

### File Descriptions

**app.py** (150 lines)
- Streamlit interface
- Displays agent decisions and responses
- Manages conversation history
- Handles tool execution display

**agent.py** (100 lines)
- `PolicyAgent` class
- Loads policy.md
- Builds system prompt
- Calls OpenAI API
- Parses structured responses

**tools.py** (50 lines)
- `check_order_status(order_id)` - Returns mock order status
- `create_ticket(message)` - Returns mock ticket confirmation

**policy.md** (40 lines)
- Support policy document
- Guides LLM decision-making

---

## 🧠 Learning Concepts Demonstrated

This project teaches:

1. **LLM Decision Making**
   - How to guide LLM choices with system prompts
   - Structured output formats (JSON)
   - Decision consistency through policy

2. **Policy-Driven Agents**
   - Loading and using reference documents
   - Policy-based rule enforcement
   - Context-aware responses

3. **Tool Calling**
   - Detecting when to use tools
   - Executing tools based on LLM decisions
   - Integrating tool results into responses

4. **Escalation Workflows**
   - Identifying complex issues
   - Creating support tickets
   - Professional handoff to humans

5. **Error Handling**
   - Graceful error responses
   - Validation of LLM outputs
   - Fallback behaviors

---

## 🔧 Customization

### Add New Support Policies
Edit `policy.md` and add your rules. The agent will automatically consider them.

### Add New Tools
1. Create a function in `tools.py`
2. Reference it in `agent.py` when handling "call_tool" decisions
3. The agent will decide when to use it

### Change the LLM Model
In `agent.py`, modify the `model` variable:
```python
self.model = "gpt-4"  # Or any other OpenAI model
```

### Adjust Agent Behavior
Modify the `_build_system_prompt()` method in `agent.py` to change how the agent thinks.

---

## 📊 Technical Details

### API Calls
- **OpenAI API**: gpt-3.5-turbo with JSON mode
- **Temperature**: 0.3 (low randomness for consistent decisions)
- **Max Tokens**: 500 per response

### Response Format
All agent decisions are structured JSON:
```json
{
  "action": "answer_directly|ask_clarification|call_tool|escalate",
  "reason": "Explanation of why this action was chosen",
  "response": "The message to send to the customer",
  "tool_used": "check_order_status|create_ticket",  // Only if action is call_tool
  "tool_result": {}  // Tool execution result
}
```

---

## 🎓 Future Improvements

Potential enhancements (not required for learning):

- **Persistent Storage**: Save conversations to SQLite database
- **User Authentication**: Track conversations by user
- **Multi-turn Context**: Remember previous conversations
- **Analytics Dashboard**: Track decision distribution
- **A/B Testing**: Compare different policy versions
- **Real Database**: Connect to actual order management system
- **Advanced NLP**: Sentiment analysis, intent detection
- **Feedback Loop**: Learn from support team corrections

---

## 📝 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

This is a learning project. Feel free to fork, modify, and adapt it for your own use!

---

## 📚 Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Streamlit Documentation](https://docs.streamlit.io)
- [LLM Agent Patterns](https://python.langchain.com/docs/modules/agents/)
- [Prompt Engineering](https://platform.openai.com/docs/guides/prompt-engineering)

---

## ❓ FAQ

**Q: Why use structured JSON outputs?**
A: Structured outputs ensure consistent, parseable responses that can be reliably processed by your application.

**Q: Can I use GPT-4 instead of GPT-3.5?**
A: Yes! Change the `model` variable in `agent.py`. GPT-4 will be more accurate but slightly slower and more expensive.

**Q: How do I add new decision types?**
A: Add to the `valid_actions` list in `agent.py` and update the system prompt in `_build_system_prompt()`.

**Q: Why are tools mocked?**
A: Mocking keeps the project self-contained and demonstration-focused. In production, replace them with real API calls.

**Q: Can I deploy this?**
A: Yes! You can deploy the Streamlit app to Streamlit Cloud for free. See [Streamlit deployment docs](https://docs.streamlit.io/deploy).

---

## 📧 Questions or Feedback?

This is a learning project. If you have questions, feel free to explore the code and experiment!

**Built with ❤️ for learning Agentic AI**
