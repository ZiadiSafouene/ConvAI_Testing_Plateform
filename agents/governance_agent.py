from langchain.agents import create_agent 
from dotenv import load_dotenv
load_dotenv()

import os
os.environ["OPENROUTER_API_KEY"] = os.getenv("OPENROUTER_API_KEY")



agent = create_agent(
    model="openrouter:tencent/hy3-preview:free",
    tools=[],
    system_prompt= "You are an ai governance expert .",
)

result = agent.invoke({"messages":[{"role" : "user", "content": ""}]})
print(result["messages"][-1].content_blocks)


