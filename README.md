# IT Support Ticket Management API

A modular REST API for managing employees and IT support tickets. The MVP uses Python, FastAPI, MySQL, SQLAlchemy 2.x, Pydantic and Uvicorn.

## Features

- Employee registration and retrieval.
- Support ticket creation, retrieval, replacement, partial update and deletion.
- Ticket filtering by status, priority and requester.
- Limit/offset pagination.
- Request validation and HTTP error handling.
- MySQL persistence with a one-to-many relationship: one employee can submit multiple tickets; each ticket belongs to one employee.
- Interactive Swagger documentation.

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Application language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| MySQL | Relational database |
| SQLAlchemy 2.x | ORM and database access |
| PyMySQL | Synchronous MySQL driver |
| Pydantic | Request and response validation |
| python-dotenv | Load local environment configuration |
| Postman | API testing |
| Git | Version control |

## Architecture

```text
Postman / Client
      |
      v
FastAPI routers (users.py, tickets.py)
      |
      v
Pydantic schemas (request and response validation)
      |
      v
CRUD functions (crud.py)
      |
      v
SQLAlchemy models and Session (models.py, database.py)
      |
      v
PyMySQL driver
      |
      v
MySQL database: it_support_db
```

## Project structure

```text
it-support-ticket-management-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers/
│       ├── __init__.py
│       ├── users.py
│       └── tickets.py
├── Postman/
│   └── IT-Support-Ticket-Management-API.postman_collection.json
├── .env                 # Local only; do not commit
├── .gitignore
├── requirements.txt
└── README.md
```

## Database schema

Create the database in MySQL Workbench:

```sql
CREATE DATABASE IF NOT EXISTS it_support_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

Select it:

```sql
USE it_support_db;
```

The application models define these tables:

### users

| Column | Purpose |
|---|---|
| id | Integer primary key |
| name | Employee name |
| email | Unique employee email |
| department | Employee department |
| created_at | Database-generated creation timestamp |

### tickets

| Column | Purpose |
|---|---|
| id | Integer primary key |
| title | Ticket title |
| description | Problem description |
| category | IT issue category |
| priority | Low, Medium or High |
| status | Open, In Progress, Resolved or Closed |
| requester_id | Foreign key referencing users.id |
| created_at | Creation timestamp |
| updated_at | Last-update timestamp |

Relationship: `tickets.requester_id` references `users.id`. The foreign key uses `ON DELETE RESTRICT`, so a user with related tickets cannot be deleted until those references are handled.

The project currently creates missing tables using `Base.metadata.create_all(engine)`. `create_all()` does not migrate or alter existing tables; use a migration tool such as Alembic for future schema changes.

## Installation

Commands below use Windows PowerShell. Python 3.12+ is recommended; the project was developed in a Python 3.14 virtual environment.

```powershell
# Clone the repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd it-support-ticket-management-api

# Create and activate a virtual environment
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt
```

If PowerShell blocks activation in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Environment configuration

Create a `.env` file in the project root. Use your own MySQL credentials:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=YOUR_MYSQL_PASSWORD
DB_NAME=it_support_db
```

Do not commit `.env`, database passwords or other secrets. Ensure `.env` is listed in `.gitignore`.

Start the MySQL service and confirm that the `it_support_db` database exists before starting the application.

## Run the application

From the repository root, with the virtual environment activated:

```powershell
uvicorn app.main:app --reload
```

Application root: <http://127.0.0.1:8000/>

Health check: <http://127.0.0.1:8000/health>

Swagger UI: <http://127.0.0.1:8000/docs>

OpenAPI schema: <http://127.0.0.1:8000/openapi.json>

## API endpoints

### Employees

| Method | Endpoint | Description | Typical success status |
|---|---|---|---|
| POST | `/users` | Create an employee | 201 |
| GET | `/users` | List employees | 200 |
| GET | `/users/{user_id}` | Retrieve one employee | 200 |

`GET /users` supports `skip` and `limit` query parameters.

### Tickets

| Method | Endpoint | Description | Typical success status |
|---|---|---|---|
| POST | `/tickets` | Create a ticket | 201 |
| GET | `/tickets` | List/filter tickets | 200 |
| GET | `/tickets/{ticket_id}` | Retrieve one ticket | 200 |
| PUT | `/tickets/{ticket_id}` | Replace editable ticket details | 200 |
| PATCH | `/tickets/{ticket_id}` | Partially update editable fields | 200 |
| DELETE | `/tickets/{ticket_id}` | Delete a ticket | 204 |

Ticket filters can be combined:

```text
GET /tickets?status=Open
GET /tickets?priority=High
GET /tickets?requester_id=1
GET /tickets?status=Open&priority=High&requester_id=1
GET /tickets?skip=0&limit=10
```

Allowed priorities: `Low`, `Medium`, `High`.

Allowed statuses: `Open`, `In Progress`, `Resolved`, `Closed`.

PUT requires all editable ticket fields. PATCH accepts only the fields being changed; explicit null values and an empty patch are rejected by the route.

## HTTP status codes

| Code | Meaning in this API |
|---|---|
| 200 | Successful retrieval or update |
| 201 | Employee or ticket created |
| 204 | Ticket deleted; response has no body |
| 404 | Requested employee, ticket or requester not found |
| 409 | Duplicate employee email or another handled database conflict |
| 422 | Request validation failed |
| 500 | Unexpected server error |

## Testing

1. Start MySQL and the FastAPI application.
2. Open Swagger UI at `/docs` and try the endpoints.
3. Import `Postman/IT-Support-Ticket-Management-API.postman_collection.json` into Postman.
4. Keep the collection variable `baseUrl` set to `http://127.0.0.1:8000` unless the server uses another address.
5. Run requests in order. The collection saves `userId`, `userEmail` and `ticketId` after the create requests and uses them in later requests.
6. Run the delete request near the end; it deletes the test ticket created by the collection.
7. Verify persistence by stopping and restarting Uvicorn, then retrieving existing records.

Database checks:

```sql
USE it_support_db;
SELECT * FROM users;
SELECT * FROM tickets;

SELECT u.id, u.name, t.id AS ticket_id, t.title
FROM users AS u
JOIN tickets AS t ON t.requester_id = u.id;
```

## Git and GitHub

```powershell
git init
git status
git add .
git commit -m "Build IT support ticket management API"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

To obtain an existing repository:

```powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

To retrieve remote changes:

```powershell
git pull
```

Review `git status` before every commit. Never commit `.env` or `.venv`.

## Future scope

These are possible enhancements, not part of the current MVP:

- Authentication and authorization (JWT, role-based access for employees and technicians).
- Ticket assignment to support technicians and team queues.
- Audit history for status and priority changes.
- Alembic migrations for controlled database schema changes.
- Automated unit and integration tests with pytest and a test database.
- More advanced pagination with total counts and sorting.
- File attachments and email notifications.
- SLA tracking, escalation rules and reporting dashboards.
- Docker-based development and deployment, CI/CD and structured logging.

## Project status

The MVP implementation covers employee and ticket CRUD, relational persistence, validation, filtering and pagination. Before presenting or publishing, run the complete test suite in your own environment and update this section with the exact tests you personally verified. Do not claim an untested endpoint or deployment is working.
