# GitHub Actions Setup Instructions

## Step-by-Step Guide to Deploy DESCO Balance Notifier

### Step 1: Create a GitHub Repository

1. Go to https://github.com and sign in
2. Click the **"+"** icon in top right → **"New repository"**
3. Repository name: `desco-balance-notifier`
4. Set to **Public** or **Private** (your choice)
5. Click **"Create repository"**

### Step 2: Upload Files to GitHub

You need to upload these files to your repository:

**Required Files:**
- `desco_balance_notifier.py`
- `.github/workflows/desco_notifier.yml`

**DO NOT upload `.env` file** - we'll use GitHub Secrets instead!

#### Option A: Using GitHub Web Interface (Easiest)

1. In your repository, click **"Add file"** → **"Upload files"**
2. Drag and drop `desco_balance_notifier.py`
3. Click **"Commit changes"**
4. Create folder structure:
   - Click **"Add file"** → **"Create new file"**
   - Type: `.github/workflows/desco_notifier.yml`
   - Copy the contents from `D:\.github\workflows\desco_notifier.yml`
   - Click **"Commit changes"**

#### Option B: Using Git Commands

```bash
cd D:\
git init
git add desco_balance_notifier.py
git add .github/workflows/desco_notifier.yml
git commit -m "Initial commit: DESCO Balance Notifier"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/desco-balance-notifier.git
git push -u origin main
```

### Step 3: Configure GitHub Secrets

GitHub Secrets store your sensitive credentials securely.

1. Go to your repository on GitHub
2. Click **"Settings"** tab
3. In left sidebar, click **"Secrets and variables"** → **"Actions"**
4. Click **"New repository secret"** for each secret below:

**Add these secrets:**

| Secret Name | Value |
|------------|-------|
| `ACCOUNT_NO` | `29415031` |
| `METER_NO` | `` (leave empty) |
| `SENDER_EMAIL` | `ikmunna1997@gmail.com` |
| `SENDER_PASSWORD` | `wgpnjvnyivojnuap` |
| `RECIPIENT_EMAIL` | `wpxmunna@gmail.com` |
| `SMTP_SERVER` | `smtp.gmail.com` |
| `SMTP_PORT` | `587` |

**How to add a secret:**
- Click **"New repository secret"**
- Name: Enter the secret name (e.g., `ACCOUNT_NO`)
- Secret: Enter the value (e.g., `29415031`)
- Click **"Add secret"**
- Repeat for all 7 secrets

### Step 4: Enable GitHub Actions

1. Go to the **"Actions"** tab in your repository
2. If prompted, click **"I understand my workflows, go ahead and enable them"**
3. You should see the workflow **"DESCO Balance Notifier"**

### Step 5: Test the Setup

**Manual Test:**
1. Go to **"Actions"** tab
2. Click on **"DESCO Balance Notifier"** workflow
3. Click **"Run workflow"** dropdown → **"Run workflow"**
4. Wait 30-60 seconds
5. Check your email at `wpxmunna@gmail.com`

### Step 6: Verify Scheduled Runs

**Schedule Details:**
- ✅ Runs at **11:59 AM** Bangladesh Time (05:59 UTC)
- ✅ Runs at **11:59 PM** Bangladesh Time (17:59 UTC)

**Check run history:**
1. Go to **"Actions"** tab
2. You'll see all past runs with timestamps
3. Click any run to see logs and status

### Troubleshooting

#### If email doesn't arrive:
- Check **Actions** tab → Click on the failed run
- Look at the logs for error messages
- Verify all GitHub Secrets are correct

#### If workflow doesn't run:
- GitHub Actions are disabled for private repos on free accounts by default
- Make repository public, OR
- Go to Settings → Actions → Enable workflows

#### To change schedule time:
- Edit `.github/workflows/desco_notifier.yml`
- Modify the cron schedule (uses UTC time)
- Bangladesh is UTC+6

### Time Zone Conversion

| Bangladesh Time | UTC Time | Cron Expression |
|----------------|----------|-----------------|
| 11:59 AM | 05:59 AM | `59 5 * * *` |
| 11:59 PM | 17:59 PM | `59 17 * * *` |

### Features

✅ **Automatic runs** - No manual intervention needed
✅ **Free forever** - GitHub Actions is free for public repos
✅ **Reliable** - Runs exactly on schedule
✅ **Secure** - Credentials stored as encrypted secrets
✅ **Logs** - View execution history anytime

### Monitoring

**To check if it's working:**
1. Check your email twice daily
2. Visit **Actions** tab to see run history
3. Green checkmark = Success
4. Red X = Failed (click to see error logs)

---

## Summary

After setup, your script will:
- Run automatically at 11:59 AM and 11:59 PM every day
- Fetch your DESCO balance
- Send email notification to wpxmunna@gmail.com
- Require ZERO maintenance!

**Need help?** Check the Actions logs or run workflow manually to test.
