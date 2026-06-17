import json
import os
from datetime import datetime
from config import RESULTS_FILE, CANDIDATES

# Path for our raw audit trail text log file
TXT_LOG_FILE = os.path.join(os.path.dirname(__file__), "election_results.txt")

def initialize_results():
    """Initializes the summary JSON database if it doesn't exist."""
    if not os.path.exists(RESULTS_FILE):
        initial_data = {candidate: 0 for candidate in CANDIDATES.values()}
        with open(RESULTS_FILE, "w") as f:
            json.dump(initial_data, f, indent=4)

def log_vote_to_txt(voter_id, candidate_name):
    """Appends an immutable raw audit record to the election_results.txt file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"Time: {timestamp} | Voter ID (NIN): {voter_id} | Choice: {candidate_name}\n"
    
    with open(TXT_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry)

def cast_vote(voter_id, candidate_name):
    """Updates both the central tally ledger and the raw text audit log file."""
    try:
        # 1. Update the JSON summary counts file
        with open(RESULTS_FILE, "r") as f:
            data = json.load(f)
        
        data[candidate_name] += 1
        
        with open(RESULTS_FILE, "w") as f:
            json.dump(data, f, indent=4)
        
        # 2. Append the structured history record directly into the text file
        log_vote_to_txt(voter_id, candidate_name)
        
        return True
    except Exception as e:
        print(f"Database error: {e}")
        return False

def get_results():
    if not os.path.exists(RESULTS_FILE):
        return {}
    with open(RESULTS_FILE, "r") as f:
        return json.load(f)