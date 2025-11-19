# Pure Fusion Storage-as-Code Self-Service Portal

A full-stack application that provides a self-service developer portal for requesting and managing storage on-demand using the Pure Fusion API.

## Architecture

```
┌─────────────┐         ┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│   React     │────────▶│   FastAPI    │────────▶│ Fusion Mock  │         │   SQLite     │
│   Frontend  │         │   Backend    │         │     API      │         │   Database   │
│  (Port 3000)│◀────────│  (Port 8000) │◀────────│  (Port 8001) │         │              │
└─────────────┘         └──────────────┘         └──────────────┘         └──────────────┘
                               │                                                  ▲
                               │                                                  │
                               └──────────────────────────────────────────────────┘
                                          Logs & Metadata Storage
```

## Project Structure

```
purestorage/
├── frontend/              # React frontend application
│   ├── src/
│   │   ├── components/   # React components (Login, Dashboard, CreateVolume)
│   │   ├── services/     # API service layer
│   │   └── App.js        # Main application component
│   ├── package.json
│   └── .env.example
├── backend/              # FastAPI backend service
│   ├── app/
│   │   ├── models/      # SQLAlchemy models (User, Volume, FusionLog)
│   │   ├── routers/     # API route handlers (auth, volumes)
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── main.py      # FastAPI application
│   │   ├── auth.py      # Authentication utilities
│   │   ├── database.py  # Database configuration
│   │   └── fusion_client.py  # Fusion API client
│   ├── tests/           # Unit tests
│   ├── requirements.txt
│   └── .env.example
├── fusion-mock/         # Mock Pure Fusion API
│   ├── main.py          # Mock API implementation
│   ├── requirements.txt
│   └── test_fusion_mock.py
└── docs/                # Documentation
```

## Features

### Frontend
- User authentication (register/login)
- Volume creation with validation
- Volume list with filtering
- Delete volumes with confirmation
- Error handling and notifications
- Responsive design

### Backend
- JWT-based authentication
- RESTful API endpoints
- SQLite database for metadata
- Fusion API client with retry logic
- Comprehensive logging (API requests, errors, latency)
- OpenAPI/Swagger documentation

### Fusion Mock API
- Volume CRUD operations
- Error scenarios (400, 409, 500)
- Async volume creation (status: creating → ready)
- In-memory state management
- Realistic Fusion API behavior

## Prerequisites

- Python 3.9+
- Node.js 16+
- npm or yarn

## Setup Instructions

### 1. Clone the Repository

```bash
cd C:\Users\SnehaMohankumar\Documents\purestorage
```

### 2. Set Up Backend

```bash
cd backend

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

copy .env.example .env
```

### 3. Set Up Fusion Mock

```bash
cd ..\fusion-mock

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

### 4. Set Up Frontend

```bash
cd ..\frontend

npm install

copy .env.example .env
```

## Running the Application

You need to run three services simultaneously in separate terminals:

### Terminal 1: Fusion Mock API

```bash
cd fusion-mock
venv\Scripts\activate
uvicorn main:app --reload --port 8001
```

The mock API will be available at http://localhost:8001

### Terminal 2: Backend API

```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

The backend API will be available at http://localhost:8000
API documentation: http://localhost:8000/docs

### Terminal 3: Frontend

```bash
cd frontend
npm start
```

The frontend will be available at http://localhost:3000

## Usage

1. Open http://localhost:3000 in your browser
2. Register a new account
3. Login with your credentials
4. Create a new volume by clicking "Create Volume"
5. Fill in the volume details:
   - Name: Unique volume name
   - Size: 10-5000 GB
   - Performance Class: gold, silver, or bronze
   - Protection Policy: hourly_snapshot, daily_snapshot, or none
   - Environment: dev, test, or prod
   - Tags: Optional key-value pairs
6. View your volumes in the dashboard
7. Delete volumes by clicking the "Delete" button

## API Endpoints

### Backend API (Port 8000)

#### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token

#### Volumes
- `GET /api/volumes` - List all volumes for authenticated user
- `POST /api/volumes` - Create a new volume
- `DELETE /api/volumes/{id}` - Delete a volume

### Fusion Mock API (Port 8001)

- `POST /v1/volumes` - Create volume
- `GET /v1/volumes` - List volumes
- `GET /v1/volumes/{id}` - Get volume details
- `DELETE /v1/volumes/{id}` - Delete volume

## Error Scenarios

The Fusion Mock API simulates the following error scenarios:

1. **400 Bad Request**: Invalid volume size or performance class
2. **409 Conflict**: Duplicate volume name
3. **500 Internal Server Error**: Volume name contains "error"

## Testing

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

## Database

The application uses SQLite for local data storage:

- **Users**: Username, email, hashed password
- **Volumes**: Volume metadata, status, placement, user ownership
- **Fusion Logs**: API requests, responses, errors, latency

Database file: `backend/storage_portal.db`

## Logging

All API interactions are logged with:
- Request method and URL
- Request/response bodies
- Status codes
- Error messages
- Latency measurements

Logs are stored in:
- Database: `fusion_logs` table
- File: `backend/app.log`

## Deployment

### Frontend (Vercel)

1. Push code to GitHub
2. Connect repository to Vercel
3. Set build command: `npm run build`
4. Set output directory: `build`
5. Add environment variable: `REACT_APP_API_URL=<your-backend-url>`

### Backend

Deploy to any platform supporting Python (Heroku, AWS, etc.)
Set environment variables from `.env.example`

## Technologies Used

### Frontend
- React 18
- JavaScript ES6+
- CSS3

### Backend
- FastAPI
- SQLAlchemy
- Pydantic
- JWT authentication
- httpx (async HTTP client)

### Mock API
- FastAPI
- In-memory storage

## Security Notes

- Passwords are hashed using bcrypt
- JWT tokens for authentication
- CORS configured for local development
- Change `SECRET_KEY` in production

## Future Enhancements

- Volume status polling and updates
- Advanced filtering and search
- Volume usage metrics
- Multi-user collaboration
- Real Pure Fusion API integration

## License

MIT

## Contact

For questions or support, please open an issue in the repository.
