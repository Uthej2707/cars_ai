memory = {
    "last_query": None,
    "last_results": None
}

def save_context(query, results):
    memory["last_query"] = query
    memory["last_results"] = results

def get_context():
    return memory