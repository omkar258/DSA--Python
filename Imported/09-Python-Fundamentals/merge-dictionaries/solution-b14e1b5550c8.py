def concatenate_dicts(dic1, dic2, dic3):
    concatenated_dict = {}
    for d in (dic1, dic2, dic3):
        concatenated_dict.update(d)
    return concatenated_dict

# Example dictionaries
dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

# Concatenate dictionaries
concatenated_dict = concatenate_dicts(dic1, dic2, dic3)

# Print concatenated dictionary
print("Concatenated Dictionary:", concatenated_dict)
