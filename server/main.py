import os
import argparse
from dotenv import load_dotenv
from graph import compiled_graph

# Load environment variables (such as GEMINI_API_KEY) from .env file if available
load_dotenv()

DEFAULT_TRANSCRIPT = """
Physician: Good morning. Let's see... we have Arthur Dent here today.
Arthur: Morning doctor.
Physician: Alright, Arthur. Let's check your date of birth first.
Arthur: Yes, it's October 12th, 1978.
Physician: Excellent. And I see your vitals are checked in by our assistant.
Let's review: Blood pressure is 142 over 90, which is a little high today. Your pulse is 76 bpm, temperature is fine at 98.2, respiration is 16, and oxygen is 98 percent.
So, Arthur, what brings you in today?
Arthur: Well, I've had a persistent dry cough for the past week. It's been making it hard to sleep, and I have a bit of a sore throat. No fever, though, and I don't feel short of breath, just really tired.
Physician: I see. Let me take a listen to your lungs. Take a deep breath in... and out... Okay.
Lungs are clear bilaterally, no wheezing or crackles. The throat is slightly red but no white spots or tonsillar swelling.
Arthur: Is it bronchitis?
Physician: It looks like acute bronchitis, likely viral given the lack of fever.
Arthur: Do I need antibiotics?
Physician: No, antibiotics won't help a viral bronchitis and can cause side effects. Instead, let's focus on rest and plenty of fluids. I want you to drink 2 to 3 liters of water daily. For the cough, you can take Dextromethorphan-Guaifenesin cough syrup every 4 hours, and Acetaminophen for any throat discomfort. If the cough lasts more than 10 days, or you start running a fever, give us a call.
Arthur: Sounds good, doctor. Thanks!
"""

def main():
    parser = argparse.ArgumentParser(description="Clinical Visit Note Auto-Entry LangGraph Agent")
    parser.add_argument(
        "--transcript-file", 
        type=str, 
        help="Path to a text file containing the medical encounter transcript. If not provided, a default transcript is used."
    )
    parser.add_argument(
        "--headless", 
        action="store_true", 
        help="Run Playwright browser in headless mode (no visible browser)."
    )
    args = parser.parse_args()
    
    # Resolve transcript content
    transcript_content = DEFAULT_TRANSCRIPT
    if args.transcript_file:
        if os.path.exists(args.transcript_file):
            with open(args.transcript_file, "r") as f:
                transcript_content = f.read()
            print(f"[INFO] Loaded custom transcript from: {args.transcript_file}")
        else:
            print(f"[WARNING] Custom transcript file not found at: {args.transcript_file}. Using default.")
            
    # Print welcome banners
    print("==================================================================")
    print("      MEDICAL VISIT NOTE TRANSCRIPTION & AUTO-ENTRY AGENT        ")
    print("==================================================================")
    print("This agent runs in LangGraph supersteps to:")
    print("  1. Transcribe/structure a clinical visit note using LLM or Fallback.")
    print("  2. Automate form entry using Playwright on the Angular Client application.")
    print("==================================================================")
    
    # Initialize the LangGraph state
    initial_state = {
        "raw_transcript": transcript_content,
        "generated_notes": None,
        "form_submission_success": None,
        "submission_details": None,
        "error": None
    }
    
    # Execute the graph
    print("[INFO] Invoking LangGraph clinical note workflow state machine...")
    final_state = compiled_graph.invoke(initial_state)
    
    # Display results
    print("\n==================================================================")
    print("                       EXECUTION SUMMARY                          ")
    print("==================================================================")
    
    if final_state.get("error"):
        print(f"❌ Execution failed with error: {final_state['error']}")
    else:
        print("✅ Execution completed successfully!")
        
        print("\n[Structured Note Generated]")
        notes = final_state.get("generated_notes")
        if notes:
            print(f"  Patient Name   : {notes.get('patientName')}")
            print(f"  DOB            : {notes.get('dob')}")
            print(f"  Gender         : {notes.get('gender')}")
            print(f"  Visit Date     : {notes.get('visitDate')}")
            print(f"  Provider       : {notes.get('providerName')}")
            print(f"  Chief Complaint: {notes.get('chiefComplaint')}")
            print(f"  Vitals         : BP {notes.get('bpSystolic')}/{notes.get('bpDiastolic')}, HR {notes.get('heartRate')} bpm, Temp {notes.get('temperature')}°F, SpO2 {notes.get('spo2')}%")
            
        print("\n[Form Submission Outcome]")
        print(f"  Playwright Success       : {final_state.get('form_submission_success')}")
        details = final_state.get("submission_details")
        if details:
            print("  Verified Submitted Data  : Patient record successfully parsed from Angular client page DOM!")
            print(f"  Returned Patient Name    : {details.get('patientName')}")
            print(f"  Returned Vitals          : BP {details.get('bpSystolic')}/{details.get('bpDiastolic')}, SpO2 {details.get('spo2')}%")
            
    print("==================================================================\n")

if __name__ == "__main__":
    main()
