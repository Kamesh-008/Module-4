
def merge(dict1, dict2):
    merged_dict = {**dict1, **dict2}
    return merged_dict

# Define two dictionaries
dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}

# Call the merge() function and print the merged dictionary
result = merge(dict1, dict2)
print("Merged Dictionary:", result)