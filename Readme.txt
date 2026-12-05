-----------------------------------------------------------------------------------------------------------
Dt: 21/11/2026
-----------------------------------------------------------------------------------------------------------
Starting the application:
1) python -c "import sys; print(sys.executable)"
2) Test-Path ".\.venv\Scripts\python.exe"
3) & ".\.venv\Scripts\Activate.ps1"
4) python -m uvicorn Main:app --host 0.0.0.0 --port 8081 --reload
5) python -m uvicorn Main:app --host 0.0.0.0 -port8082 --reload

Steps to run the test files:
1) python .\Test_files\test_repository.py

To activate env: .\.venv\Scripts\Activate.ps1
To run fast api : uvicorn Main.py:app --host 0.0.0.0 --port 8081 --reload