# 🚀 GitHub Upload Guide
## How to Push This Project to Your GitHub Portfolio

Follow these steps exactly to get the project live on GitHub.

---

## STEP 1 — Create a New GitHub Repository

1. Go to **https://github.com** and sign in
2. Click the **"+"** icon (top-right corner) → **"New repository"**
3. Fill in:
   - **Repository name:** `diabetes-risk-stratification`
   - **Description:** `Public health analytics case study: Standard American Diet & Diabetes Risk — CDC BRFSS Data`
   - **Visibility:** Public (so recruiters can see it)
   - ✅ Check **"Add a README file"** → **NO** (we already have one)
   - ✅ Check **"Add .gitignore"** → **NO** (we'll add our own)
4. Click **"Create repository"**
5. **Copy the repository URL** — it will look like:
   `https://github.com/YOUR_USERNAME/diabetes-risk-stratification.git`

---

## STEP 2 — Set Up Git Locally

Open your **terminal** (Mac/Linux) or **Command Prompt / Git Bash** (Windows).

### Check if Git is installed:
```bash
git --version
```
If not installed → download from https://git-scm.com/downloads

### Set your identity (first-time only):
```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

---

## STEP 3 — Initialize and Link Your Project

Navigate to your project folder:
```bash
cd path/to/diabetes-risk-project
```

Initialize Git and connect to GitHub:
```bash
git init
git remote add origin https://github.com/YOUR_USERNAME/diabetes-risk-stratification.git
```

---

## STEP 4 — Create a .gitignore File

Run this command to create the file:
```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*.egg-info/
.env
venv/
.venv/

# Data files (too large for GitHub — download separately from Kaggle)
data/*.csv
data/*.xlsx

# Keep the outputs folder (charts go here)
!outputs/

# OS files
.DS_Store
Thumbs.db
EOF
```

> ⚠️ **Important:** The raw CSV data file is excluded from Git (it's too large and requires Kaggle agreement). Your charts in `/outputs/` ARE included so they display in the README.

---

## STEP 5 — Stage and Commit All Files

```bash
# Stage everything
git add .

# Verify what's being committed
git status

# Commit with a descriptive message
git commit -m "Initial commit: CDC BRFSS diabetes risk stratification pipeline"
```

---

## STEP 6 — Push to GitHub

```bash
git branch -M main
git push -u origin main
```

You'll be prompted for your GitHub credentials. If you have 2FA enabled, use a **Personal Access Token** instead of your password:
- Go to GitHub → Settings → Developer settings → Personal access tokens → Generate new token
- Give it `repo` scope → copy the token → paste it as your password

---

## STEP 7 — Verify Your README Looks Correct

1. Go to `https://github.com/YOUR_USERNAME/diabetes-risk-stratification`
2. Scroll down — you should see the full README with both charts embedded
3. If charts don't show: make sure the `/outputs/` PNG files were committed (run `git status` to check)

---

## STEP 8 — Future Updates (Ongoing Workflow)

Whenever you make changes:
```bash
git add .
git commit -m "Brief description of what changed"
git push
```

---

## Troubleshooting

**"Permission denied" when pushing:**
→ Use a Personal Access Token (see Step 6 above)

**Charts not showing in README:**
→ Run `git add outputs/` then `git commit -m "add charts"` then `git push`

**"fatal: remote origin already exists":**
→ Run `git remote set-url origin https://github.com/YOUR_USERNAME/diabetes-risk-stratification.git`

**Large file error:**
→ Make sure `.gitignore` is excluding your CSV data files

---

## After Upload — Portfolio Tips

- **Pin this repo** on your GitHub profile (Profile page → "Customize your pins")
- **Add topics** to the repo: `python`, `data-science`, `public-health`, `machine-learning`, `cdc`, `diabetes`, `seaborn`
- **Share the link** as: `github.com/YOUR_USERNAME/diabetes-risk-stratification`
