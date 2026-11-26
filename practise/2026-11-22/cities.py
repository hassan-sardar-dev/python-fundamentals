# find ciites count more then 6
cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]
for i in cities:
   if len(i) > 6:
       print(f"City: {i} - Count: {len(i)}")
       