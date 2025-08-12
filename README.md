# FMMS (Facility Management and Maintenance System)

A modern web application built with Vue.js frontend and Django backend for managing facility maintenance and operations.

## Project Structure

```
├── backend/               # Django backend
│   ├── env/              # Python virtual environment
│   ├── fmms/             # Django project
│   │   ├── manage.py     # Django management script
│   │   └── fmms/         # Django settings module
│   └── src/              # Source code directory
│
├── frontend/             # Vue.js frontend
│   ├── src/              # Vue source files
│   │   ├── assets/       # Static assets
│   │   ├── components/   # Vue components
│   │   └── App.vue       # Root component
│   ├── public/           # Public static files
│   └── package.json      # NPM dependencies
│
└── run.bat               # Script to run both servers
```

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn package manager

## Setup Instructions

### Backend Setup

1. Activate the virtual environment:
   ```bash
   cd backend
   env\Scripts\activate  # Windows
   source env/bin/activate  # Unix/MacOS
   ```

2. Install Python dependencies:
   ```bash
   cd fmms
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

### Frontend Setup

1. Install Node.js dependencies:
   ```bash
   cd frontend
   npm install
   ```

## Running the Application

### Option 1: Using run.bat (Recommended)

Simply run the `run.bat` script from the project root:
```bash
.\run.bat
```
This will start both frontend and backend servers in separate windows.

### Option 2: Manual Start

1. Start the Django backend server:
   ```bash
   cd backend
   env\Scripts\activate
   cd fmms
   python manage.py runserver
   ```

2. Start the Vue.js development server:
   ```bash
   cd frontend
   npm run dev
   ```

## Access the Application

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000

## Development

- Frontend code can be modified in the `frontend/src` directory
- Backend code is in the `backend/fmms` directory
- API endpoints documentation will be available at http://localhost:8000/api/docs/

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details