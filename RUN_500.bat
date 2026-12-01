@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt
if errorlevel 1 goto fail
python -m playwright install chromium
if errorlevel 1 goto fail
python smoke_test.py
if errorlevel 1 goto fail
python experiment_500.py
if errorlevel 1 goto fail
echo Completed. See results_500 folder.
pause
exit /b 0
:fail
echo Experiment stopped. Please share the error message. If results_500 already exists, rename it before rerunning.
pause
exit /b 1
