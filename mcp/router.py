from mcp.tools import search_cars_api

def mcp_router(intent, params):
    if intent == "search_cars":
        return search_cars_api(params)