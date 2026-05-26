from langgraph.graph import StateGraph, START, END
from schema import MedicalVisitState
from generator import generate_medical_note
from automator import enter_medical_notes

def generate_notes_node(state: MedicalVisitState) -> dict:
    """Superstep Node 1: Generates structured clinical notes from the transcript input (or procedurally)."""
    print("\n==================================================================")
    print(" [SUPERSTEP 1] Generating Structured Medical Notes ")
    print("==================================================================")
    
    transcript = state.get("raw_transcript")
    notes = generate_medical_note(transcript)
    
    return {
        "generated_notes": notes,
        "error": None
    }


def auto_enter_notes_node(state: MedicalVisitState) -> dict:
    """Superstep Node 2: Launches Playwright, navigates to the client site, and populates the form."""
    print("\n==================================================================")
    print(" [SUPERSTEP 2] Automating Form Entry via Playwright ")
    print("==================================================================")
    
    notes = state.get("generated_notes")
    if not notes:
        return {
            "form_submission_success": False,
            "error": "Failed to proceed: No structured clinical notes were found in the graph state."
        }
    
    # Run Playwright. We can customize the target URL here if needed.
    # Headed is set to True to let the user see the visual browser typing in real-time!
    playwright_result = enter_medical_notes(
        form_data=notes, 
        url="http://localhost:4200", 
        headed=True
    )
    
    return {
        "form_submission_success": playwright_result["success"],
        "submission_details": playwright_result["submitted_data"],
        "error": playwright_result["error"]
    }


# Initialize our LangGraph StateGraph builder with our custom TypedDict schema
workflow = StateGraph(MedicalVisitState)

# Add our two clinical automation nodes
workflow.add_node("generate_notes", generate_notes_node)
workflow.add_node("auto_enter_notes", auto_enter_notes_node)

# Set the linear execution sequence: START -> Generation -> Playwright -> END
workflow.add_edge(START, "generate_notes")
workflow.add_edge("generate_notes", "auto_enter_notes")
workflow.add_edge("auto_enter_notes", END)

# Compile the workflow
compiled_graph = workflow.compile()
print("[INFO] LangGraph clinical note auto-entry workflow successfully compiled.")
