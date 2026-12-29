
def test_get_default_profile(client):
    response = client.get(
        "/api/v1/employees/me",
        headers={"X-Employee-Number": "EMP002"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["employee_number"] == "EMP002"
    assert data["first_name"] == "Priya"
    assert data["last_name"] == "Sharma"
    assert data["manager"] == "Arun Kumar"


def test_get_profile_not_found(client):
    response = client.get(
        "/api/v1/employees/me",
        headers={"X-Employee-Number": "EMP999"}
    )

    assert response.status_code == 404
