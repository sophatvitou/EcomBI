# 👥 Adding Team Members to GitHub Repository

Your project is now live at: **https://github.com/sophatvitou/EcomBI**

Follow this guide to add your team members and set up proper permissions.

---

## 📌 Step-by-Step: Add Team Members

### Method 1: Via GitHub Web Interface (Recommended)

1. **Go to Your Repository Settings**
   - Navigate to https://github.com/sophatvitou/EcomBI
   - Click **⚙️ Settings** (top right)

2. **Go to Collaborators**
   - Left sidebar: **Collaborators and teams**
   - Or direct link: https://github.com/sophatvitou/EcomBI/settings/access

3. **Invite Team Members**
   - Click **Add people** button
   - Search by GitHub username
   - Select team member
   - Choose permission level (see below)
   - Click **Add [name] to this repository**

4. **They Will Receive an Invitation**
   - Sent to their email
   - They can accept in their GitHub account

---

## 🔐 Permission Levels Explained

| Role | Can Push | Can Merge PR | Can Manage Teams | Best For |
|------|----------|-------------|------------------|----------|
| **Read** | ❌ No | ❌ No | ❌ No | Documentation viewers, consultants |
| **Triage** | ❌ No | ✅ Yes | ❌ No | Issue managers, QA testers |
| **Write** | ✅ Yes | ❌ No | ❌ No | Developers (standard role) |
| **Maintain** | ✅ Yes | ✅ Yes | ✅ Yes | Senior dev, tech lead |
| **Admin** | ✅ Yes | ✅ Yes | ✅ Yes | Project owner |

### Recommended Setup for Your Team

```
You (Project Lead)
├── Permission: Admin
│
├── Senior Developer / Tech Lead
│   └── Permission: Maintain
│
└── Team Members (Developers)
    └── Permission: Write (can push & create PRs)
```

---

## 📋 Team Member Checklist

Once you've added a team member, share this with them:

- [ ] Accept the GitHub invitation email
- [ ] Clone the repository:
  ```bash
  git clone git@github.com:sophatvitou/EcomBI.git
  cd EcomBI/data-eng-project
  ```

- [ ] Read the documentation:
  - `README.md` - Project overview
  - `SETUP.md` - Quick setup guide (⭐ START HERE)
  - `CONTRIBUTING.md` - Development guidelines
  - `CODE_OF_CONDUCT.md` - Team expectations

- [ ] Set up their environment:
  ```bash
  cp .env.example .env
  docker-compose up -d
  ```

- [ ] Verify everything works:
  - Airflow: http://localhost:8080 (airflow/airflow)
  - Dashboard: http://localhost:8501
  - API Docs: http://localhost:8000/docs

---

## 💬 Viewing Team Members

### On GitHub Website

1. Go to **Settings** → **Collaborators and teams**
2. See all members and their permission levels
3. Can remove members here too

### On Command Line

```bash
# View all team members with permissions
curl -H "Authorization: token YOUR_TOKEN" \
  https://api.github.com/repos/sophatvitou/EcomBI/collaborators
```

---

## 🔑 Managing Access

### Revoking Access

1. Go to **Settings** → **Collaborators**
2. Find the member
3. Click the **🗑️ trash icon**
4. Confirm removal

### Changing Permissions

1. Go to **Settings** → **Collaborators**
2. Find the member
3. Click their permission level
4. Select new permission
5. Save changes

---

## 🛡️ Best Practices

### Security
- ✅ Use SSH keys for authentication (`git@github.com:...`)
- ✅ Never commit `.env` file (use `.env.example` instead)
- ✅ Use branch protection rules (Settings → Branches)
- ✅ Require PR reviews before merge

### Collaboration
- ✅ Assign issues to team members
- ✅ Use project boards for task tracking
- ✅ Document decisions in PR discussions
- ✅ Keep `CHANGELOG.md` updated

---

## 📊 Set Up Branch Protection (Optional but Recommended)

### Enable Main Branch Protection

1. Go to **Settings** → **Branches**
2. Under "Branch protection rules" → **Add rule**
3. Set pattern to: `main`
4. Enable:
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass
   - ✅ Require branches to be up to date

This prevents accidental direct pushes to main!

---

## 🎯 Quick Reference

| Task | How |
|------|-----|
| Add member | Settings → Collaborators → Add people |
| Remove member | Settings → Collaborators → Trash icon |
| Change permission | Settings → Collaborators → Click role |
| View members | Settings → Collaborators |
| Invite via email | Use GitHub's built-in invitation system |

---

## ❓ Common Questions

**Q: Can I create teams?**  
A: Yes! On GitHub Pro/Org accounts. Go to Settings → Teams.

**Q: How do I see who has access?**  
A: Settings → Collaborators shows all members and roles.

**Q: Can I undo a removal?**  
A: Yes, just re-invite them. They'll need to accept again.

**Q: What if they lose access?**  
A: Make sure they accepted the invitation in their email.

---

## 🚀 Your Repository is Ready!

**Repository URL**: https://github.com/sophatvitou/EcomBI

**What's Included in Push**:
- ✅ Complete project source code
- ✅ Docker configuration
- ✅ Data pipeline (Airflow DAGs)
- ✅ Data transformations (dbt)
- ✅ Analytics dashboard (Streamlit)
- ✅ API server (FastAPI)
- ✅ ML pipeline
- ✅ Professional documentation
- ✅ Contributing guidelines
- ✅ Setup instructions for team

**What's Excluded** (Protected):
- ❌ `.env` file (credentials)
- ❌ Logs directory
- ❌ Cache files
- ❌ Virtual environments

---

**Next Step**: Start adding your team members! 🎉

For questions, check the GitHub documentation:
https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository
