from flask import Flask, render_template, request
import requests
from requests.adapters import HTTPAdapter     
from urllib3.util.retry import Retry
from ip_model import IpInfo


app = Flask(__name__)

BASE_URL = "https://ipwho.is"

# ← à ajouter : session avec tentatives automatiques
session = requests.Session()
retry = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retry))


def fetch_from_ipwhois(ip_address=""):
    clean_ip = str(ip_address).strip()
    base_url = "https://ipwho.is"
    url = f"{base_url}/{clean_ip}" if clean_ip else base_url


    response = session.get(url, timeout=(3, 10))
    response.raise_for_status()
    data = response.json()

    if not data.get("success", False):
        msg = data.get("message", "Adresse IP invalide ou privée.")
        return None, f"Erreur ipwho.is : {msg}"

    connection = data.get("connection") or {}
    tz = data.get("timezone") or {}

    ip_obj = IpInfo(
        ip=data.get("ip", clean_ip),
        city=data.get("city") or "Inconnue",
        region=data.get("region") or "Inconnue",
        country=data.get("country") or "Inconnu",
        isp=connection.get("isp") or connection.get("org") or "Inconnu",
        timezone=tz.get("id") or "Inconnu",
        lat=data.get("latitude"),
        lon=data.get("longitude")
    )
    return ip_obj, None


@app.route("/", methods=["GET", "POST"])
def index():
    ip_data = None
    error = None

    if request.method == "POST":
        action = request.form.get("action")
        try:
            if action == "custom_ip":
                user_ip = request.form.get("ip_input", "").strip()
                ip_data, error = fetch_from_ipwhois(user_ip)
            elif action == "local_ip":
                ip_data, error = fetch_from_ipwhois("")
        except requests.Timeout:
            error = "ipwho.is met trop de temps à répondre. Réessayez dans un instant."
        except requests.ConnectionError:
            error = "Impossible de joindre ipwho.is. Vérifiez votre connexion Internet."
        except (requests.RequestException, ValueError) as e:
            error = f"Erreur inattendue : {e}"

    return render_template("index.html", ip_data=ip_data, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
