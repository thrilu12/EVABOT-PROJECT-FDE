
def test_list_policies(client):
    response = client.get("/api/v1/policies")

    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["policies"][0]["policy_name"] == "Leave Policy"


def test_filter_policies_by_country(client):
    response = client.get("/api/v1/policies?country=India")

    assert response.status_code == 200
    data = response.json()

    assert data["total"] == 1
    assert "India" in data["policies"][0]["countries"]


def test_get_policy_by_id(client):
    response = client.get("/api/v1/policies/1")

    assert response.status_code == 200
    assert response.json()["policy_name"] == "Leave Policy"


def test_policy_not_found(client):
    response = client.get("/api/v1/policies/999")

    assert response.status_code == 404


def test_policy_invalid_pagination(client):
    response = client.get("/api/v1/policies?limit=0")

    assert response.status_code == 400
