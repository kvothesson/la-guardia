@echo off
cd /d "%~dp0"
start "" http://127.0.0.1:5521/
python -m http.server 5521 --bind 127.0.0.1
