import sqlite3
from datetime import datetime

import click
from flask import current_app, g

# initialize the flaskaroo application
def init_app(app):
  app.teardown_appcontext(close_db)
  app.cli.add_command(init_db_command)

# retrieves the sqllite database if there is no active db
def get_db():
  if 'db' not in g:
    g.db = sqlite3.connect(
        current_app.config['DATABASE'],
        detect_types=sqlite3.PARSE_DECLTYPES
    )
    g.db.row_factory = sqlite3.Row

  return g.db

# removes the active db from the connected database config
def close_db(e=None):
  db = g.pop('db', None)

  # make sure to only close a valid db connection
  if db is not None:
    db.close()

# initializes the db using the sql schema

def init_db():
  db = get_db()
  with current_app.open_resource('schema.sql') as schema:
    db.executescript(schema.read().decode('utf-8'))

# configure the initialization cli command
@click.command('init-db')
def init_db_command():
  """Clear the existing data and create new tables."""
  init_db()
  click.echo('Initialized the database.')


# set the current time in timestamp
sqlite3.register_converter(
    "timestamp", lambda timestamp: datetime.fromisoformat(timestamp.decode())
)
