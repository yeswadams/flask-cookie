# Flask Cookie

A Flask web application demonstrating cookie and session management in Python. This project showcases practical examples of how to set, retrieve, and manage cookies and user sessions in a Flask application.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

## Overview

This is an educational Flask application that demonstrates the fundamental concepts of web cookies and sessions. It provides hands-on examples of setting and reading HTTP cookies, managing user sessions with login/logout functionality, and understanding how Flask handles client-side and server-side data persistence.

## Features

- **Cookie Management**: Set and retrieve HTTP cookies with expiration times
- **Session Management**: Create user sessions with server-side data storage
- **Authentication Flow**: Simple login/logout system with session validation
- **Form Handling**: Process user input through HTML forms
- **Route Protection**: Dashboard requires active session to access

## Requirements

- Python 3.7+
- Flask 3.1.3
- Additional dependencies (see requirements.txt)

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yeswadams/flask-cookie.git
   cd flask-cookie
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Start the Flask application**:
   ```bash
   python server/app.py
   ```

2. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

3. **Explore the routes** (see [API Endpoints](#api-endpoints) below)

## API Endpoints

### Base Route

- **GET `/`**
  - Returns: Basic HTML greeting
  - Description: Home page of the application

### Cookie Routes

- **GET `/set-cookie`**
  - Returns: Confirmation message with cookie set
  - Description: Sets a "theme" cookie with value "dark" for 7 days
  - Max Age: 604,800 seconds (7 days)

- **GET `/get-cookie`**
  - Returns: Current theme preference from cookie
  - Description: Retrieves and displays the theme cookie value, or "not set" if unavailable

### Session & Authentication Routes

- **GET `/login-page`**
  - Returns: HTML login form
  - Description: Displays a simple login form where users can enter their username

- **POST `/login`**
  - Accepts: Form data with `username` parameter
  - Returns: Redirect to dashboard on success
  - Description: Creates a user session with username and role ("student")

- **GET `/dashboard`**
  - Returns: Welcome message with username and role (requires active session)
  - Description: Protected route that displays user information from the session
  - Redirects to login page if no active session

- **GET `/logout`**
  - Returns: Logout confirmation message
  - Description: Clears the user session and logs out the user

## Project Structure

```
flask-cookie/
├── server/
│   └── app.py              # Main Flask application
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

### Key Files

- **`server/app.py`**: Main application file containing all route definitions and Flask configuration
  - Cookie handling routes
  - Session management routes
  - Login/logout functionality
  - Dashboard with session protection

## Configuration

### Secret Key

The application uses a secret key for session signing:

```python
app.secret_key = "super-secret-key-change-this"
```

⚠️ **Important**: In production, replace the default secret key with a secure, randomly generated key:

```python
import secrets
app.secret_key = secrets.token_hex(32)
```

### Debug Mode

The application runs in debug mode by default for development:

```python
app.run(debug=True)
```

Disable debug mode in production:

```python
app.run(debug=False)
```

## Example Workflow

1. Navigate to `/login-page` to see the login form
2. Enter a username and submit
3. You'll be redirected to `/dashboard` with an active session
4. Visit `/set-cookie` to set a theme cookie
5. Visit `/get-cookie` to verify the cookie was set
6. Visit `/logout` to clear your session
7. Try accessing `/dashboard` again—you'll be redirected to the login page

## Learning Outcomes

This project demonstrates:

- How cookies store data on the client-side
- How sessions store data on the server-side
- Setting and retrieving cookie values in Flask
- Creating and managing user sessions
- Form submission and data validation
- Route protection and redirection
- Flask security best practices (secret keys, session management)

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve this educational project.

## License

This project is open source and available under the MIT License.

---

**Note**: This is an educational project. For production applications, implement proper security measures including:
- Use strong, randomized secret keys
- Implement proper authentication and authorization
- Use HTTPS to secure cookies and sessions
- Add input validation and sanitization
- Consider using Flask extensions like Flask-Login for robust authentication
