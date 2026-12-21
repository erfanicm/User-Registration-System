# Registration-Form-with-Python

# User Registration System

This application is a simple user registration and management system built with Python and Tkinter. It allows users to enter their personal information, validate the input data, and store the information in an SQLite database. It also provides a search feature to find registered users by their National ID.

## Features

- Register users with their first and last names.
- Select a country from a dropdown list.
- Enter and store the user's National ID.
- Collect email addresses and mobile phone numbers.
- Select the user's gender.
- Validate the National ID format.
- Check that the first and last names start with capital letters.
- Prevent registration when required fields are empty.
- Store user information in an SQLite database.
- Search for registered users using their National ID.
- Display the registered user's personal information.
- Show success and error messages using message boxes.
- Automatically clear input fields after successful registration.
- Uniqueness Validation: Prevent duplicate registrations by checking whether the National ID, email address, or mobile phone number already exists in the database.

## Built With

- Python
- Tkinter
- SQLite3
- ttk (Tkinter Themed Widgets)
- Country Lists (Custom Python Module)

## Screenshot of the Application Interface

<img src="https://raw.githubusercontent.com/erfanicm/User-Registration-System/main/Screenshots/Screenshot.png" width="500">

## Installation

First, clone the repository:

```bash
git clone https://github.com/erfanicm/User-Registration-System.git
```

Go to the project folder:

```bash
cd User-Registration-System
```

Make sure Python is installed on your system.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run

Start the application with:

```bash
python app.py
```

## How to Use

### Register a New User

1. Run the application.
2. Fill in all the required fields.
3. Select a country from the dropdown menu.
4. Choose the user's gender.
5. Click the **Submit** button.
6. If the information passes validation, it will be saved in the SQLite database.

### Search for a User

1. Go to the **Search in Database** section.
2. Select **National ID** from the Search By dropdown.
3. Enter the user's National ID.
4. Click the **Search** button.
5. The registered user's information will be displayed.

## Database

The application automatically creates an SQLite database named `users.db` and a table named `users` to store registered users' information.

## Project Structure

```text
User-Registration-System/
│
├── app.py
├── country_lists.py
├── requirements.txt
├── users.db
├── screenshots/
│   └── screenshot.png
└── README.md
```

## Contact

**Erfan**

- GitHub: [@erfanicm](https://github.com/YOUR_USERNAME)
- Email: erfanicmohamadi@gmail.com
