# Import FastAPI from the fastapi module
from fastapi import FastAPI

from app.routers import users, tickets

# Initialize the FastAPI app by creating an instance of the FastAPI class
app = FastAPI(
     title="IT Support Ticket Management API",
     description="REST API for managing IT Support tickets and employees",
     version="1.0.0"
)

app.include_router(users.router)
app.include_router(tickets.router)

# Root endpoint using the @app.get decorator to define a GET request handler for the root URL ("/")
@app.get("/")
def root():
     return {
          "message": "Welcome to the IT Support Ticket Management API!",
          "status": "Running"
     }

# Health check endpoint
@app.get("/health")
def health_check():
     return {
          "status": "Healthy",
          "message": "The API is up and running!"
     }