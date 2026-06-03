import re
email_pattern=r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
text_with_emails="Contact us at trainer@smartcliff.in or gayathri.manoj@smartcliff.in"
match_result=re.findall(email_pattern,text_with_emails) 
if match_result:
    print("Email addresses found:",match_result)
else:
    print("No email found")
