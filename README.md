
# SplitUp: Hostel Expense Splitter

SplitUp helps friends, hostel roommates, and trip groups manage shared expenses. It calculates who owes whom and provides a Settle-Up plan to simplify payments.

- **Live app:** [Open SplitUp](https://splitup-ygwc.onrender.com/)
- **Demo video:** ADD_VIDEO_LINK_AFTER_RECORDING

## Features

- Sign up, log in, and log out.
- Create groups and invite friends using a group code.
- Add and delete expenses.
- Split expenses equally, by exact amounts, or by percentages.
- View balances to see who owes money and who should receive it.
- Generate a Settle-Up plan and mark payments as paid.
- Copy a ready-to-share expense summary for WhatsApp.

## Technology

- Python
- FastAPI
- SQLite
- HTML, CSS, and JavaScript
- pytest

## Run Locally

Clone the repository:

```bash
git clone https://github.com/rajvanshs-90/Expense-Splitter.git
cd Expense-Splitter
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows, activate it using:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python3 -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## Demo Accounts

Run the demo-data script after installing the development dependencies:

```bash
pip install -r requirements-dev.txt
python3 scripts/seed_demo.py
```

Demo accounts:

- Asha: `asha@demo.com`
- Bala: `bala@demo.com`
- Chitra: `chitra@demo.com`

Password for all three accounts: `demo1234`

The script also creates sample group and expense data.

## Run Tests

```bash
pip install -r requirements-dev.txt
python3 -m pytest -q
```

The project currently has 32 tests covering authentication, groups, expense splitting, balances, settlements, and related functionality.

## How It Works

- **Money:** Amounts are stored as integer paise to avoid floating-point rounding errors.
- **Expense splitting:** Equal, exact-amount, and percentage splits are supported.
- **Balances:** Calculated from expenses, splits, and recorded payments.
- **Settle-Up:** A greedy algorithm matches people who owe money with people who are owed money.
- **Authentication:** Passwords are hashed, and login sessions use tokens.

## Known Limitations

- The interface supports adding and deleting expenses but does not currently provide an edit button.
- The free hosting setup may lose database data when the server restarts, depending on its storage configuration.
- Password reset, email verification, and login rate limiting are not implemented.

## Why I Built It This Way

I chose SQLite because it is simple to set up and works well for a project like SplitUp without needing a separate database server. I stored money in paise instead of decimal rupees to avoid rounding errors while splitting expenses. The most challenging part was handling expense splits and calculating the correct balances between group members. In the future, I would like to improve the user interface and add features such as editing expenses and resetting passwords.



## Use of AI

I used Claude AI to help me understand concepts, plan the project, debug issues, and review parts of the code. I worked through the implementation step by step, ran the tests, and checked the application's functionality. AI was used as a learning and development aid, and I am continuing to understand the code so I can explain the implementation and design decisions myself.

