from tools.registry import TOOLS


def execute(plan):

    tool_name = plan["tool"]

    if tool_name == "none":
        return None

    tool = TOOLS[tool_name]

    arguments = plan["arguments"]

    # Object based tools
    if hasattr(tool, "search"):
        return tool.search(**arguments)

    if hasattr(tool, "retrieve"):
        return tool.retrieve(**arguments)

    # Function based tools
    return tool(**arguments)