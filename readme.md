# 📧 Python Email Sender

## Project Overview
This Python project allows you to send emails programmatically using the **SMTP protocol**. It supports sending simple plain-text emails using **Gmail’s SMTP server**. The project demonstrates Python **Object-Oriented Programming (OOP)**, email handling, and **secure credential management** with external files.

---

## ✨ Features
* Send emails via **Gmail SMTP server**
* Uses Python’s built-in **`smtplib`** and **`email`** modules
* **Object-oriented design** with a `Mailer` class
* Reads email address and password **securely from external text files**
* Sends basic **multipart messages** (plain text supported)

---

## 🛠️ Prerequisites
* **Python 3.x** installed
* **Gmail account** (You may need to enable "less secure app access" or use an **App Password** if 2FA is enabled.)
* `email.txt` file containing your Gmail address
* `password.txt` file containing your Gmail password or App Password

---

## ⚙️ Installation / Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd Python-Email-Sender
    ```

2.  **Create credential files:**
    * Create **`email.txt`** and **`password.txt`** in the project directory.
    * Add your **Gmail address** to `email.txt`.
    * Add your **password/App Password** to `password.txt`.

---

## 🚀 Usage

1.  Open the terminal in the project directory.

2.  **Run the script:**
    ```bash
    python email_sender.py
    ```

3.  Check the recipient inbox — the email will be delivered with the subject **"Test Email from Python"**.

---

## 🔬 Code Snippet (Core Logic)

This snippet illustrates the key steps for logging in and sending the email:

```python
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
# Assuming Mailer class handles credentials and server connection
# mail_obj = Mailer() 
# EMAIL_ADDRESS, EMAIL_PASSWORD = mail_obj.get_credentials()
# server = smtplib.SMTP('smtp.gmail.com', 587)
# server.starttls()

# Log in
server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

# Create the message
msg = MIMEMultipart()
msg['From'] = EMAIL_ADDRESS
msg['To'] = 'recipient@example.com'
msg['Subject'] = "Test Email from Python"

body = "This is a test email sent from a Python script!"
msg.attach(MIMEText(body, 'plain'))

# Send the email
server.sendmail(EMAIL_ADDRESS, 'recipient@example.com', msg.as_string())
server.quit()
print("Email sent successfully!")