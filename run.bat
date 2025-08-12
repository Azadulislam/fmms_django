@echo off
echo Starting Frontend and Backend servers...

start cmd /k "cd frontend && npm run dev"
start cmd /k "cd backend && env\Scripts\activate && cd fmms && python manage.py runserver"

echo Servers are starting in separate windows...
echo Frontend will be available at http://localhost:5173
echo Backend will be available at http://localhost:8000