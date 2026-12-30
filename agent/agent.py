# Import the configured chat model used by the agent.
from models import model

# Import the tools the agent can use during refund conversations.
from tools import calculate_right_refund, get_user_purchase_history, get_today_date, issue_refund_ticket

# Import a function that loads environment variables from a .env file.
from dotenv import load_dotenv

# Import LangChain's function for creating an agent.
from langchain.agents import create_agent

# Import the instructions that define the agent's role and behavior.
from prompts import agent_system_prompt

# Import Python's logging module for application logging.
import logging

# Import the Pydantic model that defines the agent's structured response.
from objects import Answer

# Import an in-memory checkpointer for preserving conversation state.
from langgraph.checkpoint.memory import InMemorySaver

# Import the LangChain message type used to represent user input.
from langchain.messages import HumanMessage

# Import uuid4 for generating unique conversation or user identifiers.
from uuid import uuid4


# Load environment variables such as API keys from the local .env file.
load_dotenv()

# Create the refund-support agent with a model, instructions, tools, and response format.
agent = create_agent(
    # Select the chat model that will process prompts and generate responses.
    model=model,

    # Provide the system prompt that defines the agent's refund behavior.
    system_prompt=agent_system_prompt,

    # Register all tools the agent is allowed to call.
    tools=[
        calculate_right_refund,
        issue_refund_ticket,
        get_user_purchase_history,
        get_today_date,
    ],

    # Require responses to follow the Answer Pydantic model.
    response_format=Answer,

    # Keep conversation state in memory so later turns can continue the same context.
    checkpointer=InMemorySaver(),
)

# Define a function that runs one interactive refund-support conversation.
def run_conversation():
    # Create a unique thread ID so the checkpointer keeps this conversation's state together.
    config = {"configurable": {"thread_id": str(uuid4())}}

    # Define the customer's initial refund request.
    text = "I would like to request a refund"

    # Display the initial request in the terminal.
    print(text)

    # Convert the initial text into a LangChain HumanMessage.
    question = HumanMessage(content=text)

    # Start the loop with the conversation marked as active.
    conversation = True

    # Repeat until the structured agent response says the conversation is complete.
    while conversation:
        # Send the latest user message to the agent using the conversation's thread ID.
        response = agent.invoke({"messages": question}, config=config)

        # Extract the Pydantic-formatted Answer returned by the agent.
        structured_response = response["structured_response"]

        # Print the answer text for the customer.
        print(structured_response.answer)

        # Update the loop condition based on whether more conversation is needed.
        conversation = structured_response.conversation

        # Ask for a reply only when the agent expects the conversation to continue.
        if conversation:
            # Read the customer's next reply from the terminal.
            user_input = input("reply: \n")

            # Convert the reply into a LangChain HumanMessage for the next agent call.
            question = HumanMessage(content=user_input)

    # Display a message after the agent indicates that the conversation is finished.
    print("the job is done!")


# Call the function from module level so the conversation starts when this file runs.
#run_conversation()