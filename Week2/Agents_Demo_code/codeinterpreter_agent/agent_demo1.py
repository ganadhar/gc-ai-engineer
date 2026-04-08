import os
import mimetypes
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.agents import AgentsClient
from azure.ai.agents.models import (
    FilePurpose,
    CodeInterpreterTool,
    MessageRole,
    ListSortOrder
)
from pathlib import Path
# -------------------------------------------------------
# Load environment
# -------------------------------------------------------
load_dotenv()

AGENT_PROJECT_ENDPOINT = os.getenv(
    "AGENT_PROJECT_ENDPOINT",
    "https://azure-foundry-tdai-ausest.services.ai.azure.com/api/projects/tdai-foundry-project-ausest"
)
AGENT_MODEL_DEPLOYMENT = os.getenv("DEPLOYMENT_NAME_GPT_4_mini", "gpt-4o-mini")
print("__file__:", __file__)
print("dirname:", os.path.dirname(__file__))
print("cwd:", os.getcwd())

# Fix CSV path to match actual file location
CSV_PATH = os.path.join(os.path.dirname(__file__), "asx_100_quaterly_results.csv")

print(f" CSV path: {CSV_PATH}")

# -------------------------------------------------------
# Azure Agent Client
# -------------------------------------------------------
agent_client = AgentsClient(
    endpoint=AGENT_PROJECT_ENDPOINT,
    credential=DefaultAzureCredential()
)

# -------------------------------------------------------
# Upload CSV file to the agent
# -------------------------------------------------------

if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"CSV file not found at {CSV_PATH}. Please check the file location.")

with open(CSV_PATH, "r", encoding="utf-8") as f:
    csv_content = f.read()

file_name = os.path.basename(CSV_PATH)

upload_result = agent_client.files.upload_and_poll(
    file=(file_name, csv_content),
    purpose=FilePurpose.AGENTS
)
print("Uploaded file:", upload_result.id)

code_interpreter = CodeInterpreterTool(file_ids=[upload_result.id])

# create agent with code interpreter tool and tools_resources
agent = agent_client.create_agent(
    model="gpt-4o-mini",
    name="data-analysis-agent",
    instructions="You are helpful agent",
    tools=code_interpreter.definitions,
    tool_resources=code_interpreter.resources,
)

# create a thread
thread = agent_client.threads.create()
print(f"Created thread, thread ID: {thread.id}")

# create a message
message = agent_client.messages.create(
    thread_id=thread.id,
    role=MessageRole.USER,
    content="""
You are a helpful data-analysis agent.

Instructions:
1. When a CSV file is uploaded, load it into a DataFrame and infer the schema based on these expected column names:
   name, ASX_Code, sector, industry, revenue, operating_expenses, operating_profit,
   operating_profit_margin, depreciation, interest, profit_before_tax, tax,
   net_profit, EPS, profit_TTM, EPS_TTM.

2. Convert numeric fields that may appear as strings into numeric types.

3. When I ask for charts:
   - Use Python via the code interpreter.
   - Generate clear visualizations using matplotlib or seaborn.
   - Always display the generated figure.
   - For bar charts:
       • Use the numeric column I specify (e.g., operating_profit).
       • Optionally filter the dataset based on any criteria I provide.
       • Use an appropriate label column (e.g., name) on the x-axis.
   - If no filter is specified, create the bar chart using the full dataset.

4. When I ask for tables or rankings:
   - Use DataFrame operations (filter, sort, group).
   - Return a clean, readable table.

5. After completing all tasks:
   - Display charts first,
   - Then tables,
   - Then provide a short written summary.

Now, please analyze the uploaded CSV file and:
1) Create a bar chart for operating_profit in the Financials sector.
2) Generate a table showing the top 10 performing companies by operating_profit.
Display both results.
"""
)
print(f"Created message, message ID: {message.id}")

# create and execute a run
run = agent_client.runs.create_and_process(
    thread_id=thread.id,
    agent_id=agent.id
)
print(f"Run finished with status: {run.status}")

if run.status == "failed":
    # Check if you got "Rate limit is exceeded.", then you want to get more quota
    print(f"Run failed: {run.last_error}")

# delete the original file from the agent to free up space (note: this does not delete your version of the file)
# agent_client.files.delete(upload_result.id)
# print("Deleted file")

# print the messages from the agent
messages = agent_client.messages.list(thread_id=thread.id)

# Display all messages from the agent
print("\n" + "="*80)
print("AGENT OUTPUT")
print("="*80 + "\n")

for msg in messages:
    if msg.get('content'):
        for content_item in msg['content']:
            content_type = content_item.get('type')
            
            if content_type == 'text':
                text_content = content_item.get('text', {})
                if isinstance(text_content, dict):
                    text_value = text_content.get('value', '')
                else:
                    text_value = str(text_content)
                print(text_value)
            
            elif content_type == 'image_file':
                file_id = content_item.get('image_file', {}).get('file_id')
                if file_id:
                    print(f"\n[Chart/Image generated by agent - File ID: {file_id}]\n")


