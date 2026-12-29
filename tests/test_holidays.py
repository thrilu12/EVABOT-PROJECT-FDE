
def test_list_holidays(client):
    response = client.get("/api/v1/holidays")

    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["holidays"][0]["holiday_name"] == "Republic Day"


def test_filter_holidays_by_country(client):
    response = client.get("/api/v1/holidays?country=India")

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_filter_holidays_by_year(client):
    response = client.get("/api/v1/holidays?year=2027")

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_filter_holidays_by_country_and_year(client):
    response = client.get(
        "/api/v1/holidays?country=India&year=2027"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_get_holiday_by_id(client):
    response = client.get("/api/v1/holidays/1")

    assert response.status_code == 200
    assert response.json()["holiday_name"] == "Republic Day"


def test_holiday_not_found(client):
    response = client.get("/api/v1/holidays/999")

    assert response.status_code == 404
