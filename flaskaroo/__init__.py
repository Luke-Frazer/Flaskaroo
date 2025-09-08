import os
from flask import Flask
from . import db, auth, blog

# flaskaroo application factory function
def create_app(test_config=None):
  # create and configure the app
  app = Flask(__name__, instance_relative_config=True)
  app.config.from_mapping(
      SECRET_KEY='dev',
      DATABASE=os.path.join(app.instance_path, 'flaskaroo.sqlite'),
  )

  if test_config is None:
    # load the instance config, if it exists, when not testing
    app.config.from_pyfile('config.py', silent=True)
  else:
    # load the test config if passed in
    app.config.from_mapping(test_config)

  # ensure the instance folder exists
  try:
    os.makedirs(app.instance_path)
  except OSError:
    pass

  # setup db
  db.init_app(app)
  app.register_blueprint(auth.blueprint)
  app.register_blueprint(blog.blueprint)
  # referencing url_for('index') will use the '/' endpoint
  app.add_url_rule('/', endpoint='index')

  return app
