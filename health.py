import json
import datetime

system_state = {
    "engineer": "Hamza",
    "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "status": "ONLINE and FEATURE1",
    "directive": "Rest required. Ready for Day 1."
}

print(json.dumps(system_state, indent=2))
