"""Tests de las páginas de error."""


def test_method_not_allowed(client):
    response = client.get("/auth/logout")
    html = response.get_data(as_text=True)

    assert response.status_code == 405
    assert "Esa dirección no admite este método" in html
    assert "Volver al inicio" in html
