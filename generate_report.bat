@echo off

REM Install required packages
pip install -r requirements.txt

REM Generate the HTML report
python generate_report.py

REM Open the report in the default browser
start salary_report.html

pause