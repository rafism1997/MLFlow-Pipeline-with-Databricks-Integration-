import mlflow 
import os 
from dotenv import load_dotenv 
import os 

# pyrefly: ignore [missing-import]
from anthropic import Anthropic 


load_dotenv()
os.getenv("CLAUDE_API_KEY")
client = Anthropic(api_key=os.getenv("CLAUDE_API_KEY"))
MODEL = "claude-sonnet-5"

# prompt_v1 = """
# You are an expert at extracting information and filling out templates.
# Complete the following fields:

# ## Classification
# - **Is this a question about course schedules or availability?** (Yes/No)
# - **Is this about tuition and fees?** (Yes/No)
# - **Is this about campus/facilities?** (Yes/No)
# - **Is this a general inquiry?** (Yes/No)

# ## Required Fields
# - **Intended Audience:** (Current Student/Prospective Student/Alumni/Faculty/Other)
# - **Priority Level:** (High/Medium/Low)
# - **Topic:** (General, Course, Admission, Fee, Facility, Other)
# - **Complexity:** (Simple/Moderate/Complex)

# ## Template Fulfillment
# 1. If the question is about **course schedules**: Fill in the `Course_Name`, `Course_ID`, and `Semester` fields.
# 2. If the question is about **tuition and fees**: Fill in the `Fee_Type` and `Payment_Deadline` fields.
# 3. If the question is about **campus/facilities**: Fill in the `Facility_Name` and `Location` fields.

# ## Constraints
# - Do not answer the question itself. Only extract the information and fill in the fields.
# - Be concise and use only the information provided in the user's query.
# """

# mlflow.genai.register_prompt(
#     name = "FAQ-Extraction-Prompt",
#     template = prompt_v1,
#     commit_message = "Initial version of the prompt",
# )

# Loading the prompt 

# prompt_v2 = """
# You are a helpful assistant who answers the provided question concisely and precisely.
# Question: {{ question }} and {{user_name}}
# """

# mlflow.genai.register_prompt(
#     name = "FAQ-Extraction-Prompt",
#     template = prompt_v2,
#     commit_message = "Second version of the prompt",
# )
# prompt = mlflow.genai.load_prompt("prompts:/FAQ-Extraction-Prompt/2")

# print(prompt.format(question= "How is the weather today?"))

#mlflow.exceptions.MlflowException: Missing variables: {'user_name'}. To partially format the prompt, set `allow_partial=True`.
prompt = mlflow.genai.load_prompt("prompts:/FAQ-Extraction-Prompt/2")

print(prompt.format(question= "How is the weather today?", user_name = "Rafi"))

response = client.message.create(
    model=MODEL,
    max_tokens=1024,
    messages=[{"role": "user", "content": response}],
)

print(response.content[0].text)