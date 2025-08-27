@echo off
pip show segno > nul || pip install -r requirments.txt
venv\Scripts\activate & python "source\QRCode Script.py"
exit