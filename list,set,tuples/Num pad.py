#           Num pad

num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           ("*", 0, "#"))

for collections in num_pad:
    for collection in collections:
        print(collection, end="")
    print()