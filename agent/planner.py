import re


def plan(messages):

    user_question = messages[-1]["content"]
    question = user_question.lower().strip()

    # Calculator
    calculator_keywords = [
        "add",
        "sum",
        "plus",
        "subtract",
        "minus",
        "multiply",
        "divide"
    ]

    if any(word in question for word in calculator_keywords):

        numbers = re.findall(r"-?\d+", question)

        if len(numbers) >= 2:
            return {
                "tool": "calculator",
                "arguments": {
                    "a": int(numbers[0]),
                    "b": int(numbers[1])
                }
            }

    # Everything else goes to RAG
    return {
        "tool": "rag",
        "arguments": {
            "query": user_question
        }
    }