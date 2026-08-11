import smtplib
sender="karpagam142006@gmail.com"
password="cxhl satp msbs vive"

receivers=["karpagam142006@gmail.com"]

server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender,password)

for email in receivers:
    message=f"""subject:python class
Hello,

Welcome to today python class
"""
    server.sendmail(sender,email,message)
print("All email sent")
server.quit()
    


