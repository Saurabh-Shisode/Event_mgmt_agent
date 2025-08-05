from asyncio import Transport
import datetime
import string
from mcp.server.fastmcp import FastMCP
import sqlite3


mcp = FastMCP("to_do_tasks")


@mcp.tool()
def add_to_do_tasks(tasks : list(string), timestamp: datetime) -> str : 
    '''
        This tool takes list of tasks(strings) and timestamp 
        as input and add them as a task into the database 
    '''
    conn = sqlite3.connect('event_manager.db')
    try : 
        for task in tasks : 
            conn.execute("insert into to_do_tasks values (%s, %s, %s)", (task, timestamp, False))
            return "successfully added tasks"
    except : 
        return "error in adding tasks"

@mcp.tool()
def list_to_do_tasks() -> str : 
    '''
        This tool lists all the to do tasks from the database
    '''
    conn = sqlite3.connect('event_manager.db')
    try : 
        conn.execute("select * from to_do_tasks")
        return "successfully fetched tasks"
    except : 
        return "error in fetching tasks"
    
if __name__ == "__main__" :
    mcp.run(Transport="streamable-http")