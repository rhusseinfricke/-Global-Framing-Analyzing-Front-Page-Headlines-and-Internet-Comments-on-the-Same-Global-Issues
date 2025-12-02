**Global Framing: Analyzing Front-Page Headlines and Internet Comments on the same Global Issues**

**WORKFLOW GUIDELINES TO KEEP MAIN CLEAN**
Guidelines supported by @model{chatgpt-5.1}

1. Clone the repository to local machine
git clone <repo-url>
cd global-framing-project

2. Always start make sure local main is up to date before starting a new branch
git checkout main
git pull origin main

3. Create a new branch
git checkout -b readme-update
git checkout -b spanish-preprocessor-bugfix

4. Modify code
   
5. Stage and commit changes with meaningful commit message
git add <file-path> # to stage
git commit -m "Added guidelines for download" # to commit

6. Push your branch to GitHub
git push -u origin <branch-name>

7. Create a Pull Request (PR)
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



