from os import environ


class Config(object):
    SECRET_KEY = 'key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # THEME SUPPORT
    #  if set then url_for('static', filename='', theme='')
    #  will add the theme name to the static URL:
    #    /static/<DEFAULT_THEME>/filename
    # DEFAULT_THEME = "themes/dark"
    DEFAULT_THEME = None
    print('Config {}', SQLALCHEMY_DATABASE_URI)


class ProductionConfig(Config):
    DEBUG = False

    # Security
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_DURATION = 3600

    # PostgreSQL database
    SQLALCHEMY_DATABASE_URI = 'postgresql://{}:{}@{}:{}/{}'.format(
        environ.get('GENTELELLA_DATABASE_USER', 'rwmzdumdefvkga'),
        environ.get('GENTELELLA_DATABASE_PASSWORD',
                    '054b830fae77381b34182b54d712ba96c8b5f1edc193bbdf32e778494e3a7f70'),
        environ.get('GENTELELLA_DATABASE_HOST', 'ec2-54-147-93-73.compute-1.amazonaws.com'),
        environ.get('GENTELELLA_DATABASE_PORT', 5432),
        environ.get('GENTELELLA_DATABASE_NAME', 'de54sgghas869v')
    )
    print('ProductionConfig {}', SQLALCHEMY_DATABASE_URI)


class DebugConfig(Config):
    DEBUG = False


config_dict = {
    'Production': ProductionConfig,
    'Debug': DebugConfig
}
