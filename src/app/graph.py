from langgraph.graph import StateGraph, END
from src.app.state import AgentState
from src.agents.planner import PlannerAgent
from src.agents.coder import CoderAgent
from src.tools.file_system import read_file, write_file, list_files

def create_graph():
    """
    Creates the LangGraph graph.
    """
    planner_agent = PlannerAgent()
    coder_agent = CoderAgent(tools=[read_file, write_file, list_files])

    def planner_node(state: AgentState):
        plan = planner_agent(state['request'])
        return {"plan": plan, "current_step": 0}

    def coder_node(state: AgentState):
        step_result = coder_agent(state['plan'], state['current_step'])
        # For now, we'll just print the result of each step.
        # In the future, we can update the state with the result.
        print(f"Step {state['current_step']}: {state['plan'][state['current_step']]}")
        print(f"Result: {step_result}")
        return {"current_step": state['current_step'] + 1}

    def should_continue(state: AgentState):
        if state['current_step'] >= len(state['plan']):
            return "end"
        else:
            return "continue"

    workflow = StateGraph(AgentState)

    workflow.add_node("planner", planner_node)
    workflow.add_node("coder", coder_node)

    workflow.set_entry_point("planner")

    workflow.add_edge("planner", "coder")
    workflow.add_conditional_edges(
        "coder",
        should_continue,
        {
            "continue": "coder",
            "end": END,
        },
    )

    return workflow.compile()
