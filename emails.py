import re

def email_sender(email_text):
    # Szuka nadawcy w formacie "From: Name <email>"
    match = re.search(r'^From:.*<(.+?)>', email_text, re.MULTILINE)
    return match.group(1) if match else None

def email_recipient(email_text):
    # Szuka odbiorcy w formacie "To: Name <email>"
    match = re.search(r'^To:.*<(.+?)>', email_text, re.MULTILINE)
    return match.group(1) if match else None

def email_subject(email_text):
    # Szuka tematu w linii "Subject: ..."
    match = re.search(r'^Subject:\s*(.+)', email_text, re.MULTILINE)
    return match.group(1) if match else None

def email_body(email_text):
    # Ciało wiadomości zaczyna się po pierwszej pustej linii
    match = re.search(r'\r?\n\r?\n(.*)', email_text, re.DOTALL)
    return match.group(1).strip() if match else None
