import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

server = smtplib.SMTP('smtp.gmail.com',587)
server.ehlo()
server.starttls()


class Mailer:
    def __init__(self):
        with open('email.txt','r') as f:
            self.__EMAIL_ADDRESS = f.read().strip()

        with open('password.txt','r') as f:
            self.__EMAIL_PASSWORD = f.read().strip()

    def get_credentials(self):
        return self.__EMAIL_ADDRESS, self.__EMAIL_PASSWORD


mail_obj = Mailer()
EMAIL_ADDRESS, EMAIL_PASSWORD = mail_obj.get_credentials()
server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)


msg = MIMEMultipart()
msg['From'] = EMAIL_ADDRESS
msg['To'] = 'pravingyawali78@gmail.com'
msg['Subject'] = "Test Email from Python"

body = "This is a test email sent from a Python script!"
msg.attach(MIMEText(body,'plain'))

server.sendmail(EMAIL_ADDRESS,'pravingyawali78@gmail.com', msg.as_string())
server.quit()
print("Email sent successfully!")