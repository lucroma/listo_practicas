"""Tests de la validación del DNI en el registro."""

from app.features.auth import services


def register(client, dni):
    return client.post(
        "/auth/register",
        data={
            "name": "Luis",
            "email": "luis@example.com",
            "dni": dni,
            "password": "secreto123",
            "confirm": "secreto123",
        },
        follow_redirects=True,
    )


def test_dni_with_wrong_letter(client):
    response = register(client, "12345678A")

    assert "La letra del DNI no es correcta." in response.get_data(as_text=True)
    assert services.get_user_by_email("luis@example.com") is None


def test_dni_with_wrong_format(client):
    response = register(client, "1234X")

    assert "Escribe ocho dígitos y una letra mayúscula." in response.get_data(as_text=True)
    assert services.get_user_by_email("luis@example.com") is None


def test_valid_dni_creates_account(client):
    response = register(client, "12345678Z")

    assert "Tu cuenta se ha creado" in response.get_data(as_text=True)
    assert services.get_user_by_email("luis@example.com") is not None
