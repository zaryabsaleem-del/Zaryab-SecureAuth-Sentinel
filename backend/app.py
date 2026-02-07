from flask import Flask, render_template, request, redirect, url_for, session, flash, Response
import os
import sys

# Ensure Python can find our backend modules
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from auth import AuthManager
from security_engine import SecurityEngine
from path_tracker import path_tracker
from logic_analyzer import logic_analyzer  # NEW: Import the Logic Analyzer Engine

app = Flask(__name__, 
            template_folder='../frontend/templates', 
            static_folder='../frontend/static')

app.secret_key = "Zaryab_Super_Secret_Sentinel_Key"

# Initialize our Engines
auth_manager = AuthManager()
security_engine = SecurityEngine()

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        client_ip = request.remote_addr

        if security_engine.is_blocked(client_ip):
            path_tracker.record_path(
                path_id="path_ip_blocked", 
                input_data=f"IP: {client_ip} | Role: {role}", 
                expected_behavior="Reject connection (Security Policy)"
            )
            flash("CRITICAL: Access Denied. Your IP is currently blacklisted.")
            return redirect(url_for('login'))

        if auth_manager.verify_credentials(username, password):
            path_tracker.record_path(
                path_id="path_valid_login", 
                input_data=f"User: {username} | Role: {role}", 
                expected_behavior="Grant Access based on Role"
            )
            
            session['authorized'] = True
            session['role'] = role
            
            if role == 'SQA Engineer':
                return redirect(url_for('sqa_dashboard'))
            else:
                return redirect(url_for('dashboard'))
        
        else:
            path_tracker.record_path(
                path_id="path_invalid_credentials", 
                input_data=f"User: {username} | Attempted Role: {role}", 
                expected_behavior="Deny access & Log failure"
            )
            security_engine.log_attempt(client_ip, success=False)
            flash("Access Denied: Invalid System Credentials.")
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if not session.get('authorized') or session.get('role') != 'SOC Analyst':
        flash("Unauthorized. SOC Analyst access required.")
        return redirect(url_for('login'))
    
    stats = {
        "attempts": len(security_engine.logs) + 1284,
        "blocked": len(security_engine.blocklist),
        "integrity": "OPTIMAL" if not security_engine.blocklist else "THREATS BLOCKED"
    }
    recent_events = security_engine.logs[-10:][::-1]
    return render_template('dashboard.html', events=recent_events, stats=stats)

# --- UPDATED SQA ROUTE ---
@app.route('/sqa')
def sqa_dashboard():
    """SQA White-Box Dashboard with Analysis Data"""
    if not session.get('authorized') or session.get('role') != 'SQA Engineer':
        flash("Unauthorized. SQA Engineer access required.")
        return redirect(url_for('login'))
        
    return render_template(
        'sqa.html', 
        stats=path_tracker.coverage_stats, 
        logs=path_tracker.logic_logs,
        analysis_history=logic_analyzer.analysis_history  # Pass historical data to UI
    )

# --- NEW ROUTE: Trigger Backend Analysis ---
@app.route('/analyze-code', methods=['POST'])
def analyze_code():
    """Endpoint for SQA Analysts to submit code for logic validation"""
    if not session.get('authorized') or session.get('role') != 'SQA Engineer':
        return redirect(url_for('login'))

    code_to_check = request.form.get('code_input')
    if code_to_check:
        logic_analyzer.run_whitebox_analysis(code_to_check)
        flash("SQA Analysis Complete: Logic Report Generated.")
    else:
        flash("Error: No code snippet provided.")

    return redirect(url_for('sqa_dashboard'))

@app.route('/clear-logs')
def clear_logs():
    if not session.get('authorized'):
        return redirect(url_for('login'))
    
    security_engine.logs = []
    security_engine.failed_attempts = {}
    security_engine.blocklist = set()
    path_tracker.coverage_stats = {k: 0 for k in path_tracker.coverage_stats}
    path_tracker.logic_logs = []
    # Clear SQA analysis history as well
    logic_analyzer.analysis_history = []
    
    flash("All Security & SQA Data Purged.")
    
    if session.get('role') == 'SQA Engineer':
        return redirect(url_for('sqa_dashboard'))
    return redirect(url_for('dashboard'))

@app.route('/export-logs')
def export_logs():
    if not session.get('authorized'):
        return redirect(url_for('login'))
    log_content = "--- ZARYAB SECUREAUTH SENTINEL: AUDIT REPORT ---\n"
    for event in security_engine.logs:
        log_content += f"{event['timestamp']} | {event['ip']} | {event['type']} | {event['severity']}\n"
    return Response(log_content, mimetype="text/plain", headers={"Content-disposition": "attachment; filename=zaryab_audit.txt"})

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)