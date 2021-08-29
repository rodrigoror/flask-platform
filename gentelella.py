from flask_migrate import Migrate
from os import environ
from sys import exit

from config import config_dict
from app import create_app, db

get_config_mode = environ.get('GENTELELLA_CONFIG_MODE', 'Debug')
print('GetConfigMode {}', get_config_mode)

try:
    config_mode = config_dict[get_config_mode.capitalize()]
    print('ConfigMode {}', config_mode)
except KeyError:
    message = 'Error: Invalid GENTELELLA_CONFIG_MODE environment variable entry.'
    print(message)
    exit(message)

app = create_app(config_mode)
print('Ran create_app {}')
Migrate(app, db)
print('Ran migrate {}')
print('Ran all gentelella file')
