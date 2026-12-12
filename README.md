# Campus Maintenance Tracker

A web-based application developed using **Python Flask, MySQL, HTML, CSS, and JavaScript** to simplify the process of reporting and managing maintenance issues across a campus.

## 1. Project Overview

In many educational institutions, students report maintenance problems such as damaged fans, faulty lights, water leakage, and other facility-related issues. These complaints are often recorded manually in notebooks, making it difficult to track requests, monitor their progress, and ensure timely resolution.

The **Campus Maintenance Tracker** provides a centralized platform where students can submit maintenance requests and view their status. The application stores requests in a MySQL database and allows maintenance records to be retrieved, filtered, and updated through REST APIs.

## 2. Objectives

- Provide a simple platform for reporting campus maintenance issues.
- Store maintenance requests in a centralized MySQL database.
- Track the progress of each maintenance request.
- Allow users to filter requests based on their status.
- Simplify maintenance request management through REST APIs.
- Reduce dependency on manual complaint-recording processes.

## 3. Features

### Maintenance Request Management
- Submit maintenance requests by entering a location and description.
- Automatically assign a unique request ID.
- Set the initial status to `open`.
- Store submitted requests in the MySQL database.

### Request Tracking
- View all submitted maintenance requests.
- Filter requests by their current status.
- Update the status of an existing request.
- Display updated information on the dashboard.

### Status Management

The application supports three maintenance request statuses:

| Status | Description |
|---|---|
| `open` | A newly submitted maintenance request. |
| `in_progress` | The maintenance issue is being addressed. |
| `resolved` | The maintenance issue has been resolved. |

### Input Validation and Error Handling
- Validate required fields.
- Reject empty or invalid input.
- Enforce location and description character limits.
- Validate maintenance request statuses.
- Return appropriate HTTP error codes for invalid requests and missing records.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | REST API development |
| MySQL | Database management |
| MySQL Connector | Python–MySQL connectivity |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality and API integration |
| Flask-CORS | Frontend–backend communication |
| Postman | API testing |
| Git and GitHub | Version control and project hosting |
| Visual Studio Code | Development environment |

## 5. Project Structure

```text
Campus_maintainance_tracker/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   │
│   └── routes/
│       ├── __init__.py
│       ├── create_request.py
│       ├── get_requests.py
│       └── update_status.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── Screenshots/
│   ├── 01_POST_Create_Request.png.png
│   ├── 02_PATCH_Update_Status.png.png
│   ├── 03_GET_Filter_Requests.png.png
│   ├── 04_PATCH_Invalid_Status_400.png.png
│   └── 05_PATCH_Request_Not_Found_404.png.png
│
├── app.py
├── schema.sql
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Database Design

**Database Name:** `campus_maintenance`

**Table Name:** `maintenance_requests`

| Column | Data Type | Description |
|---|---|---|
| request_id | INT | Primary key with auto-increment |
| location | VARCHAR(100) | Location of the maintenance issue |
| description | VARCHAR(255) | Description of the issue |
| status | VARCHAR(20) | Current status of the request |

### Database Setup

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Open the `schema.sql` file.
4. Execute the SQL script.

The script creates the database and maintenance requests table if they do not already exist.

## 7. Installation and Setup

### Prerequisites

Make sure the following software is installed:

- Python 3
- MySQL Server
- MySQL Workbench
- Visual Studio Code
- Postman (for API testing)

### Step 1: Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/Sri-nunna/Campus_maintainance_tracker.git
```

Navigate into the project folder:

```bash
cd Campus_maintainance_tracker
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MySQL Credentials

The application reads MySQL credentials from environment variables.

In Windows PowerShell, configure them as follows:

```powershell
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="your_mysql_password"
```

Replace `your_mysql_password` with your actual local MySQL password.

If your MySQL account has no password, use:

```powershell
$env:MYSQL_PASSWORD=""
```

**Note:** These environment variables must be configured in the same terminal session used to run the Flask application. Do not upload database passwords to GitHub.

### Step 5: Create the Database

Execute the `schema.sql` script in MySQL Workbench to create the database and table.

### Step 6: Run the Application

Start the Flask server:

```bash
python app.py
```

The application will run at:

```text
http://127.0.0.1:5000/
```

Open this URL in your web browser to access the Campus Maintenance Tracker dashboard.

## 8. REST API Documentation

The application provides the following REST API endpoints.

**Base URL:**

```text
http://127.0.0.1:5000
```

### 1. Create a Maintenance Request

- **Method:** POST
- **Endpoint:** `/requests`
- **Purpose:** Creates a new maintenance request.

Request Body:

```json
{
    "location": "Block B, Room 204",
    "description": "Ceiling fan is not working"
}
```

Successful Response:

**HTTP Status: 201 Created**

```json
{
    "request_id": 1,
    "location": "Block B, Room 204",
    "description": "Ceiling fan is not working",
    "status": "open"
}
```

### 2. Retrieve All Maintenance Requests

- **Method:** GET
- **Endpoint:** `/requests`
- **Purpose:** Retrieves all maintenance requests.

Example:

```text
GET /requests
```

Successful Response:

**HTTP Status: 200 OK**

```json
[
    {
        "request_id": 1,
        "location": "Block B, Room 204",
        "description": "Ceiling fan is not working",
        "status": "open"
    }
]
```

### 3. Filter Requests by Status

- **Method:** GET
- **Endpoint:** `/requests?status=<status>`
- **Purpose:** Retrieves requests matching the specified status.

Example:

```text
GET /requests?status=open
```

Supported status values:

- `open`
- `in_progress`
- `resolved`

If no requests match the selected status, the API returns an empty JSON array.

```json
[]
```

### 4. Update Maintenance Request Status

- **Method:** PATCH
- **Endpoint:** `/requests/<request_id>/status`
- **Purpose:** Updates the status of an existing maintenance request.

Example:

```text
PATCH /requests/1/status
```

Request Body:

```json
{
    "status": "in_progress"
}
```

Successful Response:

**HTTP Status: 200 OK**

```json
{
    "request_id": 1,
    "location": "Block B, Room 204",
    "description": "Ceiling fan is not working",
    "status": "in_progress"
}
```

## 9. HTTP Status Codes and Validation

The application uses appropriate HTTP status codes to communicate API results.

| HTTP Status Code | Description |
|---|---|
| 200 OK | Request retrieved or updated successfully |
| 201 Created | Maintenance request created successfully |
| 400 Bad Request | Invalid JSON, missing fields, invalid input, or invalid status |
| 404 Not Found | Maintenance request ID does not exist |
| 500 Internal Server Error | Database operation failed |

### Validation Rules

- Location is required and must contain text.
- Description is required and must contain text.
- Location must not exceed 100 characters.
- Description must not exceed 255 characters.
- Only `open`, `in_progress`, and `resolved` are accepted as status values.
- PATCH operations return a 404 response when the requested record does not exist.
- SQL queries use parameterized statements to handle user input safely.

## 10. Screenshots and API Testing

The REST APIs were tested using Postman to verify successful operations and error-handling scenarios.

The following screenshots are included in the `Screenshots` folder:

1. **Create Maintenance Request:** Demonstrates successful request creation using POST.
2. **Update Maintenance Status:** Demonstrates successful status modification using PATCH.
3. **Filter Maintenance Requests:** Demonstrates retrieving requests based on status using GET.
4. **Invalid Status Validation:** Demonstrates the HTTP 400 response for an invalid status.
5. **Request Not Found:** Demonstrates the HTTP 404 response for a non-existing request ID.

## 11. Application Workflow

1. A student opens the Campus Maintenance Tracker dashboard.
2. The student enters the location and description of the maintenance issue.
3. The frontend sends a POST request to the Flask backend.
4. The backend validates the input and stores the request in MySQL with an initial status of `open`.
5. The dashboard retrieves and displays maintenance requests using the GET API.
6. Requests can be filtered based on their current status.
7. The status of an existing request can be updated through the PATCH API.
8. The updated information is reflected on the dashboard.

## 12. Future Enhancements

The application can be extended with additional capabilities, such as:

- Student and maintenance staff login.
- Role-based access control.
- Assignment of maintenance requests to staff members.
- Notifications when request statuses change.
- Request priority levels.
- Maintenance history and activity tracking.
- Dashboard analytics and reports.

## 13. Conclusion

The **Campus Maintenance Tracker** provides a simple and centralized solution for managing campus maintenance requests. By combining Flask REST APIs, MySQL database management, and a web-based frontend, the application reduces reliance on manual complaint records and makes maintenance request tracking easier.

This project demonstrates practical implementation of REST API development, database connectivity, input validation, frontend–backend integration, and API testing.

---

## Author

**Srilakshmi Nunna**

GitHub: [Sri-nunna](https://github.com/Sri-nunna)

**Project Repository:** [Campus Maintenance Tracker](https://github.com/Sri-nunna/Campus_maintainance_tracker)
<img width="1897" height="953" alt="image" src="https://github.com/user-attachments/assets/06054c41-b007-4843-9040-335eb5053087" />
<img width="1825" height="876" alt="image" src="https://github.com/user-attachments/assets/e3fc0af2-368f-42a8-b6ef-5a5e3ff292cd" />


