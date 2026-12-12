import re

def email_sender(email):
  pattern = r'From:.*<(.+)>'
  return re.findall(pattern, email)[0]

def email_recipient(email):
  pattern = r'To:.*<(.+)>'
  return re.findall(pattern, email)[0]

def email_subject(email):
  pattern = r'Subject: (.+)'
  return re.findall(pattern, email)[0]

def email_body(email):
  pattern = r'\n\n([\s\S]+)'
  return re.findall(pattern, email)[0]


if __name__ == "__main__":
  with open('email.txt', 'r', encoding="utf-8") as file:
    email = file.read()

  print("Sender:", email_sender(email))
  print("Recipient:", email_recipient(email))
  print("Subject:", email_subject(email))
  print("Body:", email_body(email))

  