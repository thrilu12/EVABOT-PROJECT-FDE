def test_get_default_profile(client):
    response = client.get("/me/profile")
    assert response.status_code == 200
    data = response.json()
    assert data["employee_id"] == "EMP-1001"
    assert data["full_name"] == "Aarav Sharma"


def test_get_profile_not_found(client):
    response = client.get("/me/profile?employee_id=EMP-9999")
    assert response.status_code == 404
