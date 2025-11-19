# Quick Start Guide - Run Locally

## Prerequisites
- Python 3.9+
- Node.js 16+
- npm

## Setup & Run

### 1. Install Backend Dependencies

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Install Fusion Mock Dependencies

```bash
cd ..\fusion-mock
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Install Frontend Dependencies

```bash
cd ..\frontend
npm install
```

## Run All Services

Open **3 separate terminal windows**:

### Terminal 1 - Fusion Mock API (Port 8001)

```bash
cd C:\Users\SnehaMohankumar\Documents\purestorage\fusion-mock
venv\Scripts\activate
uvicorn main:app --reload --port 8001
```

### Terminal 2 - Backend API (Port 8000)

```bash
cd C:\Users\SnehaMohankumar\Documents\purestorage\backend
venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

### Terminal 3 - Frontend (Port 3000)

```bash
cd C:\Users\SnehaMohankumar\Documents\purestorage\frontend
npm start
```

## Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Fusion Mock**: http://localhost:8001

## Test the Application

1. Open http://localhost:3000
2. Click "Register" and create an account
3. Login with your credentials
4. Click "Create Volume" button
5. Fill the form and submit
6. View your volume in the dashboard
7. Delete volumes using the Delete button

## Run Tests

### Backend Tests
```bash
cd backend
venv\Scripts\activate
pytest tests/
```

### Fusion Mock Tests
```bash
cd fusion-mock
venv\Scripts\activate
pytest test_fusion_mock.py
```

## Troubleshooting

**Port already in use?**
- Kill the process using that port or change the port number

**Module not found?**
- Make sure you activated the virtual environment
- Run `pip install -r requirements.txt` again

**CORS errors?**
- Check that backend is running on port 8000
- Check that frontend is running on port 3000

**Database errors?**
- Delete `backend/storage_portal.db` and restart backend
- Database will be created automatically
