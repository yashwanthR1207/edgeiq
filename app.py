import os
import re
import uuid
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, send_from_directory

from serverbox_data import (
    DEPLOYMENT_OPTIONS,
    FAQS,
    MODELS,
    SAMPLE_WARRANTY_RECORDS,
    SOLUTIONS,
    WARRANTY_OPTIONS,
)

# Define explicit paths for templates and static files (local & Vercel compatible)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
STATIC_DIR = os.path.join(BASE_DIR, 'static')
PUBLIC_DIR = os.path.join(BASE_DIR, 'public')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)

# In-memory log of demo quote/sales requests during local runtime
QUOTE_SUBMISSIONS = []
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# Static & public asset routes
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(STATIC_DIR, filename)

@app.route('/api/static/<path:filename>')
def serve_api_static(filename):
    return send_from_directory(STATIC_DIR, filename)

@app.route('/public/<path:filename>')
def serve_public(filename):
    return send_from_directory(PUBLIC_DIR, filename)

@app.route('/api/public/<path:filename>')
def serve_api_public(filename):
    return send_from_directory(PUBLIC_DIR, filename)

@app.route('/images/<path:filename>')
def serve_images(filename):
    return send_from_directory(os.path.join(STATIC_DIR, 'images'), filename)


# JSON API endpoints for Server Box interactive controls
@app.route('/api/models')
def api_models():
    return jsonify({
        "models": MODELS,
        "deployment_options": DEPLOYMENT_OPTIONS,
        "warranty_options": WARRANTY_OPTIONS,
        "sample_data": True,
    })

@app.route('/api/warranty')
def api_warranty():
    serial = (request.args.get("serial") or "").strip().upper()
    if not serial:
        return jsonify({"found": False, "error": "Enter a serial number such as SB-S2-001."}), 400
    record = SAMPLE_WARRANTY_RECORDS.get(serial)
    if not record:
        return jsonify({
            "found": False,
            "error": f"No sample record found for '{serial}'. Try SB-S2-001, SB-S4-042, SB-G4-019, or SB-T1-088.",
        }), 404
    return jsonify({"found": True, "record": record, "sample_data": True})

@app.route('/api/quote', methods=['POST'])
def api_quote():
    payload = request.get_json(silent=True) or {}
    errors = {}

    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    company = (payload.get("company") or "").strip()
    intent = (payload.get("intent") or "quote").strip()
    notes = (payload.get("notes") or "").strip()
    config_text = (payload.get("config_text") or "").strip()
    consent = bool(payload.get("consent", False))

    if len(name) < 2:
        errors["name"] = "Please enter your full name."
    if not email or not EMAIL_RE.match(email):
        errors["email"] = "Please enter a valid work email address."
    if len(company) < 2:
        errors["company"] = "Please enter your company or team name."
    if not consent:
        errors["consent"] = "Please confirm this is a sample request (no payment charged)."

    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    prefix = "SBS" if intent == "sales" else "SBQ"
    ref = f"{prefix}-{datetime.now().year}-{uuid.uuid4().hex[:6].upper()}"
    QUOTE_SUBMISSIONS.append({
        "reference": ref,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "name": name,
        "email": email,
        "company": company,
        "intent": intent,
        "config_text": config_text,
        "notes": notes,
        "sample": True,
    })

    return jsonify({
        "ok": True,
        "reference": ref,
        "message": "Sample request logged locally — no card was charged and no external email was sent.",
        "summary": {
            "name": name,
            "company": company,
            "email": email,
            "intent": "Talk to Sales" if intent == "sales" else "Hardware Quote",
            "expected_response": "Within 1 business day (illustrative sample SLA)",
        },
    })


# Main Server Box Launch Page (catch-all preserves clean URLs locally & on Vercel)
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    return render_template(
        'index.html',
        models=MODELS,
        deployment_options=DEPLOYMENT_OPTIONS,
        warranty_options=WARRANTY_OPTIONS,
        solutions=SOLUTIONS,
        faqs=FAQS,
        sample_serials=list(SAMPLE_WARRANTY_RECORDS.keys()),
        current_year=datetime.now().year,
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '8080'))
    app.run(debug=True, port=port)
