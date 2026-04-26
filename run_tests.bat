@echo off
REM University Login Page - Test Runner Script for Windows
REM This script helps run Selenium tests with various options

setlocal enabledelayedexpansion

REM Colors
set "GREEN=[92m"
set "RED=[91m"
set "YELLOW=[93m"
set "BLUE=[94m"
set "NC=[0m"

REM Functions
:check_python
python --version >nul 2>&1
if errorlevel 1 (
    echo %RED%Error: Python is not installed%NC%
    exit /b 1
)
echo %GREEN%^^ Python is installed%NC%
goto :eof

:check_npm
npm --version >nul 2>&1
if errorlevel 1 (
    echo %RED%Error: npm is not installed%NC%
    exit /b 1
)
echo %GREEN%^^ npm is installed%NC%
goto :eof

:install_dependencies
echo %BLUE%=== Installing Python Dependencies ===%NC%
pip install -r requirements.txt
echo %GREEN%^^ Python dependencies installed%NC%
goto :eof

:run_tests
echo %BLUE%=== Running Tests ===%NC%
pytest tests/test_login.py -v --html=tests/reports/report.html --self-contained-html
goto :eof

:run_tests_fast
echo %BLUE%=== Running Tests (Fast Mode) ===%NC%
pytest tests/test_login.py -v --tb=short
goto :eof

:main
setlocal
set "command=%1"
if "!command!"=="" set "command=help"

echo %BLUE%=== University Login Page - Selenium Test Runner ===%NC%
echo.

call :check_python
call :check_npm

if "!command!"=="install" (
    call :install_dependencies
) else if "!command!"=="setup" (
    call :install_dependencies
) else if "!command!"=="test" (
    call :install_dependencies
    echo %BLUE%=== Starting Development Server ===%NC%
    start npm run dev
    timeout /t 3 /nobreak
    call :run_tests
) else if "!command!"=="test:fast" (
    call :run_tests_fast
) else if "!command!"=="help" (
    echo Usage: run_tests.bat [command]
    echo.
    echo Commands:
    echo   install       - Install Python dependencies
    echo   setup         - Install dependencies
    echo   test          - Install deps and run all tests
    echo   test:fast     - Run tests without verbose output
    echo   help          - Show this help message
    echo.
) else (
    echo Unknown command: !command!
    echo Use 'run_tests.bat help' for usage information
    exit /b 1
)

endlocal
goto :eof

call :main %*
