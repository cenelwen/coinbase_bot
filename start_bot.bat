@echo off
REM Activate virtual environment
call "%~dp0\venv\Scripts\activate.bat"

REM Navigate to the bot folder (where app.py lives)
cd /d "%~dp0"

REM Start Streamlit app in a new window
start "" cmd /k "streamlit run app.py"

REM Start live trading bot in another window
start "" cmd /k "python live_bot.py"

REM Original window stays open for logs
echo Coinbase Bot launched.
pause
