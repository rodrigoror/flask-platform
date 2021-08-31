from flask import Flask, url_for
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from importlib import import_module
from logging import basicConfig, DEBUG, getLogger, StreamHandler
from os import path

db = SQLAlchemy()
login_manager = LoginManager()


def register_extensions(app):
    # FLASK_APP='app:create_app(args)'
    print('Started register_extensions {}', app)
    db.init_app(app)
    print('Ran  db.init_app {}', db)
    login_manager.init_app(app)
    print('Ran login_manager.init_app {}', db)


def register_blueprints(app):
    for module_name in ('base', 'forms', 'ui', 'home', 'tables', 'data', 'additional'):
        module = import_module('app.{}.routes'.format(module_name))
        app.register_blueprint(module.blueprint)


def configure_database(app):
    print('Ran configure_database {}', app)

    @app.before_first_request
    def initialize_database():
        print('Ran initialize_database {}', db)
        db.create_all()

    @app.teardown_request
    def shutdown_session(exception=None):
        print('Ran shutdown_session {}', db)
        db.session.remove()


def configure_logs(app):
    basicConfig(filename='error.log', level=DEBUG)
    logger = getLogger()
    logger.addHandler(StreamHandler())


def apply_themes(app):
    """
    Add support for themes.

    If DEFAULT_THEME is set then all calls to
      url_for('static', filename='')
      will modfify the url to include the theme name

    The theme parameter can be set directly in url_for as well:
      ex. url_for('static', filename='', theme='')

    If the file cannot be found in the /static/<theme>/ lcation then
      the url will not be modified and the file is expected to be
      in the default /static/ location
    """
    @app.context_processor
    def override_url_for():
        return dict(url_for=_generate_url_for_theme)

    def _generate_url_for_theme(endpoint, **values):
        if endpoint.endswith('static'):
            themename = values.get('theme', None) or \
                app.config.get('DEFAULT_THEME', None)
            if themename:
                theme_file = "{}/{}".format(themename, values.get('filename', ''))
                if path.isfile(path.join(app.static_folder, theme_file)):
                    values['filename'] = theme_file
        return url_for(endpoint, **values)


def create_app(config, selenium=False):
    print('CREATE_APP starts Flask')
    app = Flask(__name__, static_folder='base/static')
    #app = Flask(__name__)
    print('CREATE_APP starts config')
    app.config.from_object(config)
    if selenium:
        app.config['LOGIN_DISABLED'] = True
    print('CREATE_APP starts register extensions')
    register_extensions(app)
    print('CREATE_APP starts blueprints')
    register_blueprints(app)
    print('CREATE_APP starts database')
    configure_database(app)
    print('CREATE_APP starts logs')
    configure_logs(app)
    print('CREATE_APP starts apply themes')
    apply_themes(app)
    print('CREATE_APP returning')
    return app
