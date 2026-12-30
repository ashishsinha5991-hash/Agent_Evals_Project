# Import LangChain's decorator for registering Python functions as agent tools.
from langchain.tools import tool

# Import the customer purchase data used by the refund tools.
from data import users_data

# Import a function that loads environment variables from a .env file.
from dotenv import load_dotenv

# Import Python's logging module for recording tool usage.
import logging

# Import the Pydantic model that represents an item being refunded.
from objects import PurchaseItem

# Import a date utility for retrieving today's date.
from datetime import date

# Load environment variables into the process environment.
load_dotenv()

# Configure Python's global logging behavior for this module.
logging.basicConfig(
    # Show messages at the INFO level and above, including INFO, WARNING, and ERROR.
    level=logging.INFO,

    # Define the log format with a timestamp, severity level, and log message.
    format="%(asctime)s | %(levelname)s | %(message)s ",
)


@tool
def get_user_purchase_history(user: str) -> dict:
    """Return a user's purchase history or an error when the user is unknown."""
    # Record which user's purchase history is being requested.
    logging.info(f"using get_user_purchase_history tool on user: {user}")

    # Return the user's purchases only when their username exists.
    if users_data.get(user):
        return users_data[user]

    # Return an error status when no matching user is found.
    return {"status": "there was no username found"}


@tool
def calculate_right_refund(user: str, items: list[PurchaseItem]) -> str:
    """Calculate the total refund for purchased items requested by a user."""
    # Record which user is having their refund calculated.
    logging.info(f"using calculate_right_refund tool to get user's: {user} refund")

    # Proceed only when the username exists in the purchase data.
    if users_data.get(user):
        total_refund = 0

        # Check each requested item and add its price to the refund total.
        for item in items:
            if users_data[user].get(item.name):
                total_refund += users_data[user][item.name]["price"]

        # Return the calculated refund amount as text.
        return f"the value of the refund is: {total_refund}"

    # Return an error status when no matching user is found.
    return {"status": "there was no username found"}


@tool
def issue_refund_ticket(user: str, refund_amount: int) -> str:
    """Create a refund ticket for a user with the specified refund amount."""
    # Record that a refund ticket is being issued.
    logging.info(f"using issue_refund_ticket for user: {user}")

    # Return confirmation containing the refund amount.
    return f"a refund ticket has been issued successfully with the amount of {refund_amount}"


@tool
def get_today_date() -> str:
    """Return today's date in YYYY-MM-DD format.
    This tool takes no arguments"""
    # Record that the current date tool is being used.
    logging.info(f"using the date tool")

    # Return today's date as an ISO-formatted string.
    return date.today().isoformat()

"""
# Test the purchase-history tool with a known user.
print(get_user_purchase_history.invoke("user123"))

# Create Pydantic objects representing the book and pen requested for refund.
book = PurchaseItem(name="book")
pen = PurchaseItem(name="pen")

# Test the refund-calculation tool with user123 and the two selected items.
print(calculate_right_refund.invoke({"user": "user123", "items": [book, pen]}))

# Test issuing a refund ticket for user123.
print(issue_refund_ticket.invoke({"user": "user123", "refund_amount": 30}))

# Test the current-date tool.
print(get_today_date.invoke("user123"))
"""