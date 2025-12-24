import pickle

# data = {"Name":"sahan", "Age":22}

#pickle the data(send to the text file in binary format)
# filename = "dict.pickle"
# with open(filename, "wb")as f:
#     pickle.dump(data, f)


#Unpickle the data(get the pickle data )
filename = "dict.pickle"
with open(filename, "rb")as f:
    dict_data = pickle.load(f)

print(dict_data)