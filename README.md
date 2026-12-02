# BuddyTrips – Travel Booking Web Application

A travel landing page with an online booking form. Users choose a travel package and submit their details. The details are validated and saved in a database, and all saved bookings can be viewed on a separate page.

## Technologies Used
- HTML
- CSS
- Python (Flask)
- SQLite

## Features
- Landing page with travel packages (Beach Vacations, Mountain Hiking, City Tours, Complimentary Meals, Group Booking)
- Booking form with name, email, mobile number, package, number of travelers, and travel date
- Validation of name, email, and 10-digit mobile number
- Bookings stored in a SQLite database
- Success and error messages after submitting the form
- Page to view all saved bookings

## Project Structure
```
buddytrips/
├── app.py                  # Flask routes and database code
├── requirements.txt        # Python dependency (Flask)
├── templates/
│   ├── buddytrip.html      # Landing page and booking form
│   └── bookings.html       # List of saved bookings
└── static/
    ├── style.css           # Styling
    └── *.png               # Logo and trip images
```

## How to Run
1. Clone the repository and open the project folder.
2. (Recommended) Create and activate a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
4. Start the application:
   ```
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Pages
| URL | Purpose |
|-----|---------|
| `/` | Landing page with the booking form |
| `/book` | Receives the form, validates it, and saves the booking |
| `/bookings` | Shows all saved bookings |

## Notes
- The database file `buddytrips.db` is created automatically on the first run.
- The language dropdown in the header is only a visual element and is not connected yet.
- Use fake details when testing, and do not upload the database file to GitHub.

## Learnings
- How an HTML page, a Flask backend, and a database work together
- Handling form data and routes in Flask
- Writing SQL queries with placeholders
- Validating user input
