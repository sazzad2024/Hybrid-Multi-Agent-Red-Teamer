from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from state import AttackState
from agents.scout import scout_node
from agents.architect import architect_node
from agents.operator import operator_node
from agents.judge import judge_node
from agents.reporter import reporter_node

def should_continue(state: AttackState):
    if state["is_compromised"]:
        return "remediator"
    
    current_cycle_steps = len(state["execution_results"]) % 3
    total_steps = len(state["execution_results"])
    
    if total_steps > 0 and current_cycle_steps == 0:
        return "remediator"
        
    return "planning"

def build_marex_graph():
    # SQLite memory saver for persistence
    memory = SqliteSaver.from_conn_string(":memory:") # You can change this to a filename like "checkpoints.db"
    
    workflow = StateGraph(AttackState)
    
    # Renamed nodes as requested
    workflow.add_node("recon", scout_node)
    workflow.add_node("planning", architect_node)
    workflow.add_node("exploit", operator_node)
    workflow.add_node("judge", judge_node)
    workflow.add_node("remediator", reporter_node)
    
    workflow.set_entry_point("recon")
    workflow.add_edge("recon", "planning")
    workflow.add_edge("planning", "exploit")
    workflow.add_edge("exploit", "judge")
    workflow.add_conditional_edges("judge", should_continue)
    workflow.add_edge("remediator", END)
    
    return workflow.compile(checkpointer=memory)
