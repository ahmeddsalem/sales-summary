# GitHub Assignment - Commands to Run in VS Code

Open the `github-assignment` folder in VS Code (File > Open Folder), then open the
terminal with Ctrl + ` and run the commands below in order.
Take a screenshot of the terminal after each part if your TA wants proof.

## 0. One-time setup (only the first time on your computer)
```
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git --version
```

## 1. Create the repository
```
git init
git status
```

## 2. First commit
```
git add .
git status
git commit -m "Initial commit: add sales script, data and README"
git log --oneline
```

## 3. Make a change and commit it
Edit `README.md` (for example add a line under "What it does"), then:
```
git status
git diff
git add README.md
git commit -m "Update README with more details"
```

## 4. Branching
```
git branch
git checkout -b feature/total-sales
```
Add this function at the bottom of `sales_summary.py` (above the `if __name__` block is fine):
```python
def grand_total(rows):
    return sum(float(r["amount"]) for r in rows)
```
Then:
```
git add sales_summary.py
git commit -m "Add grand_total function"
```

## 5. Merge the branch
```
git checkout main
git merge feature/total-sales
git log --oneline --graph
git branch -d feature/total-sales
```
If your default branch is called `master`, use `master` instead of `main`
(or rename it with `git branch -M main`).

## 6. Push to GitHub
1. On github.com click **New repository**, name it `sales-summary`, leave it empty
   (no README, no .gitignore), and click **Create repository**.
2. Copy your repository URL, then run:
```
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sales-summary.git
git remote -v
git push -u origin main
```
GitHub will ask you to sign in (browser popup or a Personal Access Token as the password).

## 7. Pull and clone
```
git pull origin main
cd ..
git clone https://github.com/YOUR-USERNAME/sales-summary.git sales-summary-copy
```

## Quick reference
| Command | What it does |
|---|---|
| `git init` | Start a new repository |
| `git status` | Show changed / staged files |
| `git add <file>` / `git add .` | Stage changes |
| `git commit -m "msg"` | Save a snapshot |
| `git log --oneline` | Show commit history |
| `git diff` | Show unstaged changes |
| `git branch` | List branches |
| `git checkout -b <name>` | Create and switch to a branch |
| `git merge <name>` | Merge a branch into the current one |
| `git remote add origin <url>` | Link to GitHub |
| `git push -u origin main` | Upload commits |
| `git pull` | Download and merge remote changes |
| `git clone <url>` | Copy a remote repository |

## What to send your TA on Teams
- Link to your GitHub repository
- A screenshot of `git log --oneline --graph` in the VS Code terminal
