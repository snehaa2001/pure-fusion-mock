Pure Fusion “Storage-as-Code Self-Service Portal”
Problem Statement
Organizations using Pure Storage often rely on manual ticketing processes for developers to request storage for new environments, CI/CD pipelines, and Kubernetes apps. This leads to delays, inconsistent configurations, and operational friction.
Pure Fusion provides a unified Storage-as-Code API, enabling programmatic provisioning of volumes, policies, and placements.
Your task is to build a minimal self-service developer portal that allows an application team to request storage on-demand, using the Pure Fusion API behind the scenes.
Goal of the Test
Build an end-to-end working prototype consisting of:
A simple UI where a developer can:
Authenticate
Request a storage volume with predefined parameters
View the status of created volumes
Delete a volume
A backend service that:
Authenticates with Pure Fusion
Calls Fusion APIs to create and delete volumes
Stores metadata locally (SQLite/PostgreSQL)
Provides REST endpoints to the UI
A mocked Pure Fusion API layer
Because the developer will not have access to a real Pure Fusion tenant
Must create a Fusion API mock that behaves like the real Fusion endpoints
The mock must support happy path + 3–4 error scenarios
Core Functional Requirements
## 1. Authentication
Minimal login for the UI (e.g., JWT, session cookie, or OAuth mock)
Backend must store user identity for volume ownership
## 2. Create Volume
User should be able to input:
Parameter
Type
Description
name
string
Volume display name
size_gb
int
Volume size in GB (10–5,000)
performance_class
dropdown
e.g.: "gold", "silver", "bronze"
protection_policy
dropdown
daily snapshot, hourly snapshot, none
environment
dropdown
dev, test, prod
tags
key/value list
metadata labels

Backend must call (mocked) Fusion API endpoint:
POST /v1/volumes
And return:
Volume ID
Status ("creating", "ready", "error")
Placement decision (mock this field; Fusion normally returns it)
## 3. List Volumes
UI should show:
Name
Size
Status
Performance class
Protection policy
Created by
Created at
Delete button
Backend endpoint:
GET /api/volumes
## 4. Delete Volume
User clicks delete → backend calls Fusion mock:
DELETE /v1/volumes/{id}
Backend updates local DB to reflect deletion state.
## 5. Fusion API Mock
The developer must build a local mock server (Node/Python/Go/Java) that:
Accepts volume create/delete calls
Maintains internal in-memory state
Simulates:
200 OK
400 validation errors
409 conflict (e.g., duplicate names)
Long-running operations (return status: creating then update after 5 sec)
500 internal error scenario
This tests error handling and resilience.
## 6. Local Data Store
SQLite or PostgreSQL
Store:
volume metadata
user info
logs of Fusion interactions
## 7. Logging
Backend must log:
API requests/responses (Fusion mock + UI)
Errors
Latency
Volume lifecycle events
## 8. Minimal but clean UI
The UI must be:
Clean, simple, functional
React, Vue, Svelte, or even plain HTML
Should not rely heavily on UI libraries (this is an engineering test)
Technical Requirements
Backend
Choose any of the following:
Python (FastAPI / Flask)
Node.js (Express / NestJS)
Go (Gin / Echo)
Java (Spring Boot)
Must include:
Clean folder structure
Config-driven environment variables
API spec (Swagger/OpenAPI or Postman collection)
Unit tests for:
Volume creation logic
Fusion mock error handling
Frontend
Any stack is allowed:
React (preferred)
Vue
Svelte
Basic HTML/ES6 if they prefer simplicity
Database
SQLite (preferred for simplicity)
PostgreSQL (optional)
Fusion Mock API
May run as separate local microservice or embedded module
Must simulate realistic Pure Fusion behavior
Architecture Diagram (Required)
Developer must include a diagram showing:
UI → Backend API → Fusion Mock → Local DB
                     ↑
                 Event logs
Evaluation Criteria
Architecture & Code Quality (40%)
Clean modular backend
API design quality
Good naming, structure, documentation
Separation of concerns (UI/Backend/Mock/Data Store)
Pure Fusion Integration Logic (25%)
Correct modeling of:
Volume creation workflow
Volume states
Error handling
Storage “classes” and policies
UI & Developer Experience (15%)
Simple but clean UX
Easy to use list → create → delete flows
Error Handling & Robustness (10%)
Retry logic
Handling Fusion mock failures
Graceful user-facing errors
Testing & Documentation (10%)
README with instructions
API docs
Setup steps
Unit tests for core logic
Deliverables
GitHub repo
README with:
How to run UI
How to run backend
How to run Fusion mock
Setup instructions
API documentation
Architecture diagram
Sample environment variables file
Postman collection
Working hosted vercel UI

