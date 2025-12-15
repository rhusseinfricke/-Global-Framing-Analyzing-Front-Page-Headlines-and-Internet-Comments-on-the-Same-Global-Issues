**Global Framing: Analyzing Front-Page Headlines on COVID-19**



**Team Members: Reem Hussein-Fricke, Saika Nashita Syed, Anastasia Kelly, Sharanya Atluri**

**NLP Problem**
Given a current major event, domestically and around the globe, media outlets are quick to
publicize the event and the public opinion quickly kicks in. This public sentiment varies at the
onset of the event and may fluctuate for its duration. However, do all countries around the world
report the same event concurrently? How consistent is global reporting itself? Do international
and domestic outlets present the same story concurrently, and in the same tone? Moreover, when
the same event is shared across countries, does the public respond with similar sentiment, or do
regional and cultural factors shape distinct emotional reactions?
This project seeks to answer these questions through a dual analysis of media framing and public
sentiment, exploring how news headlines and media commentary diverge or align across
countries for key global issues.

**OBJECTIVES**
Objective 1: Quantify linguistic differences between global and domestic media outlets by
analyzing front-page headlines for parallel events. Both current and historical topics will be
considered.
Objective 2: Conduct sentiment analysis of grassroots discourse, specifically, comments from
online news articles, Reddit threads, and social media posts–to compare public tone with news
framing.

**TOPICS OF FOCUS**
i. International & Domestic Conflicts
ii. Climate Policy & Environmental Reporting
iii. Artificial Intelligence (innovation, ethics, and regulation)
RELATED WORK
Prior studies have established strong foundations for sentiment and framing analysis. Card et al.
(2015) introduced the Media Frames Corpus to model how linguistic framing shapes public
perception. Recent studies, such as “Recognizing Contextual Polarity in Phrase-Level Sentiment
Analysis” and “XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and
Beyond,” demonstrate the effectiveness of transformer-based sentiment models in multilingual
and social media contexts. Our project extends this work by creating a web-scraped,
cross-cultural dataset that captures both media language and public sentiment surrounding the
same global issues, with a multilingual approach. Our project also will ideally be able to identify
related sentiment across different registers, i.e., identify that both a formal news article and
informal comment on social media signal the same sentiment.

https://aclanthology.org/P15-2072.pdf
Recognizing Contextual Polarity in Phrase-Level Sentiment Analysis
XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond
Datasets
We plan to utilize front pages/headlines of major international news outlets (e.g., BBC, Al
Jazeera, Fox news, Daily Star) using the Python library BeautifulSoup to parse HTML and
extract headline text, publication date, and source. To capture public discourse, we will employ
snscrape to collect public comments and discussions from different social media platforms, such
as X, YouTube comments, reddit threads as well as directly from the comments section of the
news post. The resulting dataset will include text content, timestamp, region, and topic, stored in
structured CSV or JSON format for downstream analysis. We will track change in sentiment over
time comparing reactions when headlines initially break vs. a later point in the timeline as
discourse evolves?
Methodology
Our methodology follows a four-stage NLP pipeline:
I. Preprocessing: All text will be preprocessed by removing punctuation, and stopwords,
followed by tokenization and lemmatization to ensure that it is consistent.
A. One factor to consider in preprocessing is whether we want to remove HTML
data that may indicate a header or page title. This kind of data may be highly
relevant when analyzing news article front pages.
II. Headline Analysis: We will then analyze headline framing by computing TF-IDF features
etc.
III. Comment Analysis: We will apply similar models to user comments to classify polarity
and emotional tone, aggregating results by topic and region.
IV . Comparative Analysis: Finally, we will compare the average sentiment of headlines and
comments, using correlation and visualization techniques (scatterplots and world
heatmaps) to identify alignment or divergence between media tone and public response.
This process will allow us to measure whether emotionally charged or polarized reporting
correlates with more extreme public sentiment online.
Performance Evaluation
We will evaluate model performance using standard text-classification metrics such as accuracy,
and correlation coefficients to quantify relationships between media tone and audience response.
Visualization tools will highlight cross-regional trends and intensity differences. We expect to
observe systematic variations in framing, some outlets emphasizing emotional or polarized
language and corresponding shifts in audience sentiment. Ultimately, this analysis will reveal
how linguistic framing and online public opinion interact across global contexts.
Expected Outcome
This project will produce a novel, web-scraped dataset linking global media headlines and public
sentiment, accompanied by a reproducible Python pipeline for analysis. We anticipate
uncovering meaningful cross-cultural differences in media tone and public response, providing
both technical insights in sentiment modeling and broader implications for understanding how
news framing shapes collective perception worldwide.

**WORKFLOW GUIDELINES TO KEEP MAIN CLEAN**
Guidelines supported by @model{chatgpt-5.1}

1. Clone the repository to your local machine
```bash
git clone <repo-url>
cd global-framing-project
```

2. Always start by making sure your local main is up to date before starting a new branch
```bash
git checkout main
git pull origin main
```

3. Create a new branch
```bash
git checkout -b readme-update
git checkout -b spanish-preprocessor-bugfix
```

4. Modify your code
   
5. Stage and commit changes with meaningful commit message
git add <file-path> # to stage
git commit -m "Added guidelines for download" # to commit

6. Push your branch to GitHub
git push -u origin <branch-name>

7. Create a Pull Request 
- Go to GitHub
- Select your branch
- Click Compare & pull request.
- Assign reviewer
- Describe your changes
- Submit the PR.
- After approval, merge into main.
  
8. If main changes while you’re working
- git checkout main
- git pull origin main
- git checkout <your-branch-name>
- git merge main
- Resolve any merge conflicts, then commit and push.
 
9. Cleaning up
Once your branch is merged:
git branch -d <branch-name>        # delete local branch
git push origin --delete <branch-name>  # delete remote branch



