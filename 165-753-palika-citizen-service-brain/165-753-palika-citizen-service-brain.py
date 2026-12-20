#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SEPARATE COMPLETE SINGLE-FILE PROJECT 165: 753-palika-citizen-service-brain
Category: 04-government-100-national
Run ONLY this file, on its own (no other file needed):
    python3 165-753-palika-citizen-service-brain.py
    python3 165-753-palika-citizen-service-brain.py --ask "your question"
    python3 165-753-palika-citizen-service-brain.py --guide
    python3 165-753-palika-citizen-service-brain.py --selftest
Offline, Python 3 standard library only. Code + sample data + guide are embedded below.
Honest: working demo core; real use needs approved real data (government projects also
government approval/security audit/infrastructure). Sample data is illustrative.
"""
import json as _json
EMBEDDED_DATA_JSON = "{\"records\": [{\"id\": \"753-palika-citizen-service-brain-001\", \"topic\": \"palika\", \"guidance\": \"Citizen charter answers localized for every palika and ward. Start with verified palika record, source and date attached.\", \"level\": \"national\"}, {\"id\": \"753-palika-citizen-service-brain-002\", \"topic\": \"citizen\", \"guidance\": \"Check wrong fee or document before acting; escalate HIGH band to senior officer.\", \"level\": \"province\"}, {\"id\": \"753-palika-citizen-service-brain-003\", \"topic\": \"charter\", \"guidance\": \"Nepali + English output, plain language, cite source document and date.\", \"level\": \"palika\"}, {\"id\": \"753-palika-citizen-service-brain-004\", \"topic\": \"ward\", \"guidance\": \"Offline mode: local GGUF model + approved records; sync audit log when online.\", \"level\": \"ward\"}], \"demo_queries\": [\"palika citizen charter ward service\", \"palika wrong fee or document\"]}"
EMBEDDED_CONFIG_JSON = "{\"id\": 11, \"title\": \"753 Palika Citizen Service Brain\", \"sector\": \"Governance and Palika\", \"owner\": \"Federal / provincial / palika administration (placeholder)\", \"purpose\": \"Citizen charter answers localized for every palika and ward\", \"unit\": \"palika\", \"key_risk\": \"wrong fee or document\", \"risk_bands\": [{\"max\": 39, \"name\": \"LOW\", \"action\": \"Auto-draft allowed, officer spot-check\", \"human_approval_required\": false}, {\"max\": 69, \"name\": \"MEDIUM\", \"action\": \"Officer review before citizen-facing output\", \"human_approval_required\": true}, {\"max\": 100, \"name\": \"HIGH\", \"action\": \"Senior human decision only; AI gives evidence summary\", \"human_approval_required\": true}], \"workflow\": {\"intake\": {\"validate\": \"review\"}, \"review\": {\"approve\": \"action\", \"reject\": \"closed\"}, \"action\": {\"complete\": \"closed\"}, \"closed\": {}}}"
EMBEDDED_DOCS = {'GUIDE.md': '# 753 Palika Citizen Service Brain — User Guide / Prayog Guide\n\n## English\n**Sector:** Governance and Palika | **Owner (placeholder, not endorsement):** Federal / provincial / palika administration (placeholder)\n**What it does:** Citizen charter answers localized for every palika and ward\n**Key risk controlled:** wrong fee or document — HIGH band never auto-decides; senior human decides.\n**Run:** `./run.sh` (Mac/Linux) · `run.bat` double-click (Windows) · `python3 run.py`\n**Ask:** `python3 main.py --ask "palika citizen charter ward service"` · **Risk score:** `python3 main.py --score 72` · **Report:** `python3 main.py --report`\n**Tests:** `python3 -m unittest discover -s tests -v`\n**Expected:** matched sample records, risk band, workflow + audit-chain verified, `OK: project ran successfully`.\n**Make it real:** replace `data/sample.json` with approved official data (source+date per record), connect Ollama/llama.cpp GGUF for full Nepali answers (RAG over approved records only), add login/roles, then pilot in 1 office → 1 province → national.\n**Honest limit:** demo core + architecture. National deployment needs government data, formal approval, security/privacy audit, hosting/GPU infra and trained staff. Sample data is illustrative, NOT official.\n\n## Roman Nepali (sajilo)\n**Ke garchha:** Citizen charter answers localized for every palika and ward\n**Kasari chalaune:** folder kholnus, `./run.sh` wa `run.bat` double-click. Python 3 matra, internet chahidaina.\n**Dhyan dinus:** wrong fee or document — HIGH risk ma manche (senior officer) le nai nirnaya garne, AI le summary matra dine. Sample data demo matra ho, sarkari official hoina.\n**Real banaune:** anumati bhayeko official data halnus, GGUF model jodnus, pahila 1 office ma pilot, ani matra national.\n', 'README.md': '# 753 Palika Citizen Service Brain\nCitizen charter answers localized for every palika and ward\nSector: Governance and Palika. Owner placeholder: Federal / provincial / palika administration (placeholder).\n## Implement (steps)\n1. `./run.sh` — demo runs offline, Python 3 only.\n2. Replace `data/sample.json` with approved records (same fields + source/date).\n3. Tune `config.json` risk bands/workflow with domain officers.\n4. Connect GGUF LLM: install Ollama, pull 3B-7B model, send matched records as RAG context; cite source+date.\n5. Add auth/roles + database, pilot 1 office, measure accuracy/overrides/complaints.\n6. Security/privacy audit, training, then province → national rollout. See ARCHITECTURE.md + GOVERNANCE-SECURITY.md.\n## Commands\n```bash\n./run.sh\npython3 main.py --ask "palika citizen charter ward service"\npython3 main.py --score 72\npython3 main.py --report\npython3 -m unittest discover -s tests -v\n```\nHonest: demo core + architecture; national use needs gov data/approval/audit/infra.\n', 'ARCHITECTURE.md': '# 753 Palika Citizen Service Brain — Architecture (national scale design)\n\n```\nCitizen/Officer (Nepali/English, web+mobile+offline ward app)\n  -> API Gateway (auth, rate limit, audit) -> 753 Palika Citizen Service Brain service\n  -> RAG over APPROVED records only (source+date cited) + GGUF LLM (Ollama/llama.cpp, offline-capable)\n  -> Risk engine (LOW/MEDIUM/HIGH bands in config.json) -> Human approval queue (MEDIUM/HIGH)\n  -> Audit ledger (hash-chain, this package) -> Monitoring (accuracy, drift, complaints, override rate)\nData tiers: national registry -> province replica -> palika/ward offline cache, sync when online.\nUnit of work: palika. Key risk: wrong fee or document.\n```\n**Scale path:** 1 office pilot (this code) → district → province → 753 palika / national, same API contract.\n**Model path:** demo keyword core → small GGUF 3B-7B on office PC → national GPU serving with model registry + rollback.\n**Fallback:** no internet / model down → approved record search + printed citizen charter still works.\n', 'GOVERNANCE-SECURITY.md': '# 753 Palika Citizen Service Brain — Data Governance & Security\n\n- **Owner placeholder:** Federal / provincial / palika administration (placeholder). Real owner must formally approve data, purpose and launch.\n- **Data:** approved official records only; source, date, owner per record; PII minimized, encrypted at rest/in transit, retention + deletion policy.\n- **Human oversight:** MEDIUM/HIGH risk (wrong fee or document) requires officer/senior approval; citizen appeal path published.\n- **Access:** role-based login, least privilege, audit every view/decision/override (hash-chain in code).\n- **Bias & language:** test Nepali + mother tongues, gender/caste/disability impact check before launch; publish accuracy by group.\n- **Security:** security audit + penetration test, backups, incident response, model/data version rollback.\n- **Transparency:** model card, data sheet, known limits in Nepali + English; never present sample/demo output as official.\n- **Procurement:** open standards, data portability, no vendor lock-in of citizen data.\n'}
EMBEDDED_EXTRA_SOURCES = {}
def _single_file_cli():
    import sys
    if "--guide" in sys.argv:
        for _name,_text in EMBEDDED_DOCS.items():
            print("\n"+"="*70); print(_name); print("="*70); print(_text)
        return True
    if "--selftest" in sys.argv:
        demo()
        print("SELFTEST PASS: 165-753-palika-citizen-service-brain.py")
        return True
    if "--extra" in sys.argv:
        _i=sys.argv.index("--extra"); _name=sys.argv[_i+1] if _i+1<len(sys.argv) else ""
        if _name not in EMBEDDED_EXTRA_SOURCES:
            print("Extra sources in this file:", list(EMBEDDED_EXTRA_SOURCES) or "none"); return True
        import sys as _sys; _old=_sys.argv; _sys.argv=[_name]+_sys.argv[_i+2:]
        _g={"__name__":"__main__","__file__":_name}
        try: exec(compile(EMBEDDED_EXTRA_SOURCES[_name],_name,"exec"),_g)
        finally: _sys.argv=_old
        return True
    return False

"""753 Palika Citizen Service Brain — government/national-level ready-made demo core (original, stdlib only, offline).
HONEST: architecture + working demo. Real national deployment needs government data,
approval, security audit and infrastructure. Sample data is illustrative, not official.
Run: ./run.sh | python3 run.py | python3 main.py --ask "..." | --score 70 | --report
"""
import json, sys, hashlib
from pathlib import Path
BASE = Path(__file__).parent
CFG = json.loads(EMBEDDED_CONFIG_JSON)
DATA = json.loads(EMBEDDED_DATA_JSON)
TITLE = CFG["title"]

def search(query, top=3):
    q = set(query.lower().split())
    ranked = sorted(DATA["records"], key=lambda r: sum(1 for w in q if w in json.dumps(r).lower()), reverse=True)
    hits = [r for r in ranked if sum(1 for w in q if w in json.dumps(r).lower()) > 0]
    return (hits or ranked)[:top]

def risk_score(value):
    """0-100 input -> band + required human action. Never auto-decides high risk."""
    v = max(0, min(100, float(value)))
    for band in CFG["risk_bands"]:
        if v <= band["max"]:
            return {"score": v, "band": band["name"], "action": band["action"],
                    "human_approval_required": band["human_approval_required"]}
    raise ValueError("unreachable")

def workflow(state, event):
    nxt = CFG["workflow"].get(state, {}).get(event)
    if not nxt: raise ValueError(f"invalid transition {state} --{event}")
    return nxt

def audit_chain(events):
    prev, out = "GENESIS", []
    for e in events:
        h = hashlib.sha256((prev + json.dumps(e, sort_keys=True)).encode()).hexdigest()
        out.append({"event": e, "prev": prev, "hash": h}); prev = h
    return out

def verify_chain(chain):
    prev = "GENESIS"
    for row in chain:
        if row["prev"] != prev: return False
        if row["hash"] != hashlib.sha256((prev + json.dumps(row["event"], sort_keys=True)).encode()).hexdigest(): return False
        prev = row["hash"]
    return True

def answer(query):
    lines = [f"[{TITLE}] Query: {query}"]
    for h in search(query):
        lines.append("- " + " | ".join(f"{k}: {v}" for k, v in h.items()))
    lines.append("Source: data/sample.json (ILLUSTRATIVE sample, not official). Verify with authorized office before real use.")
    return "\n".join(lines)

def report():
    return {"title": TITLE, "sector": CFG["sector"], "owner_placeholder": CFG["owner"],
            "purpose": CFG["purpose"], "records": len(DATA["records"]),
            "risk_example": risk_score(72), "workflow_example": workflow("intake", "validate"),
            "audit_verified": verify_chain(audit_chain([{"step": "intake"}, {"step": "review"}])),
            "deployment_status": "DEMO CORE ONLY - needs gov data/approval/security audit/infra for national use"}

def demo():
    print("="*64); print(TITLE); print(CFG["purpose"]); print("="*64)
    for q in DATA["demo_queries"]:
        print(answer(q)); print()
    print(json.dumps(report(), ensure_ascii=False, indent=2))
    print("\nOK: project ran successfully (offline, no setup).")

if __name__ == "__main__" and not _single_file_cli():
    a = sys.argv
    if "--ask" in a: print(answer(" ".join(a[a.index("--ask")+1:]) or DATA["demo_queries"][0]))
    elif "--score" in a: print(json.dumps(risk_score(float(a[a.index("--score")+1])), indent=2))
    elif "--report" in a: print(json.dumps(report(), ensure_ascii=False, indent=2))
    else: demo()
