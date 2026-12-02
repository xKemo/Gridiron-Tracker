# Gridiron Tracker 🏈

**CIS 3400 — Advanced Programming | Project 2 | Fall 2026**  
**Developer:** Dyllon Houghton  
**Project option:** 2 — Database-Driven Web Application

## Project overview
Gridiron Tracker is a Python application for football coaches and team staff to track player rosters, games, individual game attendance and availability, and fan turnout. The project combines information that otherwise might be kept in separate spreadsheets. Use only fictional data for classroom demonstrations.




https://github.com/user-attachments/assets/1b448b7c-f8cc-495a-8ca3-b371c94bae07




## Current features (existing prototype)
- **Dashboard:** roster, game, and attendance totals; selected-game attendance and availability indicators; fan attendance chart.
- **Roster:** add and view player names, numbers, positions, and class years.
- **Games:** add and view opponents, dates, home/away status, optional fan attendance and stadium capacity.
- **Attendance:** enter and update player attendance, availability, and absence reasons for each game.
- **Persistent SQLite integration:** local database stores data between application restarts.
- **Validation:** required names and opponents, and a fan count that cannot exceed stadium capacity.

## Planned for final build
Complete player and game update/delete functionality; attendance record deletion; documented test runs and error handling improvements. These planned features are **not** claimed to exist in this initial code.

## Tools and libraries
| Tool | Purpose |
|---|---|
| Python | Application logic and database access |
| Streamlit | Interactive web user interface |
| sqlite3 / SQLite | Persist player, game, and attendance records |
| Pandas | Read SQL data, calculate dashboard measures |
| Plotly Express | Display fan-attendance bar chart |

Dependencies are listed in `requirements.txt`.

## How to run locally
1. Install Python 3.10 or newer.
2. Clone the repository: `git clone https://github.com/xKemo/Gridiron-Tracker.git`
3. Open the folder: `cd Gridiron-Tracker`
4. Install packages: `python -m pip install -r requirements.txt`
5. Start the application: `python -m streamlit run app.py`
6. Open the local URL displayed by Streamlit, normally `http://localhost:8501`.

The application creates `gridiron.db` locally. It is excluded from version control. A working local demonstration meets the assignment requirement; deployment is optional.

## Architecture / data flow
```mermaid
flowchart TD
  A[Coach or staff user] --> B[Streamlit app.py]
  B --> C[Forms and validation]
  C --> D[Database operations in app.py]
  D --> E[database.py connect and initialize]
  E <--> F[(SQLite gridiron.db)]
  F --> G[Pandas SQL queries]
  G --> H[Dashboard tables and metrics]
  G --> I[Plotly fan attendance chart]
```

### Database structure
- `players`: ID, player name, jersey number, position, class year.
- `games`: ID, opponent, date, home/away, fan attendance, capacity.
- `records`: composite key of player ID and game ID, attendance status, availability status, and reason. Foreign keys link each record to a player and game.

## Testing and edge cases
**Automated SQLite tests:** Run `python -m unittest discover -s tests -v` from the project root. These starter tests cover SQL insertion, attendance upsert, and a database constraint. They do not yet prove that every UI workflow works. Results have not been independently run or verified.

**Manual testing checklist (complete these on your laptop):**
- Start the app with a fresh database, add a fictional player, and verify the roster shows the player.
- Add a fictional game with fan attendance and capacity; verify the game appears.
- Record attendance for that player/game; verify the dashboard reflects it.
- Change attendance for the same player/game and confirm it updates instead of duplicating.
- Restart the application and verify all records persist.
- Attempt to add a game with fan attendance greater than capacity; verify an error is shown.
- Attempt a blank player name or blank opponent; verify the input is rejected.
- Check the fan attendance chart.

Actual test results and screenshots must be added after running the app; source-code inspection alone does not prove the tests passed.

## Demonstration plan (3–5 minutes)
1. Start the app with `python -m streamlit run app.py`.
2. Add a player and game.
3. Record attendance and explain the availability fields.
4. Show updated dashboard metrics and fan chart.
5. Restart the app or explain persistent SQLite records.
6. Demonstrate one invalid input and describe how it is handled.

## Development status
**Completed in repository source code:** Streamlit user interface, player/game creation and display, attendance entry/update, three SQLite tables, dashboard and Plotly visualization, basic validation.

**Still needed:** complete remaining CRUD features, run and document manual testing, fix any bugs found during execution, prepare live demonstration and final submission.

## AI-use disclosure
I selected the database-driven college football tracking concept and defined the intended users and workflow. I used ChatGPT to assist with project planning, initial Python/Streamlit code, SQLite integration, and README documentation. I am responsible for reviewing and testing the generated code, fixing issues, and explaining the application, design, and integration in class.
