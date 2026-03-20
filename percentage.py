my_dict = {"Krishna":[23,45,60], "banana":[34,65,71],"cherry": [12,78,90]}

for key,values in my_dict.items():
    total = sum(values)
    percentage = [(value / total) * 100 for value in values]
    my_dict[key] = percentage