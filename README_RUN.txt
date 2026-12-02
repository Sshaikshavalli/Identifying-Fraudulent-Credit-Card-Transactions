HOW TO RUN (Windows PowerShell, Python 3.9)

1. Open PowerShell in the folder that contains requirements.txt.
2. py -3.9 -m venv myenv
3. .\myenv\Scripts\Activate.ps1
4. python -m pip install -r requirements.txt
5. cd identifying_fraudulent
6. python manage.py migrate
7. python manage.py runserver
8. Open http://127.0.0.1:8000/

Pages
- /                      Remote User login (register first at /Register1/)
- /Register1/            Register a user
- /serviceproviderlogin/ Service Provider login  ->  Admin / Admin
  Then click "Train & Test User DataSets" first, so the accuracy charts have data.

Database: SQLite (db.sqlite3 is created automatically). MySQL instructions are
commented in identifying_fraudulent/identifying_fraudulent/settings.py.
