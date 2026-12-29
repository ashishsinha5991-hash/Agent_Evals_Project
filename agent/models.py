# Import a function that loads variables from a .env file into the environment.
from dotenv import load_dotenv

# Import LangChain's factory for creating a chat model from a provider/model name.
from langchain.chat_models import init_chat_model

# Load environment variables (such as API keys) from the local .env file.
load_dotenv()

# Create a chat model instance using the specified model name.
model = init_chat_model(model="gpt-6-luna")
#model = init_chat_model(model="gpt-4o-mini")


# Send a text prompt to the model and store its response.
#response = model.invoke("Tell me something about deepeval in 2 sentences")

# Print only the text content from the model's response.
#print(response.content)