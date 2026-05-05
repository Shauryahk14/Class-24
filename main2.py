#fetching country codes
dictionary1 = {'India': '+91', 'China': '+86', 'Russia': '+7', 'America': '+1', 'Italy': '+39'}
print("country code for India ")
print(dictionary1.get('India', 'not found'))
print("country code for Germany")
print(dictionary1.get('Germany', 'not found'))