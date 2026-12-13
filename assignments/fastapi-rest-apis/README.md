# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI by creating routes, validating request data, and returning useful JSON responses.

## 📝 Tasks

### 🛠️ Set Up the FastAPI Application

#### Description
Create a FastAPI application and a route that confirms the API is running.

#### Requirements
Completed program should:

- Import and initialize a `FastAPI` application.
- Define a `GET` route at `/health`.
- Return a JSON response containing `"status": "ok"`.
- Run the application with Uvicorn.

### 🛠️ Create and List Resources

#### Description
Define a request model and routes for adding and listing items.

#### Requirements
Completed program should:

- Define a Pydantic model for an item with a string `name` and a numeric `price`.
- Define a `POST` route at `/items` that accepts an item and adds it to an in-memory list.
- Return the newly created item with a numeric `id`.
- Define a `GET` route at `/items` that returns all items.

### 🛠️ Retrieve an Item and Handle Errors

#### Description
Add a route that retrieves one item by its ID and responds appropriately when it does not exist.

#### Requirements
Completed program should:

- Define a `GET` route at `/items/{item_id}`.
- Return the item whose `id` matches the requested ID.
- Return an HTTP 404 error with a clear message when the item does not exist.
- Use `HTTPException` for the missing-item response.
