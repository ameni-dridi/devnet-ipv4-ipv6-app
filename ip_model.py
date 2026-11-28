import ipaddress


class IpInfo:
    """
    Classe représentant les informations détaillées d'une adresse IPv4 ou IPv6.
    Respecte le principe d'encapsulation (POO).
    """

    def __init__(self, ip, city="Inconnue", region="Inconnue", country="Inconnu",
                 isp="Inconnu", timezone="Inconnu", lat=None, lon=None):
        self.__ip = ip
        self.__version = self.__detect_ip_version(ip)
        self.__city = city
        self.__region = region
        self.__country = country
        self.__isp = isp
        self.__timezone = timezone
        self.__lat = lat
        self.__lon = lon

    def __detect_ip_version(self, ip_str):
        try:
            ip_obj = ipaddress.ip_address(str(ip_str).strip())
            return f"IPv{ip_obj.version}"
        except ValueError:
            return "Format IP invalide"

    @property
    def ip(self):
        return self.__ip

    @property
    def version(self):
        return self.__version

    @property
    def city(self):
        return self.__city

    @property
    def region(self):
        return self.__region

    @property
    def country(self):
        return self.__country

    @property
    def isp(self):
        return self.__isp

    @property
    def timezone(self):
        return self.__timezone

    @property
    def latitude(self):
        return self.__lat

    @property
    def longitude(self):
        return self.__lon

    def to_dict(self):
        return {
            "ip": self.__ip,
            "version": self.__version,
            "city": self.__city,
            "region": self.__region,
            "country": self.__country,
            "isp": self.__isp,
            "timezone": self.__timezone,
            "latitude": self.__lat,
            "longitude": self.__lon
        }

    def __str__(self):
        return (
            f"\n=== Informations Adresse IP ({self.__version}) ===\n"
            f"Adresse IP   : {self.__ip}\n"
            f"Localisation : {self.__city}, {self.__region} ({self.__country})\n"
            f"Fournisseur  : {self.__isp}\n"
            f"Fuseau hor.  : {self.__timezone}\n"
            f"Coordonnées  : {self.__lat}, {self.__lon}\n"
            f"=========================================="
        )
