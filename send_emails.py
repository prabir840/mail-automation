import csv
import sys
import time
import os
import urllib.parse
from playwright.sync_api import sync_playwright

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(SCRIPT_DIR, "contacts.csv")

def validate_csv(filepath):
    """Reads and validates the contacts CSV file."""
    valid_contacts = []
    if not os.path.exists(filepath):
        print(f"Error: CSV file '{filepath}' not found.")
        sys.exit(1)
        
    with open(filepath, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or 'Name' not in reader.fieldnames or 'Email' not in reader.fieldnames:
            print("Error: CSV must contain 'Name' and 'Email' columns.")
            sys.exit(1)
            
        for row_num, row in enumerate(reader, start=2):
            name = row.get('Name', '').strip()
            email = row.get('Email', '').strip()
            if name and email and '@' in email:
                valid_contacts.append({'Name': name, 'Email': email})
            else:
                print(f"Warning: Skipping invalid row {row_num} -> {row}")
                
    return valid_contacts

def run_automation(test_mode=False):
    print("Reading and validating CSV...")
    contacts = validate_csv(CSV_PATH)
    if not contacts:
        print("No valid contacts found. Exiting.")
        return

    print(f"Found {len(contacts)} valid contacts.")
    
    with sync_playwright() as p:
        print("Launching browser...")
        # Using a standard browser instance
        browser = p.chromium.launch(headless=False, args=['--disable-blink-features=AutomationControlled'])
        context = browser.new_context()
        page = context.new_page()
        
        print("Opening Gmail...")
        page.goto('https://mail.google.com')
        
        if test_mode:
            print("[TEST MODE] Skipping login wait.")
        else:
            print("\n" + "="*60)
            print("ACTION REQUIRED: Please log in to your Google Account.")
            print("The script is waiting for you to reach the Gmail Inbox.")
            print("="*60 + "\n")
            
            # Wait for inbox URL indicating successful login
            try:
                page.wait_for_url("**/#inbox*", timeout=300000) # Wait up to 5 minutes
            except Exception as e:
                print("Timeout or error waiting for Gmail Inbox. Exiting.")
                return
            
            print("Login detected successfully! Starting email generation...")
        
        for idx, contact in enumerate(contacts, 1):
            name = contact['Name']
            email = contact['Email']
            subject = "EDL Coding Round"
            body = f"Hi {name}\n\nWelcome to EDL Coding Round"
            
            print(f"\n[{idx}/{len(contacts)}] Preparing email for {name} ({email})...")
            
            # URL encode subject and body
            encoded_subject = urllib.parse.quote(subject)
            encoded_body = urllib.parse.quote(body)
            
            # Use Gmail's standalone compose URL for maximum reliability
            compose_url = f"https://mail.google.com/mail/u/0/?view=cm&fs=1&to={email}&su={encoded_subject}&body={encoded_body}"
            page.goto(compose_url)
            
            # Wait for the send button to appear (meaning the compose view is ready)
            try:
                send_button = page.locator('div[role="button"][aria-label^="Send"]').first
                send_button.wait_for(state="visible", timeout=15000)
            except:
                print(f"Failed to load compose window for {name}. Skipping.")
                continue
            
            print(f"Fields populated for {name}.")
            
            if test_mode:
                print(f"[TEST MODE] Would ask for confirmation and send to {email}.")
                continue
                
            # Ask for user confirmation
            while True:
                choice = input(f"Send this email to {name}? (y/n): ").strip().lower()
                if choice in ['y', 'yes', 'n', 'no']:
                    break
                print("Invalid input. Please enter 'y' or 'n'.")
                
            if choice in ['y', 'yes']:
                print(f"Sending email to {name}...")
                send_button.click()
                
                # Wait for the email to be sent
                try:
                    page.wait_for_selector('span:has-text("Message sent")', timeout=10000)
                    print("✓ Email sent successfully.")
                except:
                    print("Warning: Send clicked, but 'Message sent' confirmation was not detected.")
            else:
                print(f"Skipping email to {name}.")
            
            # Small delay between emails
            time.sleep(1)
            
        print("\nAll emails processed successfully!")
        
        if not test_mode:
            print("Closing browser in 3 seconds...")
            time.sleep(3)
            
        browser.close()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Gmail Automation Script")
    parser.add_argument('--test-mode', action='store_true', help="Run without requiring manual login (for validation)")
    args = parser.parse_args()
    
    run_automation(test_mode=args.test_mode)
