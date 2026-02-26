# User Management API - FastAPI

##  About This Project

This is a simple User Management API built using FastAPI and PostgreSQL.

I created this project as part of a machine task to show my understanding of backend development using FastAPI.

The API allows users to:

- Create a new user
- View all users
- View a single user by ID
- Update user details by user ID
- Delete a user

Passwords are securely hashed before storing in the database.

---

##  Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Passlib (bcrypt)
- Uvicorn

---

##  Features

- User creation with email validation
- Duplicate email checking
- Password hashing using bcrypt
- Proper error handling (400, 404, 422)
- Environment variables for database security
- Clean project structure (routers, models, schemas, crud)

---


##  How to Run and Test the API

Run the server using:

uvicorn app.main:app --reload

Then open your browser and go to:

http://127.0.0.1:8000/docs

This will open Swagger UI.

FastAPI automatically creates this interactive documentation where you can test all the routes.

---

##  Available API Routes

Base URL:

http://127.0.0.1:8000

### 1️⃣ Create User  
POST /users/

Example body:
{
  "name": "Manu",
  "email": "manu@gmail.com",
  "password": "123456"
}

---

### 2️⃣ Get All Users  
GET /users/

Returns a list of all users.

---

### 3️⃣ Get Single User  
GET /users/{user_id}

Example:  
/users/1

---

### 4️⃣ Update User  
PUT /users/{user_id}

Example body:
{
  "name": "Joseph"
}

You can update name, email, or password.

---

### 5️⃣ Delete User  
DELETE /users/{user_id}

Example:  
/users/1

---

## Error Handling

- 400 → Duplicate email
- 404 → User not found
- 422 → Validation error (invalid input)

---

##  What I Learned

Through this project, I learned:

- How FastAPI works
- How to connect PostgreSQL with SQLAlchemy
- How to structure a backend project properly
- How to use Pydantic for validation
- How to hash passwords securely
- How to use Swagger for API testing

---

##  Author

Manu Thomas
Backend Developer
