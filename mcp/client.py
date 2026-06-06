from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["mathserver.py"],
                "transport":"stdio",
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"http",
            }
        }
    )

    import os 
    os.environ["GRQO_API_KEY"]=os.getenv("groq_api_key")
    tools=await client.get_tools()
    model=ChatGroq(model="llama-3.3-70b-versatile")

    agent=create_react_agent(
        model,tools
    )

    math_response=await agent.ainvoke({"messages":[{"role":"user","content":"Use the add tool to calculate (3+5)X12 only."}]})
    print("math response",math_response['messages'][-1].content)
    weather_response=await agent.ainvoke({"messages":[{"role":"user","content":"what is weather in california?"}]})
    print("weather response",weather_response['messages'][-1].content)

asyncio.run(main())