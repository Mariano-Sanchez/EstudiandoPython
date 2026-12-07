import requests

try:
    response = requests.post(
        "https://ntfy.sh/datoak_PCtik",
        data="Proba-mesua.".encode("utf-8"),
        timeout=10
    )
    response.raise_for_status()
    print("Notificación enviada correctamente.")
except requests.exceptions.RequestException as e:
    print(f"Error al enviar notificación: {e}")