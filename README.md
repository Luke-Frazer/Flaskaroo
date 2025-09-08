# Flaskaroo
Python Crud application with Flask and SqlLite

# Overview
Super basic Crud application with SqlLite as the database.
Wanted something that I can use to mess around with CI/CD tools.
This app is simple, scalable, and can be added onto in future updates.

## What is it?
Simple self-hosted blog site where users can register and log into their own accounts.
Once logged in, users have their own sessions and can close the window, then open back up later without needing to log back in.
Users can create, modify, and delete their posts.
All posts are viewable to all users, with only a user's own posts being modifiable or deletable. 

# Installation and Running
Clone this repository:
```shell
git clone <Flaskaroo_url.git>
cd Flaskaroo
```

Install dependencies within virtual environment:
```shell
python -m venv .venv
./.venv/Scripts/activate # use .ps1 file for powershell or .bat file for cmd (other options in Scripts folder)
pip install -r requirements.txt
```

Launch the Flask application locally:
```shell
Flask --app flaskaroo run # can append --debug for more logging
```

Visit the local Flaskaroo site.
By default this will be `http://127.0.0.1:5000/`