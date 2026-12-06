# CS480A7-Project
Newest Version is available at https://github.com/NotMatsui/CS480A7-Project

## Local Setup
First export your github token as a enviroment variable
run main.py
run bot_detection.py
run clean.py
run independent.py
run derived.py
run graphs.py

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

#### Derived also is in charge of making the final analysis ready dataset which it does the following for us:
- Creates analysis_ready.csv which is the jsonl version of the csv file
- Creates final_analysis-dataset.csv this is the flat table csv for our final dataset
- Creates the following csv's to support the final dataset:
- comments.csv which is one row per PR commen. Covers for n_comments and relates by PR number
- reviews.csv which is one row per review and covers for n_reviews and relates by PR number
- review_comments.csv which is one row per inline review comment and covers for n_review_comments and relates by PR number
- commits.csv which is one row per commit and covers for n_commits and relates by PR number
- feedback_delays.csv which is one row oer feedback delay and covers for feedback_delay_comments and feedback_delay_reviews and relates by PR number

# Graph Generation
works on Python 3.9
Make sure to have run all other functions before graphs.py to have accurate graphs
run "python graphs.py"
- The script loads analysis_ready.csv and then generates twelve graphs examining relationships between pull request characteristics and feedback measures
- Pull Request Characteristics include: code churn, weekday, and change scope
- Feedback measurements include: Comment-to-commit time, review-to-commit time, time to first human response, and commit-to-reivew time
- Scatter plots to visualize relationships between pull request characteristics and feedback
- Median trend lines to illustrate general patterns while reducing the influence of extreme values
- Full-scale and zoomed versions to make highly skewed distributions easier to examine


Artifacts retrieved: 66,504

After observation-period filter: 61446

After exclusions: 53,633

Final observations: 53,633

Validation Sample:
Time Calculation Validation sample: 20
RABBIT-ng Validation sample: 344

Observations used in the analysis: 
Time Calculation Observation: 4 which is time between commits, reviews, comments, and the opening of a PR
