#!/usr/bin/env python3
"""
Gmail Unread Count Script
Gets the total number of unread emails in a Gmail account
"""

import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    import pickle
except ImportError:
    print("ERROR: Required Google API libraries not installed.")
    print("Install them with: pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib")
    sys.exit(1)

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    """Get Gmail API service instance"""
    creds = None
    token_path = Path(__file__).parent / 'token.pickle'
    credentials_path = Path(__file__).parent / 'credentials.json'

    # The file token.pickle stores the user's access and refresh tokens
    if token_path.exists():
        with open(token_path, 'rb') as token:
            creds = pickle.load(token)

    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                print(f"ERROR: credentials.json not found at {credentials_path}")
                print("\nTo use this script:")
                print("1. Go to https://console.cloud.google.com/")
                print("2. Create a new project or select existing one")
                print("3. Enable Gmail API")
                print("4. Create OAuth 2.0 credentials (Desktop application)")
                print("5. Download the credentials.json file")
                print(f"6. Place it at {credentials_path}")
                sys.exit(1)

            flow = InstalledAppFlow.from_client_secrets_file(
                str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

    return build('gmail', 'v1', credentials=creds)

def get_unread_count():
    """Get total count of unread emails"""
    try:
        service = get_gmail_service()

        # Get user's Gmail profile which includes the total unread count
        profile = service.users().getProfile(userId='me').execute()

        # Get the total message count and threads count
        total_messages = profile.get('messagesTotal', 0)
        total_threads = profile.get('threadsTotal', 0)
        email_address = profile.get('emailAddress', 'Unknown')

        print(f"\n{'='*60}")
        print(f"Gmail Account: {email_address}")
        print(f"{'='*60}")

        # Get unread count using labels
        # The UNREAD label contains the count of unread messages
        labels_response = service.users().labels().list(userId='me').execute()
        labels = labels_response.get('labels', [])

        unread_count = 0
        inbox_count = 0

        for label in labels:
            if label['id'] == 'UNREAD':
                unread_count = label.get('messagesUnread', 0)
            elif label['id'] == 'INBOX':
                inbox_count = label.get('messagesTotal', 0)

        print(f"\nTotal Messages: {total_messages:,}")
        print(f"Total Threads: {total_threads:,}")
        print(f"Inbox Messages: {inbox_count:,}")
        print(f"\n{'*'*60}")
        print(f"TOTAL UNREAD EMAILS: {unread_count:,}")
        print(f"{'*'*60}\n")

        # Get a more detailed breakdown
        print("\nDetailed Label Breakdown:")
        print(f"{'Label Name':<30} {'Total':<15} {'Unread':<15}")
        print("-" * 60)

        # Filter for common labels and sort by unread count
        important_labels = []
        for label in labels:
            label_name = label.get('name', '')
            messages_total = label.get('messagesTotal', 0)
            messages_unread = label.get('messagesUnread', 0)

            # Only show labels with unread messages
            if messages_unread > 0:
                important_labels.append({
                    'name': label_name,
                    'total': messages_total,
                    'unread': messages_unread
                })

        # Sort by unread count (descending)
        important_labels.sort(key=lambda x: x['unread'], reverse=True)

        for label_info in important_labels[:20]:  # Show top 20
            print(f"{label_info['name']:<30} {label_info['total']:<15,} {label_info['unread']:<15,}")

        return unread_count

    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def main():
    """Main function"""
    print("\n🔍 Fetching Gmail unread count...\n")
    count = get_unread_count()

    if count is not None:
        print(f"\n✅ Successfully retrieved unread count: {count:,}")
        return 0
    else:
        print("\n❌ Failed to retrieve unread count")
        return 1

if __name__ == '__main__':
    sys.exit(main())
