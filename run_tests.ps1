# PowerShell script to run tests with coverage
# Usage: .\run_tests.ps1

Write-Host "Running University Search Agent Test Suite..." -ForegroundColor Cyan

# Activate virtual environment if not already active
if (Test-Path ".\venv\Scripts\Activate.ps1") {
    # . .\venv\Scripts\Activate.ps1
    # We assume environment is active or pytest is in path
}

# Run pytest
# -v: verbose
# --tb=short: shorter traceback format
python -m pytest tests/ -v --tb=short

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ All tests passed!" -ForegroundColor Green
} else {
    Write-Host "`n❌ Some tests failed." -ForegroundColor Red
    exit 1
}
