# Mock Business Tools
# These tools simulate system interactions a real agent might perform

import random
import string
from datetime import datetime, timedelta


def check_order_status(order_id):
    """
    Mock function to check order status.
    In a real system, this would query a database.
    
    Args:
        order_id (str): The customer's order ID
        
    Returns:
        dict: Order status information
    """
    if not order_id or not order_id.strip():
        return {
            "error": "Invalid order ID",
            "status": "failed"
        }
    
    # Simulate different order statuses
    statuses = ["Processing", "Shipped", "In Transit", "Delivered"]
    status = random.choice(statuses)
    
    # Simulate delivery dates
    delivery_days = random.randint(1, 7)
    estimated_delivery = (datetime.now() + timedelta(days=delivery_days)).strftime("%Y-%m-%d")
    
    return {
        "order_id": order_id.upper(),
        "status": status,
        "estimated_delivery": estimated_delivery,
        "tracking_number": f"TRACK{order_id[-4:].upper()}",
        "last_update": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


def create_ticket(customer_message):
    """
    Mock function to create a support ticket.
    In a real system, this would create a database record.
    
    Args:
        customer_message (str): The customer's message/issue
        
    Returns:
        dict: Ticket creation confirmation
    """
    # Generate a fake ticket ID
    ticket_id = f"TICKET-{random.randint(10000, 99999)}"
    
    return {
        "ticket_id": ticket_id,
        "status": "Created",
        "priority": "Normal",
        "assigned_to": "Support Team",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "message": "Your support ticket has been created. A specialist will contact you within 24 hours."
    }
