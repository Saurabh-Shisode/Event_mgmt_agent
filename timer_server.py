from asyncio import Transport
import datetime
from mcp.server.fastmcp import FastMCP



mcp = FastMCP("timestamp")


@mcp.tool()
def timestamp() -> datetime.datetime.now() : 
    '''
        This tool returns current datetime 
    '''
    return datetime.datetime.now()

    
if __name__ == "__main__" :
    mcp.run(Transport="streamable-http")