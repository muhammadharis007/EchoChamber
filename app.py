import os
import json
from flask import Flask, jsonify, render_template, request, url_for
from dotenv import load_dotenv
from simulation import SimulationOrchestrator

load_dotenv() # Load env vars

app = Flask(__name__)

# Load Configuration
with open('config.json', 'r') as f:
    CONFIG_DATA = json.load(f)

# Helper to get API keys from .env
API_KEYS = {
    "agent_1": os.getenv("API_KEY_1"),
    "agent_2": os.getenv("API_KEY_2"),
    "agent_3": os.getenv("API_KEY_3"),
    # Map more as needed
}

# Initialize the Brain
orchestrator = SimulationOrchestrator(CONFIG_DATA, API_KEYS)
simulation_active = False

@app.route('/')
def index():
    names = [a['name'] for a in CONFIG_DATA['agents']]
    return render_template('index.html', 
                           participant_names=", ".join(names), 
                           group_icon=CONFIG_DATA['group_icon'],
                           scenarios=CONFIG_DATA['scenarios'])
@app.route('/start_simulation', methods=['POST'])
def start():
    global simulation_active
    scenario = request.json.get('scenario')
    
    # Get initial prompt from config based on scenario
    start_msg = CONFIG_DATA['scenarios'].get(scenario, "Start talking.")
    orchestrator.start(start_msg)
    
    simulation_active = True
    return jsonify({"sender": "System", "text": start_msg, "pfp": url_for('static', filename='img/group_icon.png')})

@app.route('/get_next_message')
def next_msg():
    if not simulation_active:
        return jsonify({"status": "paused"}), 204
    
    try:
        response = orchestrator.process_turn()
        # Add static path to pfp
        response['pfp'] = url_for('static', filename=response['pfp'])
        return jsonify(response)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/stop_simulation', methods=['POST'])
def stop():
    global simulation_active
    simulation_active = False
    return jsonify({"status": "stopped"})

if __name__ == '__main__':
    app.run(debug=True)