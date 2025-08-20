import configparser
import os

config = configparser.ConfigParser(interpolation=None)
config_path = os.path.join(os.path.dirname(__file__), "config.ini")
config.read(config_path)

# General settings
def get_browser():
    return config["DEFAULT"]["browser"].lower()

def get_base_url():
    return config["DEFAULT"]["base_url"]

def get_timeout():
    return int(config["DEFAULT"]["timeout"])

def is_headless():
    return config["DEFAULT"].getboolean("headless")



# Token details
def get_dashboard_url():
    return config["login"]["dashboard_url"]

def get_user_role():
    return config["login"]["asc_user"]

def get_token():
    return config["login"]["token"]

def get_permission():
    return config["login"]["permission"]

def get_role():
    return config["login"]["role"]
