from llm.ollama_client import ask_llm


def generate_response(messages, user_question, tool_result=None):

    if tool_result is None:
        return ask_llm(messages)


    # RAG results
    if isinstance(tool_result, list):

        if tool_result and "text" in tool_result[0]:

            context = "\n\n".join(
                item["text"] for item in tool_result
            )

            sources = ", ".join(
                sorted(set(item["document"] for item in tool_result))
            )

            prompt = f"""
Answer using the context below.

Context:
{context}

Question:
{user_question}

Source:
{sources}
"""


        # Web Search results
        elif tool_result and "content" in tool_result[0]:

            context = "\n\n".join(
                item["content"] for item in tool_result
            )

            sources = "\n".join(
                item["url"] for item in tool_result
            )

            prompt = f"""
Answer using the web search results below.

Search Results:
{context}

Question:
{user_question}

Sources:
{sources}
"""


        else:
            prompt = f"""
Answer the question:
{user_question}

Data:
{tool_result}
"""


    else:

        prompt = f"""
User Question:
{user_question}

Tool Result:
{tool_result}

Answer naturally.
"""


    messages.append({
        "role": "user",
        "content": prompt
    })

    answer = ask_llm(messages)


# Add web sources directly
    if (
        isinstance(tool_result, list)
        and tool_result
        and "url" in tool_result[0]
    ):

        sources = "\n".join(
            item["url"] for item in tool_result
        )

        answer += f"\n\nSources:\n{sources}"


    return answer