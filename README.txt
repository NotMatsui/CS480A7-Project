# CS480A7-Project

## Local Setup
First export your github token as a enviroment variable
run main.py
run bot_detection.py
run clean.py
run independent.py
run derived.py

## Ssh'd to lab machine setup
- in project root run pip install python-dotenv
- create a file named ".env" in the project folder
- add the line GITHUB_TOKEN = your_github_token_here to it

## Cleaning the data
#### First need to install necessary packages
- pip install rabbit-ng pandas
- Works on Python 3.13.7
#### run python bot_detection.py
- This will produce detected_bots.txt
#### Next, run python clean.py
- This will use the results of detected_bots.txt and clean other factors of the data

## Adding independent Variables
works on python 3.14.3
run "python independent.py"

## Derived Variables
works on python 3.9.25
run "python derived.py"

Artifacts retrieved: 66,504

After observation-period filter: 61446

After exclusions: 53,633

Final observations: 53,633