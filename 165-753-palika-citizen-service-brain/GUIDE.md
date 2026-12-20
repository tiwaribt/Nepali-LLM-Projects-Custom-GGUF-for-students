# 753 Palika Citizen Service Brain — User Guide / Prayog Guide

## English
**Sector:** Governance and Palika | **Owner (placeholder, not endorsement):** Federal / provincial / palika administration (placeholder)
**What it does:** Citizen charter answers localized for every palika and ward
**Key risk controlled:** wrong fee or document — HIGH band never auto-decides; senior human decides.
**Run:** `./run.sh` (Mac/Linux) · `run.bat` double-click (Windows) · `python3 run.py`
**Ask:** `python3 main.py --ask "palika citizen charter ward service"` · **Risk score:** `python3 main.py --score 72` · **Report:** `python3 main.py --report`
**Tests:** `python3 -m unittest discover -s tests -v`
**Expected:** matched sample records, risk band, workflow + audit-chain verified, `OK: project ran successfully`.
**Make it real:** replace `data/sample.json` with approved official data (source+date per record), connect Ollama/llama.cpp GGUF for full Nepali answers (RAG over approved records only), add login/roles, then pilot in 1 office → 1 province → national.
**Honest limit:** demo core + architecture. National deployment needs government data, formal approval, security/privacy audit, hosting/GPU infra and trained staff. Sample data is illustrative, NOT official.

## Roman Nepali (sajilo)
**Ke garchha:** Citizen charter answers localized for every palika and ward
**Kasari chalaune:** folder kholnus, `./run.sh` wa `run.bat` double-click. Python 3 matra, internet chahidaina.
**Dhyan dinus:** wrong fee or document — HIGH risk ma manche (senior officer) le nai nirnaya garne, AI le summary matra dine. Sample data demo matra ho, sarkari official hoina.
**Real banaune:** anumati bhayeko official data halnus, GGUF model jodnus, pahila 1 office ma pilot, ani matra national.
