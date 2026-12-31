
"""Create demo users, a group, and sample expenses for the SplitUp demo."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402

PASSWORD = "demo1234"
PEOPLE = {
    "Asha": "asha@demo.com",
    "Bala": "bala@demo.com",
    "Chitra": "chitra@demo.com",
}


def main():
    client = TestClient(app)

    # Avoid creating duplicate demo data.
    check = client.post(
        "/api/login",
        json={"email": PEOPLE["Asha"], "password": PASSWORD},
    )
    if check.status_code == 200:
        print("Demo data is already there.")
        print("Login: asha@demo.com / demo1234")
        return

    headers = {}
    for name, email in PEOPLE.items():
        response = client.post(
            "/api/signup",
            json={"name": name, "email": email, "password": PASSWORD},
        )
        if response.status_code not in (200, 201):
            raise RuntimeError(f"Signup failed for {name}: {response.text}")

        response = client.post(
            "/api/login",
            json={"email": email, "password": PASSWORD},
        )
        if response.status_code != 200:
            raise RuntimeError(f"Login failed for {name}: {response.text}")

        token = response.json()["token"]
        headers[name] = {"Authorization": "Bearer " + token}

    response = client.post(
        "/api/groups",
        json={"name": "Room 214"},
        headers=headers["Asha"],
    )
    if response.status_code not in (200, 201):
        raise RuntimeError(f"Group creation failed: {response.text}")

    group = response.json()

    for name in ("Bala", "Chitra"):
        response = client.post(
            "/api/groups/join",
            json={"code": group["invite_code"]},
            headers=headers[name],
        )
        if response.status_code not in (200, 201):
            raise RuntimeError(f"Joining group failed for {name}: {response.text}")

    response = client.get(
        f"/api/groups/{group['id']}",
        headers=headers["Asha"],
    )
    members = response.json()["members"]
    ids = {member["name"]: member["id"] for member in members}
    a, b, c = ids["Asha"], ids["Bala"], ids["Chitra"]
    url = f"/api/groups/{group['id']}/expenses"

    expenses = [
        ("Mess extra dinner", 30000, a, "equal", [a, b, c], None, "Asha"),
        ("Groceries", 10000, b, "exact", [], {a: 2000, b: 3000, c: 5000}, "Bala"),
        ("Wifi recharge", 59900, c, "percent", [], {a: 5000, b: 2500, c: 2500}, "Chitra"),
    ]

    for description, amount, payer, split, people, values, who in expenses:
        response = client.post(
            url,
            json={
                "description": description,
                "amount_paise": amount,
                "paid_by": payer,
                "split_type": split,
                "participants": people,
                "values": values,
            },
            headers=headers[who],
        )
        if response.status_code != 200:
            raise RuntimeError(
                f"Adding expense '{description}' failed: {response.text}"
            )

    print("Demo data created successfully.")
    print("Login: asha@demo.com / demo1234")
    print("Also available: bala@demo.com / chitra@demo.com")
    print("Password for all accounts: demo1234")
    print("Group invite code:", group["invite_code"])


if __name__ == "__main__":
    main()
