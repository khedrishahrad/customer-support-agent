# Policy-Driven Customer Support Agent
# Handles customer inquiries based on business policy and makes structured decisions

import json
import os
import ssl


import openai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set API key
openai.api_key = os.getenv("OPENAI_API_KEY")
# openai.verify_ssl_certs = False


class PolicyAgent:
    """
    An LLM-based agent that decides how to handle customer support requests
    based on a business policy document.
    """
    
    def __init__(self):
        """Initialize the agent with policy."""
        self.model = "gpt-3.5-turbo"
        self.policy = self._load_policy()
        self.system_prompt = self._build_system_prompt()
    
    def _load_policy(self):
        """Load the policy document from file."""
        try:
            base_dir = os.path.dirname(__file__)
            policy_path = os.path.join(base_dir, "policy.md")
            with open(policy_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError("policy.md not found. Please ensure policy.md exists in the project directory.")
    
    def _build_system_prompt(self):
        """Build the system prompt that guides the LLM."""
        return f"""You are a customer support policy agent.

Your responsibility is to:
1. Read the customer's message
2. Review the support policy
3. Decide the BEST action to take
4. Provide an appropriate response

AVAILABLE ACTIONS:
- answer_directly: Provide information directly from the policy
- ask_clarification: Ask the customer for missing information needed to help them
- call_tool: Use a tool (check_order_status or create_ticket) to help resolve the issue
- escalate: Forward to the support team for manual handling

POLICY:
{self.policy}

INSTRUCTIONS:
- Always respond with valid JSON
- The "action" must be one of: answer_directly, ask_clarification, call_tool, escalate
- The "reason" should explain why you chose this action
- The "response" should be a helpful message to the customer
- If action is "call_tool", specify which tool: check_order_status or create_ticket
- Keep responses professional and friendly
- Never make up information not in the policy"""
    
    def decide(self, customer_message):
        """
        Analyze a customer message and decide the appropriate action.
        
        Args:
            customer_message (str): The customer's inquiry
            
        Returns:
            dict: Decision with action, reason, response, and optional tool
        """
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": f"Customer message: {customer_message}"}
                ],
                temperature=0.3,  # Lower temperature for consistent decision-making
                max_tokens=500
            )
            
            # Parse the LLM response
            response_text = response["choices"][0]["message"]["content"]
            decision = json.loads(response_text)
            
            # Validate the decision has required fields
            required_fields = ["action", "reason", "response"]
            if not all(field in decision for field in required_fields):
                return self._error_response("Invalid LLM response format")
            
            # Validate the action is one of the allowed values
            valid_actions = ["answer_directly", "ask_clarification", "call_tool", "escalate"]
            if decision["action"] not in valid_actions:
                return self._error_response(f"Invalid action: {decision['action']}")
            
            return decision
            
        except json.JSONDecodeError:
            return self._error_response("Failed to parse LLM response as JSON")
        except Exception as e:
            return self._error_response(f"Error calling LLM: {str(e)}")
    
    def _error_response(self, error_message):
        """Generate an error response."""
        return {
            "action": "escalate",
            "reason": "An error occurred processing the request",
            "response": "I apologize for the inconvenience. Please allow me to escalate this to our support team.",
            "error": error_message
        }
