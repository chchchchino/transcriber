import json
import time
from typing import Dict, Any
from playwright.sync_api import sync_playwright

def enter_medical_notes(
    form_data: Dict[str, Any], 
    url: str = "http://localhost:4200", 
    headed: bool = True
) -> Dict[str, Any]:
    """Automates Chromium using Playwright to fill out and submit the medical visit note form."""
    print(f"[INFO] Initializing Playwright automation. Target URL: {url}")
    print(f"[INFO] Mode: {'Headed (visual demo)' if headed else 'Headless (background)'}")
    
    result = {
        "success": False,
        "submitted_data": None,
        "error": None
    }
    
    try:
        with sync_playwright() as p:
            # Launch chromium. In headed mode, we add a slight slow-mo (100ms) 
            # to make the agent's typing and clicking visible to the human eye!
            browser = p.chromium.launch(
                headless=not headed,
                slow_mo=150 if headed else 0
            )
            
            context = browser.new_context(
                viewport={"width": 1280, "height": 850}
            )
            page = context.new_page()
            
            # Navigate to the Angular client app
            print(f"[INFO] Navigating browser to {url}...")
            page.goto(url)
            
            # Wait for the first field to ensure page loads completely
            page.wait_for_selector("#patientName", timeout=10000)
            print("[INFO] Clinical note entry form loaded successfully. Starting data input...")
            
            # --- 1. Patient Demographics ---
            print(f"  > Typing Patient Name: '{form_data['patientName']}'")
            page.fill("#patientName", form_data["patientName"])
            
            print(f"  > Inputting DOB: '{form_data['dob']}'")
            page.fill("#dob", form_data["dob"])
            
            print(f"  > Selecting Gender: '{form_data['gender']}'")
            page.select_option("#gender", label=form_data["gender"])
            
            # --- 2. Visit Details ---
            print(f"  > Inputting Visit Date: '{form_data['visitDate']}'")
            page.fill("#visitDate", form_data["visitDate"])
            
            print(f"  > Typing Provider Name: '{form_data['providerName']}'")
            page.fill("#providerName", form_data["providerName"])
            
            # --- 3. Vitals ---
            print("  > Entering patient vital signs...")
            page.fill("#bpSystolic", str(form_data["bpSystolic"]))
            page.fill("#bpDiastolic", str(form_data["bpDiastolic"]))
            page.fill("#heartRate", str(form_data["heartRate"]))
            page.fill("#temperature", str(form_data["temperature"]))
            page.fill("#respiratoryRate", str(form_data["respiratoryRate"]))
            page.fill("#spo2", str(form_data["spo2"]))
            
            # --- 4. Clinical SOAP Notes ---
            print(f"  > Typing Chief Complaint: '{form_data['chiefComplaint']}'")
            page.fill("#chiefComplaint", form_data["chiefComplaint"])
            
            print("  > Filling Subjective (S) narrative...")
            page.fill("#subjective", form_data["subjective"])
            
            print("  > Filling Objective (O) narrative...")
            page.fill("#objective", form_data["objective"])
            
            print("  > Filling Assessment (A) diagnosis...")
            page.fill("#assessment", form_data["assessment"])
            
            print("  > Filling Treatment Plan (P)...")
            page.fill("#plan", form_data["plan"])
            
            # Pause briefly for visual presentation
            if headed:
                print("[INFO] Data input complete. Pausing 1 second before submission...")
                time.sleep(1)
                
            # Click Submit
            print("[INFO] Clicking 'Submit Patient Record' button...")
            page.click("#submitBtn")
            
            # Wait for success alert to verify form logic accepted inputs
            print("[INFO] Waiting for success response alert from Angular client...")
            page.wait_for_selector("#successAlert", timeout=5000)
            
            # Extract submitted JSON payload from the DOM display card
            page.wait_for_selector("#submittedJson", timeout=5000)
            json_text = page.locator("#submittedJson").text_content()
            
            if json_text:
                submitted_json = json.loads(json_text)
                print("[SUCCESS] Form submitted and verified successfully by Playwright client!")
                
                # Keep browser open an extra couple seconds in headed mode for visual appreciation
                if headed:
                    print("[INFO] Pausing 2 seconds for visual verification...")
                    time.sleep(5)
                    
                result["success"] = True
                result["submitted_data"] = submitted_json
            else:
                result["error"] = "Submitted JSON element was empty."
                
            browser.close()
            
    except Exception as e:
        error_msg = f"Playwright automation failed: {e}"
        print(f"[ERROR] {error_msg}")
        result["error"] = error_msg
        
    return result


if __name__ == "__main__":
    # Standalone test of Playwright script targeting local Angular server
    # Uses a dummy note
    mock_note = {
        "patientName": "Jane Doe",
        "dob": "1988-11-05",
        "gender": "Female",
        "visitDate": "2026-05-26",
        "providerName": "Dr. Gregory House",
        "bpSystolic": 118,
        "bpDiastolic": 76,
        "heartRate": 72,
        "temperature": 98.6,
        "respiratoryRate": 16,
        "spo2": 99,
        "chiefComplaint": "Routine Wellness Exam",
        "subjective": "Subjective test text",
        "objective": "Objective test text",
        "assessment": "Assessment test text",
        "plan": "Plan test text"
    }
    
    print("Testing Playwright Automator against active server...")
    res = enter_medical_notes(mock_note, url="http://localhost:4200", headed=False)
    print("Test Result:", res)
