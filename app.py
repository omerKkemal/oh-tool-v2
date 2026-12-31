"# -*- coding: utf-8 -*-"
"""
SpecterPanel - A Flask-based Web Application
This application serves as a web interface for managing and monitoring various tasks.
It includes features for handling API requests, managing targets, and providing a user interface.
It is designed to be modular, allowing for easy extension and customization.
This file is the entry point for the application.
It initializes the Flask application, sets up configurations, and registers blueprints for different views.
It also creates the necessary database tables if they do not exist.
"""


from datetime import timedelta

from flask import Flask

from utility.setting import Setting
from view.view import view
from view.web_terminal import web_terminal
from view.botNet_manager import botNet_manager
from view.code_injection_panel import code_injection_panel
from view.user_setting import user_setting
from view.public import public
from api.api import api
from evet.event import event
from db.mange_db import _create_engine, create_all_db_tables, admin_acount

# Create all tables in the database
print(create_all_db_tables(_create_engine()))
print(admin_acount())  # Ensure the admin account is created

config = Setting()
config.setting_var()

app = Flask(__name__)

app.secret_key = config.SECRAT_KEY
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

@app.context_processor
def inject_config():
    return dict(config=config)

# Register blueprints for different views
app.register_blueprint(view)
app.register_blueprint(web_terminal)
app.register_blueprint(botNet_manager)
app.register_blueprint(code_injection_panel)
app.register_blueprint(user_setting)
app.register_blueprint(api)
app.register_blueprint(public)
app.register_blueprint(event)

@app.after_request
def allow_iframe(response):
    response.headers.pop("X-Frame-Options", None)
    # List the exact parent origin(s) that will embed this iframe:
    response.headers["Content-Security-Policy"] = (
        "frame-ancestors 'self' https://omerk.pythonanywhere.com/ http://localhost:5000"
    )
    return response

# ui = FlaskUI(app=app, server="flask")


if __name__ == "__main__":
    # Run the Flask application
    # The debug mode is enabled for development purposes
    # In production, it is recommended to set debug=False
    # and use a proper WSGI server like Gunicorn or uWSGI.
    # The application will listen on all interfaces
    # and port 5000 by default.
    # To run the application, execute this script directly.
    # You can also set environment variables to configure the application.
    # For example, you can set FLASK_ENV=development to enable debug mode.
    # The application will automatically reload on code changes
    # when running in debug mode.
    # To access the application, open a web browser and navigate to http://localhost:5000
    # or http://<your-server-ip>:5000 if running on a remote server.
    # Make sure to install the required dependencies
    # by running `pip install -r requirements.txt` before starting the application.
    # This application is designed to be modular and extensible.
    # You can add new features by creating new blueprints
    # and registering them with the Flask application.
    # The application uses Flask's built-in development server,
    # which is suitable for development and testing purposes.
    # For production deployments, consider using a more robust server
    # like Gunicorn or uWSGI, and configure it to serve the application.
    # The application is structured to separate concerns,
    # with views, APIs, and events handled in different modules.
    # This makes it easier to maintain and extend the application.
    # The application is designed to be secure,
    # with a secret key set for session management.
    # Ensure that the secret key is kept confidential
    # and not exposed in version control systems.
    # The application can be customized by modifying the configuration settings
    # in the `utility.setting` module.
    # You can change settings like the secret key,
    # database connection details, and other application-specific configurations.
    # The application is built using Flask, a lightweight WSGI web application framework.
    # Flask is known for its simplicity and flexibility,
    # making it a popular choice for building web applications.
    # The application follows best practices for Flask development,
    # including using blueprints for modularity,
    # separating views, APIs, and events into different modules,
    # and using a configuration file for settings.
    # The application is designed to be easy to deploy and run,
    # with minimal dependencies and a straightforward structure.
    # To run the application, ensure you have Flask installed,
    # and then execute this script. The application will start
    # listening for incoming requests on the specified port.
    # You can access the application through a web browser
    # or use tools like curl `or Postman to interact with the APIs.
    # The application is intended to be a starting point
    # for building more complex web applications.
    app.run(debug=True) # Only call ui.run(), do not call app.run() separately
