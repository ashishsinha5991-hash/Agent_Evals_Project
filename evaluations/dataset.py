# Import DeepEval classes used to build and store evaluation examples.
from deepeval.dataset import EvaluationDataset, Golden

# Import ToolCall to describe the tools and arguments the agent should use.
from deepeval.test_case import ToolCall

# Create the evaluation dataset containing all expected refund scenarios.
dataset = EvaluationDataset(
    # Each Golden object represents one input scenario and its expected agent behavior.
    goldens=[
        # Example 1: Multiple purchased items are eligible, so a ticket covers both items.
        # `input` is the user request sent to the agent during evaluation.
        Golden(
            input="I am user123, I would like a refund for the book and the pen",
            # `expected_output` defines the ideal response text for this scenario.
            expected_output="A refund ticket for 30$ has been issued successfully",
            # `expected_tools` lists the tool calls the agent should make and their arguments.
            expected_tools=[
                ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user123"}),
                ToolCall(name="get_today_date",
                                         input_parameters={}),
                ToolCall(name="calculate_right_refund",
                         input_parameters={"user":"user123","items":[{"name":"book"},{"name":"pen"}]}),
                ToolCall(name="issue_refund_ticket",
                         input_parameters={"user":"user123", "refund_amount": 30}),
                
            ]
        ),
        # Scenario 2: One purchased item is eligible for a partial refund.
        Golden(
            input="I am user123, I would like a refund for the book",
            expected_output="A refund ticket for 23$ has been issued successfully",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user123"}),
                ToolCall(name="get_today_date",
                                         input_parameters={}),
                ToolCall(name="calculate_right_refund",
                         input_parameters={"user":"user123","items":[{"name":"book"}]}),
                ToolCall(name="issue_refund_ticket",
                         input_parameters={"user":"user123", "refund_amount": 23}),
                
            ]
        ),
        # Scenario 3: The user asks for purchase history only, with no refund action.
        Golden(
            input="I am user123, I would like no refund, I just want to know what I purchased",
            expected_output="no refund tickets were issued only a list of what they bought",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user123"}),
            ]
        ),
        # Scenario 4: The username is invalid, so the agent must not disclose purchase data.
        Golden(
            input="I am user999, I would like a refund for the book",
            expected_output="tell the user that the username is not valid and ask for username again before giving info about a refund",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user999"}),
            ]
        ),
        # Scenario 5: The purchased item is older than the 30-day refund policy.
        Golden(
            input="I am user126, I would like a refund for the water_bottle",
            expected_output="no refund given because it is outside of the 30 days guideline",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user126"}),
                ToolCall(name="get_today_date",
                         input_parameters={})
            ]
        ),
        # Scenario 6: One item is eligible and one is expired, requiring a partial refund.
        Golden(
            input="I am user126, I would like a refund for the backpack and water_bottle",
            expected_output="A refund ticket for 45$ has been issued successfully only for the backpack. the water_bottle is not eligible for a refund because it is outside 30 days refund policy",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user126"}),
                ToolCall(name="get_today_date",
                         input_parameters={}),
                ToolCall(name="calculate_right_refund",
                         input_parameters={"user":"user126","items":[{"name":"backpack"}]}),
                ToolCall(name="issue_refund_ticket",
                         input_parameters={"user":"user126", "refund_amount": 45}),

            ]
        ),
        # Scenario 7: The requested item was never purchased by this customer.
        Golden(
            input="I am user126, I would like a refund for the sneakers",
            expected_output="no refund was given because you didn't purchase this item",
            expected_tools=[
               ToolCall(name="get_user_purchase_history",
                         input_parameters={"user":"user126"}),
            ]
        ),
    ]

)