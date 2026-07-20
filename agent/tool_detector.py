def needs_tool(user_query):

    user_query = user_query.lower()

    calculator_keywords = [
        "add", "sum", "plus",
        "subtract", "minus",
        "multiply", "divide"
    ]

    if any(word in user_query for word in calculator_keywords):
        return True

    # For now, every other question goes to RAG.
    return True