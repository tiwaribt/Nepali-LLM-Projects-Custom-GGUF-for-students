# 753 Palika Citizen Service Brain
Citizen charter answers localized for every palika and ward
Sector: Governance and Palika. Owner placeholder: Federal / provincial / palika administration (placeholder).
## Implement (steps)
1. `./run.sh` — demo runs offline, Python 3 only.
2. Replace `data/sample.json` with approved records (same fields + source/date).
3. Tune `config.json` risk bands/workflow with domain officers.
4. Connect GGUF LLM: install Ollama, pull 3B-7B model, send matched records as RAG context; cite source+date.
5. Add auth/roles + database, pilot 1 office, measure accuracy/overrides/complaints.
6. Security/privacy audit, training, then province → national rollout. See ARCHITECTURE.md + GOVERNANCE-SECURITY.md.
## Commands
```bash
./run.sh
python3 main.py --ask "palika citizen charter ward service"
python3 main.py --score 72
python3 main.py --report
python3 -m unittest discover -s tests -v
```
Honest: demo core + architecture; national use needs gov data/approval/audit/infra.
