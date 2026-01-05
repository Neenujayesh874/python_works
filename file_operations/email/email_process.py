email_path="file_operations\\email\\email.txt"

gmail_path="file_operations\\email\\gmail.txt"

outlook_path="file_operations\\email\\outlook.txt"

yahoo_path="file_operations\\email\\yahoo.txt"

fr_email=open(email_path,"r")

fw_gmail=open(gmail_path,"w")

fw_outlook=open(outlook_path,"w")

fw_yahoo=open(yahoo_path,"w")

for line in fr_email:

    mail_id=line.rstrip("\n")

    if mail_id.endswith("@gmail.com"):

        fw_gmail.write(mail_id+"\n")

    elif mail_id.endswith("@outlook.com"):

        fw_outlook.write(mail_id+"\n")

    elif mail_id.endswith("@yahoo.com"):

        fw_yahoo.write(mail_id+"\n")

print("program completed")