import emails

# wczytanie pliku email.txt
with open('email.txt', 'r', encoding='utf-8') as file:
    email_text = file.read()

# wyciąganie poszczególnych części wiadomości
sender = emails.email_sender(email_text)
recipient = emails.email_recipient(email_text)
subject = emails.email_subject(email_text)
body = emails.email_body(email_text)

# wyświetlenie wyników
print("Sender:", sender)
print("Recipient:", recipient)
print("Subject:", subject)
print("\nEmail body:\n")
print(body)