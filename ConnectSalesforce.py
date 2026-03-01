# para instalar o pacote salesforce
# no terminal -->   python3 -m pip install simple_salesforce

from simple_salesforce import Salesforce
import pandas as pd
# Salesforce credentials

sf_username = 'marcellomattar@gmail.com'
sf_password = '71mattar'
sf_security_token = 'QnPbhzkLy7JLdCqGZi8gOny98'


#sf = Salesforce(username=sf_username, password=sf_password, security_token=sf_security_token,client_id=sf_client_id,client_secret=sf_client_secret)

sf = Salesforce(username=sf_username,
                password=sf_password,
                security_token=sf_security_token)
               
#,
               # client_secret='5842E63675287BAF8B38F4A88D7B61B3F0B0CD528AD9AF960E240B3BC495BABD')
x = 0

query_result = sf.query("SELECT Id, Name FROM Account LIMIT 50")
for record in query_result['records']:
    x += 1 
    print(f"Account ID: {record['Id']}, Name: {record['Name']}")
    print({record['Id']}, {record['Name']})
    print(x)