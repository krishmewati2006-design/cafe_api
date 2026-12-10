def test_register_and_login(client):
    response = client.post(
        "/register",
        json={"username": "alice", "password": "secret123", "role": "barista"},
    )
    assert response.status_code == 200

    response = client.post(
        "/login",
        json={"username": "alice", "password": "secret123"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(client):
    response = client.post(
        "/register",
        json={"username": "alice", "password": "secret123", "role": "barista"},
    )
    assert response.status_code == 200

    response = client.post(
        "/login",
        json={"username": "alice", "password": "nosecret123"}
    )
    assert response.status_code == 401

def test_barista_cannot_view_reports(client):
    response = client.post(
            "/register",
            json={"username": "alice", "password": "secret123", "role": "barista"},
        )
    assert response.status_code == 200

    response = client.post(
            "/login",
            json={"username": "alice", "password": "secret123"}
        )
    assert response.status_code == 200
    assert "access_token" in response.json()

    token = response.json()["access_token"]
    response = client.get(
        "/reports/daily",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 403

def test_cannot_register_as_manager(client):
    response = client.post(
                "/register",
                json={"username": "josh", "password": "secret123", "role": "manager"},
            )
    assert response.status_code == 200

    response = client.post(
            "/login",
            json={"username": "josh", "password": "secret123"}
        )
    assert response.status_code == 200
    assert "access_token" in response.json()

    token = response.json()["access_token"]
    response = client.get(
        "/reports/daily",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 403
""" to call a protected route, you send the token in a header. After logging in, get the token and use:

token = response.json()["access_token"]
response = client.get(
    "/reports/daily",
    headers={"Authorization": f"Bearer {token}"},
)

Write these two tests:

test_barista_cannot_view_reports: register a barista, log in, call /reports/daily with the token, and assert the status is 403.
test_cannot_register_as_manager: register with "role": "manager", log in, call /reports/daily with the token, and assert the status is 403.

Run pytest -v. Test 1 should pass, and test 2 should fail, which proves the bug. Paste the output here, whichever way it goes. Try for 15 minutes before asking for help."""