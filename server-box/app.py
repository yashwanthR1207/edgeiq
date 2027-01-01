"""
Flask web application for Server Box — enterprise server hardware,
configuration, colocation, and infrastructure services.
"""

import json
import os
import re
import uuid
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, abort

from data.catalog import (
    CPU_FAMILIES,
    DEPLOYMENT_OPTIONS,
    FORM_FACTORS,
    GLOSSARY,
    HOSTING_TIERS,
    SERVERS,
    WARRANTY_OPTIONS,
    WORKLOAD_FILTERS,
    filter_servers,
    get_featured_servers,
    get_server_by_slug,
    serialize_server_card,
)
from data.content import (
    COMPANY_PROCESS,
    CONTACT_CHANNELS,
    CUSTOMER_PROOF,
    DOCS_LIBRARY,
    FAQS,
    INFRA_HUBS,
    SAMPLE_RMAS,
    SOLUTIONS,
    WARRANTY_TIERS,
)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)

# In-memory sample storage for submitted quotes/inquiries during local run
SUBMISSIONS = []

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.context_processor
def inject_globals():
    return {
        "brand_name": "Server Box",
        "current_year": datetime.now().year,
        "glossary_json": GLOSSARY,
        "sample_notice": "Sample catalog data, specs, pricing, and stories for demonstration.",
    }


# ---------------------------------------------------------------------------
# HTML Page Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    featured = get_featured_servers()
    return render_template(
        "index.html",
        active_nav="home",
        featured_servers=featured,
        all_servers_count=len(SERVERS),
        solutions_preview=SOLUTIONS[:4],
        customer_proof=CUSTOMER_PROOF,
        hosting_tiers=HOSTING_TIERS,
    )


@app.route("/catalog")
def catalog():
    q = request.args.get("q", "")
    workload = request.args.get("workload", "all")
    form_factor = request.args.get("form_factor", "all")
    cpu_family = request.args.get("cpu_family", "all")
    pricing_mode = request.args.get("pricing", "all")
    stock_only = request.args.get("in_stock", "0") == "1"
    sort_by = request.args.get("sort", "recommended")
    try:
        min_ram = int(request.args.get("min_ram", "0"))
    except ValueError:
        min_ram = 0

    filtered = filter_servers(
        query=q,
        workload=workload,
        form_factor=form_factor,
        cpu_family=cpu_family,
        pricing_mode=pricing_mode,
        stock_only=stock_only,
        min_ram=min_ram,
        sort_by=sort_by,
    )

    return render_template(
        "catalog.html",
        active_nav="catalog",
        servers=filtered,
        all_servers_json=[serialize_server_card(s) for s in SERVERS],
        workload_filters=WORKLOAD_FILTERS,
        form_factors=FORM_FACTORS,
        cpu_families=CPU_FAMILIES,
        initial_filters={
            "q": q,
            "workload": workload,
            "form_factor": form_factor,
            "cpu_family": cpu_family,
            "pricing": pricing_mode,
            "in_stock": stock_only,
            "min_ram": min_ram,
            "sort": sort_by,
        },
    )


@app.route("/servers/<slug>")
def product_detail(slug):
    server = get_server_by_slug(slug)
    if not server:
        abort(404)

    related = [
        s for s in SERVERS
        if s["slug"] != server["slug"]
        and (s["primary_workload"] == server["primary_workload"] or s["form_factor"] == server["form_factor"])
    ]
    if len(related) < 3:
        for s in SERVERS:
            if s["slug"] != server["slug"] and s not in related:
                related.append(s)
            if len(related) >= 3:
                break
    related = related[:3]

    return render_template(
        "product_detail.html",
        active_nav="catalog",
        server=server,
        server_json=server,
        warranty_options=WARRANTY_OPTIONS,
        deployment_options=DEPLOYMENT_OPTIONS,
        related_servers=related,
        glossary=GLOSSARY,
    )


@app.route("/compare")
def compare():
    raw_ids = request.args.get("ids", "")
    preselected = [x.strip() for x in raw_ids.split(",") if x.strip() in {s["slug"] for s in SERVERS}][:4]
    return render_template(
        "compare.html",
        active_nav="catalog",
        all_servers_json=[serialize_server_card(s) for s in SERVERS],
        preselected_ids=preselected,
    )


@app.route("/solutions")
def solutions():
    return render_template(
        "solutions.html",
        active_nav="solutions",
        solutions=SOLUTIONS,
        servers_by_slug={s["slug"]: s for s in SERVERS},
        hosting_tiers=HOSTING_TIERS,
        glossary=GLOSSARY,
    )


@app.route("/support")
def support():
    return render_template(
        "support.html",
        active_nav="support",
        docs=DOCS_LIBRARY,
        warranty_tiers=WARRANTY_TIERS,
        faqs=FAQS,
        channels=CONTACT_CHANNELS,
        sample_serials=list(SAMPLE_RMAS.keys()),
    )


@app.route("/company")
def company():
    return render_template(
        "company.html",
        active_nav="company",
        process_steps=COMPANY_PROCESS,
        hubs=INFRA_HUBS,
        customer_proof=CUSTOMER_PROOF,
    )


@app.route("/contact")
def contact():
    intent = request.args.get("intent", "quote")
    if intent not in {"quote", "sales", "colocation", "support"}:
        intent = "quote"
    prefill_server = request.args.get("server", "")
    prefill_note = request.args.get("note", "")
    selected_server = get_server_by_slug(prefill_server) if prefill_server else None
    return render_template(
        "contact.html",
        active_nav="contact",
        intent=intent,
        selected_server=selected_server,
        prefill_note=prefill_note,
        channels=CONTACT_CHANNELS,
        all_servers=SERVERS,
    )


@app.route("/quote")
def quote_bag():
    return render_template(
        "quote.html",
        active_nav="quote",
        warranty_options=WARRANTY_OPTIONS,
        deployment_options=DEPLOYMENT_OPTIONS,
    )


@app.errorhandler(404)
def not_found(_err):
    return render_template("404.html", active_nav=""), 404


# ---------------------------------------------------------------------------
# JSON API Endpoints
# ---------------------------------------------------------------------------

@app.route("/api/servers")
def api_servers():
    q = request.args.get("q", "")
    workload = request.args.get("workload", "all")
    form_factor = request.args.get("form_factor", "all")
    cpu_family = request.args.get("cpu_family", "all")
    pricing_mode = request.args.get("pricing", "all")
    stock_only = request.args.get("in_stock", "0") == "1"
    sort_by = request.args.get("sort", "recommended")
    try:
        min_ram = int(request.args.get("min_ram", "0"))
    except ValueError:
        min_ram = 0

    filtered = filter_servers(
        query=q,
        workload=workload,
        form_factor=form_factor,
        cpu_family=cpu_family,
        pricing_mode=pricing_mode,
        stock_only=stock_only,
        min_ram=min_ram,
        sort_by=sort_by,
    )
    return jsonify({
        "count": len(filtered),
        "servers": [serialize_server_card(s) for s in filtered],
        "sample_data": True,
    })


@app.route("/api/servers/<slug>")
def api_server_detail(slug):
    server = get_server_by_slug(slug)
    if not server:
        return jsonify({"error": "Server not found"}), 404
    return jsonify(server)


@app.route("/api/rma")
def api_rma_lookup():
    serial = (request.args.get("serial") or "").strip().upper()
    if not serial:
        return jsonify({"found": False, "error": "Please enter a serial number."}), 400
    record = SAMPLE_RMAS.get(serial)
    if not record:
        return jsonify({
            "found": False,
            "serial": serial,
            "error": f"No sample record found for '{serial}'. Try SB-R240-001, SB-S424-042, SB-G420-019, or SB-T100-088.",
        }), 404
    return jsonify({"found": True, "record": record, "sample_data": True})


@app.route("/api/inquiries", methods=["POST"])
def api_submit_inquiry():
    payload = request.get_json(silent=True) or {}
    errors = {}

    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    company_name = (payload.get("company") or "").strip()
    intent = (payload.get("intent") or "quote").strip()
    message = (payload.get("message") or "").strip()
    phone = (payload.get("phone") or "").strip()
    quantity = payload.get("quantity", 1)
    timeline = (payload.get("timeline") or "Within 30 days").strip()
    order_mode = (payload.get("order_mode") or "formal_quote").strip()
    items = payload.get("items") or []
    consent = bool(payload.get("consent", False))

    if len(name) < 2:
        errors["name"] = "Please enter your full name."
    if not email or not EMAIL_RE.match(email):
        errors["email"] = "Please enter a valid work email address."
    if len(company_name) < 2:
        errors["company"] = "Please enter your company or organization name."
    if intent == "support" and len(message) < 10:
        errors["message"] = "Please describe the issue (at least 10 characters)."
    if order_mode == "quote_cart" and not items:
        errors["items"] = "Your quote list is empty. Add at least one server configuration."
    if not consent:
        errors["consent"] = "Please confirm you want Server Box to respond to this sample request."

    try:
        qty_int = max(1, min(250, int(quantity)))
    except (ValueError, TypeError):
        qty_int = 1

    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    prefix_map = {
        "quote": "SBQ",
        "sales": "SBS",
        "colocation": "SBC",
        "support": "SBT",
        "purchase_order": "SBPO",
    }
    prefix = prefix_map.get(order_mode if order_mode == "purchase_order" else intent, "SBQ")
    ref_code = f"{prefix}-{datetime.now().year}-{uuid.uuid4().hex[:6].upper()}"

    record = {
        "reference": ref_code,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "intent": intent,
        "order_mode": order_mode,
        "name": name,
        "email": email,
        "company": company_name,
        "phone": phone,
        "quantity": qty_int,
        "timeline": timeline,
        "server_slug": payload.get("server_slug") or "",
        "config_summary": payload.get("config_summary") or "",
        "items": items,
        "message": message,
        "sample_submission": True,
    }
    SUBMISSIONS.append(record)

    response_sla = (
        "Under 2 hours for critical hardware issues (sample SLA)"
        if intent == "support"
        else "Within 1 business day with written pricing and lead times"
    )
    return jsonify({
        "ok": True,
        "reference": ref_code,
        "message": "Sample request received — no payment was charged and no external email was sent.",
        "expected_response": response_sla,
        "summary": {
            "name": name,
            "company": company_name,
            "email": email,
            "intent": intent,
            "order_mode": order_mode,
            "item_count": len(items) if items else qty_int,
            "timeline": timeline,
        },
    })


@app.route("/api/docs/<slug>")
def api_doc(slug):
    for doc in DOCS_LIBRARY:
        if doc["slug"] == slug:
            return jsonify(doc)
    return jsonify({"error": "Document not found"}), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5001"))
    app.run(debug=True, port=port)
