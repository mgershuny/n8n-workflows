# Gmail Unread Count Script

This script retrieves the total number of unread emails from a Gmail account using the Gmail API.

## Features

- Gets total unread email count across entire Gmail account
- Shows detailed breakdown by label
- Displays account statistics (total messages, threads, etc.)
- Supports OAuth 2.0 authentication with token caching

## Prerequisites

1. Python 3.9 or higher
2. Google Cloud Project with Gmail API enabled
3. OAuth 2.0 credentials (credentials.json)

## Setup

### 1. Install Dependencies

From the root of the n8n-workflows repository:

```bash
pip install -r requirements.txt
```

Or install just the Gmail API dependencies:

```bash
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### 2. Create Google Cloud Project and Enable Gmail API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Gmail API:
   - Go to "APIs & Services" > "Library"
   - Search for "Gmail API"
   - Click "Enable"

### 3. Create OAuth 2.0 Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Select "Desktop application" as the application type
4. Name it (e.g., "Gmail Unread Counter")
5. Click "Create"
6. Download the credentials JSON file
7. Rename it to `credentials.json`
8. Place it in the `scripts/` directory: `/home/user/n8n-workflows/scripts/credentials.json`

### 4. First Run - OAuth Authorization

On the first run, the script will:
1. Open a browser window for Google authentication
2. Ask you to sign in to your Gmail account
3. Request permission to read your emails
4. Save the authorization token to `token.pickle` for future use

## Usage

```bash
# Run from the scripts directory
cd /home/user/n8n-workflows/scripts
python3 gmail_unread_count.py

# Or run from anywhere
python3 /home/user/n8n-workflows/scripts/gmail_unread_count.py
```

## Output Example

```
🔍 Fetching Gmail unread count...

============================================================
Gmail Account: your.email@gmail.com
============================================================

Total Messages: 15,234
Total Threads: 8,567
Inbox Messages: 3,421

************************************************************
TOTAL UNREAD EMAILS: 247
************************************************************

Detailed Label Breakdown:
Label Name                     Total           Unread
------------------------------------------------------------
INBOX                          3,421           145
Important                      892             45
Work/Projects                  567             32
Personal                       234             25

✅ Successfully retrieved unread count: 247
```

## How It Works

The script uses the Gmail API to:

1. Authenticate using OAuth 2.0
2. Get the user's Gmail profile information
3. Retrieve label statistics including the UNREAD label
4. Display total unread count and breakdown by label

## Troubleshooting

### "credentials.json not found" Error

Make sure you've downloaded the OAuth 2.0 credentials from Google Cloud Console and placed them in the `scripts/` directory.

### "Module not found" Error

Install the required dependencies:
```bash
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Authentication Issues

If you need to re-authenticate:
1. Delete the `token.pickle` file in the `scripts/` directory
2. Run the script again
3. Complete the OAuth flow in the browser

### API Quota Exceeded

The Gmail API has usage quotas. If you hit the limit:
- Wait for the quota to reset (usually daily)
- Check your quota usage in Google Cloud Console
- Request a quota increase if needed

## Security Notes

- The `credentials.json` file contains sensitive OAuth client information
- The `token.pickle` file contains your access tokens
- Both files are excluded from git via `.gitignore`
- Never commit these files to version control
- Keep these files secure and private

## Files Created

- `scripts/gmail_unread_count.py` - Main script
- `scripts/credentials.json` - OAuth credentials (you provide this)
- `scripts/token.pickle` - Cached OAuth tokens (auto-generated)

## API Reference

- [Gmail API Documentation](https://developers.google.com/gmail/api)
- [Python Quickstart](https://developers.google.com/gmail/api/quickstart/python)
- [Labels Reference](https://developers.google.com/gmail/api/v1/reference/users/labels)
