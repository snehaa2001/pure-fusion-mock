# Pure Fusion Storage Portal - Architecture

## System Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                        User Browser                                  │
└────────────────────────────┬─────────────────────────────────────────┘
                             │
                             │ HTTP/HTTPS
                             │
┌────────────────────────────▼─────────────────────────────────────────┐
│                     React Frontend (Port 3000)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  Login Page  │  │  Dashboard   │  │CreateVolume  │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────┐      │
│  │              API Service (services/api.js)               │      │
│  │  - Authentication, Volume CRUD, Error Handling           │      │
│  └──────────────────────────────────────────────────────────┘      │
└────────────────────────────┬─────────────────────────────────────────┘
                             │
                             │ REST API (JWT Bearer Token)
                             │
┌────────────────────────────▼─────────────────────────────────────────┐
│                   FastAPI Backend (Port 8000)                        │
│  ┌──────────────────────────────────────────────────────────┐      │
│  │                      API Routes                          │      │
│  │  /api/auth/*  │  /api/volumes/*                          │      │
│  └──────────────────────────────────────────────────────────┘      │
│                             │                                        │
│  ┌──────────────┐  ┌───────▼────────┐  ┌──────────────┐           │
│  │ Auth Module  │  │ Volume Handler │  │Fusion Client │           │
│  │  - JWT       │  │ - Validation   │  │  - HTTP      │           │
│  │  - Bcrypt    │  │ - Business     │  │  - Retry     │           │
│  └──────────────┘  │    Logic       │  │  - Logging   │           │
│                    └───────┬────────┘  └──────┬───────┘           │
│                            │                   │                    │
│                            │                   │                    │
│  ┌─────────────────────────▼───────────────────▼──────────┐        │
│  │              SQLAlchemy ORM Layer                       │        │
│  │  Models: User, Volume, FusionLog                        │        │
│  └─────────────────────────┬─────────────────────────────┘        │
└────────────────────────────┼─────────────────────────────────────────┘
                             │                   │
          ┌──────────────────┘                   └────────────────┐
          │                                                        │
          │ SQL                                          HTTP      │
          │                                                        │
┌─────────▼──────────┐                            ┌───────────────▼─────────┐
│  SQLite Database   │                            │ Fusion Mock API (8001)  │
│  ┌──────────────┐  │                            │  ┌──────────────────┐   │
│  │ users        │  │                            │  │ In-Memory State  │   │
│  │ volumes      │  │                            │  │ ┌──────────────┐ │   │
│  │ fusion_logs  │  │                            │  │ │  Volumes {}  │ │   │
│  └──────────────┘  │                            │  │ └──────────────┘ │   │
│                    │                            │  └──────────────────┘   │
│  Stores:           │                            │                         │
│  - User accounts   │                            │  Endpoints:             │
│  - Volume metadata │                            │  POST   /v1/volumes     │
│  - API logs        │                            │  GET    /v1/volumes     │
│  - Timestamps      │                            │  DELETE /v1/volumes/:id │
│  - Relationships   │                            │                         │
└────────────────────┘                            │  Error Scenarios:       │
                                                  │  - 400 Bad Request      │
                                                  │  - 409 Conflict         │
                                                  │  - 500 Server Error     │
                                                  │                         │
                                                  │  Async Operations:      │
                                                  │  - Status: creating     │
                                                  │  - After 5s → ready     │
                                                  └─────────────────────────┘
```

## Component Responsibilities

### Frontend (React)

**Purpose**: User interface for storage management

**Components**:
- `Login.js` - Authentication UI (register/login)
- `Dashboard.js` - Volume list and management
- `CreateVolume.js` - Volume creation form
- `api.js` - Backend API client

**Responsibilities**:
- User authentication flow
- Form validation
- API communication
- Error handling and display
- State management

### Backend (FastAPI)

**Purpose**: Business logic and API gateway

**Modules**:
- `routers/auth.py` - Authentication endpoints
- `routers/volumes.py` - Volume management endpoints
- `fusion_client.py` - Fusion API client
- `models/` - Database models
- `schemas/` - Request/response validation

**Responsibilities**:
- JWT authentication
- Request validation
- Business logic
- Database operations
- Fusion API communication
- Comprehensive logging
- Error handling

### Fusion Mock API

**Purpose**: Simulate Pure Fusion API behavior

**Features**:
- In-memory volume storage
- Error scenario simulation
- Async volume creation
- RESTful endpoints

**Responsibilities**:
- Accept volume operations
- Validate requests
- Return realistic responses
- Simulate failures
- Track volume state

### Database (SQLite)

**Purpose**: Persistent storage

**Tables**:
- `users` - User accounts
- `volumes` - Volume metadata
- `fusion_logs` - API interaction logs

**Responsibilities**:
- Store user credentials
- Track volume ownership
- Log all Fusion API calls
- Maintain audit trail

## Data Flow

### Volume Creation Flow

```
1. User fills form → Frontend validation
2. Frontend → POST /api/volumes (JWT token)
3. Backend validates token → extracts user
4. Backend validates request → checks duplicates
5. Backend → POST /v1/volumes (Fusion Mock)
6. Fusion Mock validates → creates volume (status: creating)
7. Fusion Mock → Returns volume ID + status
8. Backend saves to database → links to user
9. Backend logs request (latency, status, response)
10. Backend → Returns volume to frontend
11. Frontend displays success → refreshes list
12. (5s later) Fusion Mock updates status → ready
```

### Authentication Flow

```
1. User enters credentials → Frontend
2. Frontend → POST /api/auth/login
3. Backend verifies password (bcrypt)
4. Backend generates JWT token (HS256)
5. Backend → Returns token
6. Frontend stores token (localStorage)
7. Frontend includes token in all requests (Bearer)
8. Backend validates token on each request
```

## Security Architecture

### Authentication
- JWT tokens with configurable expiration
- Bcrypt password hashing
- Bearer token authentication

### Authorization
- User-specific volume access
- Token validation on protected routes
- Session management

### Data Protection
- HTTPS in production
- Environment-based configuration
- Secrets stored in .env files

## Scalability Considerations

### Current Implementation
- Single SQLite database
- In-memory mock API
- Synchronous request handling

### Future Enhancements
- PostgreSQL for production
- Redis for session storage
- Message queue for async operations
- Load balancer for multiple backend instances
- Real Pure Fusion API integration

## Monitoring & Logging

### What is Logged
- All Fusion API requests/responses
- Authentication attempts
- Volume lifecycle events
- Errors and exceptions
- API latency measurements

### Where Logs are Stored
- Database: `fusion_logs` table
- File: `app.log`
- Console: Real-time output

### Log Fields
- Timestamp
- Request method & URL
- Request/response bodies
- Status codes
- Error messages
- Latency (milliseconds)

## Error Handling

### Frontend
- Form validation errors
- API error display
- Network error handling
- Session expiration handling

### Backend
- Input validation (Pydantic)
- Database error handling
- Fusion API error propagation
- HTTP status codes

### Fusion Mock
- 400: Validation errors
- 409: Duplicate names
- 500: Simulated failures

## API Documentation

### Automatic Documentation
- OpenAPI/Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Endpoints Documented
- Request/response schemas
- Authentication requirements
- Error responses
- Example requests
