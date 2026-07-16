import re
try:
   with open("data.txt","r") as file:
    text=file.read()
except FileNotFoundError:
   print("data.txt not found.")
   exit()    
   
#re.findall(pattern,data)     always returns a List
emails=re.findall(r"\S+@+\S+",text)
for email in emails:
   print(email)
print("Total Emails :",len(emails))   

with open("emails.txt","w") as file:
   for email in emails:
      file.write(email+"\n")
   file.write("\nTotal Emails Found :: "+str(len(emails)))     

