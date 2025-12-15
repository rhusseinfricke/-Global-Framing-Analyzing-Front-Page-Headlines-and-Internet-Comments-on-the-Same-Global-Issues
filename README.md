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

**RELATED WORK**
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



