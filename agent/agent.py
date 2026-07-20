from agent.planner import plan
from agent.executor import execute
from agent.responder import generate_response
from tools.registry import TOOLS
from logger import logger


class Agent:

    def __init__(self):
        self.messages = []

    def run(self, user_question):

        self.messages.append({
            "role": "user",
            "content": user_question
        })

        plan_result = plan(self.messages)

        logger.info(f"Plan: {plan_result}")

        tool_result = execute(plan_result)


        # RAG fallback to Web Search
        if plan_result["tool"] == "rag":

            if tool_result is None:

                logger.info("No relevant document found.")
                logger.info("Switching to Web Search...")

                web_tool = TOOLS["web_search"]

                tool_result = web_tool.search(
                    user_question
                )


        answer = generate_response(
            messages=self.messages,
            user_question=user_question,
            tool_result=tool_result
        )


        self.messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer