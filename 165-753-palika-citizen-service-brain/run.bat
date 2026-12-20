@echo off
cd /d %~dp0
py "165-753-palika-citizen-service-brain.py" %* || python "165-753-palika-citizen-service-brain.py" %*
