from dotenv import load_dotenv

load_dotenv()
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_mcp_adapters.prompts import load_mcp_prompt
import asyncio
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langgraph.prebuilt import tools_condition, ToolNode

from typing import List
from typing_extensions import TypedDict
from typing import Annotated

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import AnyMessage, add_messages


client = MultiServerMCPClient(
    {
        "to_do_tasks": {
            "url": "http://localhost:8000/mcp",
            "transport": "streamable_http",
        },
        "timestamp": {
            "url": "http://localhost:8000/mcp",
            "transport": "streamable_http",
        }
    }
)


async def create_graph() :
    main_llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", api_key="GOOGLE_API_KEY")

    # to_do_task_tool = load_mcp_tools(to_do_tasks_session)
    # timestamp_tool = load_mcp_tools(timestamp_session)
    tools = await client.get_tools()

    # llm_with_tools = main_llm.bind_tools(tools)

    # system_prompt = await load_mcp_prompt(to_do_tasks_session, "system_prompt")

    system_prompt = await client.get_prompt(server_name="math", prompt_name="system_prompt")
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_prompt[0].content),
        MessagesPlaceholder("messages")
    ])

    supervisor_llm = prompt_template | main_llm

    

    class State(TypedDict):
        messages: Annotated[List[AnyMessage], add_messages]

    
    def supervisor_llm_node(state: State) -> State:
        response = supervisor_llm.invoke()
        if response.content == "to_do_add" or response.content == "list_do_add":
            return "to_do_llm"
        else : 
            return "notes_llm"

    
    def to_do_tasks_llm_node(state: State) -> State:
        
        to_do_llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", api_key="GOOGLE_API_KEY")

        to_do_llm.bind_tools()

        prompt 

        return state


    graph_builder = StateGraph(State)

    graph_builder.add_edge(START, "supervisor_llm")
    graph_builder.add_node("supervisor_llm", supervisor_llm_node)
    graph_builder.add_node("to_do_llm", to_do_tasks_llm_node)
    graph_builder.add_node("to_do_llm", ToolNode(tools=tools))

    graph_builder.add_conditional_edges("supervisor_llm", supervisor_llm_node)
    graph_builder.add_edge("to_do_llm", "supervisor_llm")

    # graph_builder.add_node("tool_node", ToolNode(tools=tools))
   
    graph_builder.add_conditional_edges("chat_node", tools_condition, {"tools": "tool_node", "__end__": END})
    graph_builder.add_edge("tool_node", "chat_node")
    

    graph = graph_builder.compile(checkpointer=MemorySaver())
    return graph
