## Concatenation

message = "Hello, " + "world!"
message += " (and beyond)"
# print(message)

some_iterable = [2, "can", "be", "put", "together."]
joined = " ".join(map(lambda x: str(x), some_iterable)) # i am making 2 (num) into
joined1 = "\n".join(map(lambda x: str(x), some_iterable)) # a string to be used
joined2 = ", ".join(map(lambda x: str(x), some_iterable))
# print(joined)
# print(joined1)
# print(joined2)


## Formatting

domain = "github.com"
url = f"https://{domain}/"
# print(url)

# you can also evaluate expressions with f strings

tlist = ["one", "two"]
tlen = len(tlist)
singleItem = (tlen == 1) #boolean

# print(f"There are {len(tlist)} item(s) in tlist.")
# print(f"There {'is' if singleItem else 'are'} {tlen} item{'s' if not singleItem else ''} in tlist.")

# format(), existed before f strings of course

domain = "redhat.com"
url = "https://{}/".format(domain)
# print(url)


protocol = "https"
domain = "github.com"
path = "daiquery"

url1 = "{}://{}/{}".format(protocol, domain, path)
url2 = "{1}://{2}/{0}".format(protocol, domain, path) # you can specify position like this. didnt know that
url3 = "{protocol}://{domain}/{path}".format(protocol=protocol, domain=domain, path=path)


# print(url1)
# print(url2)
# print(url3)

# percent formatting

name = "James"
age = 35
occupation = "Engineer"

person = "Name: %s, Age: %d, Occupation: %s" % (name, age, occupation)
# print(person)

# special formatting

number = 1234.56789
# print(f"{number=}") #interesting. prints number=1234.56789
# print(f"Fixed point: {number:.2f}") # caps the number and rounds it appropriately at the second decimal point.
# print(f"Comma sep: {number:,.2f}") # adds comma for big numbers

message2 = "Hello"
# print(f"Left aligned : '{message2:<10}'")
# print(f"Right aligned : '{message2:>10}'")
# print(f"Center aligned : '{message2:^10}'")

from datetime import datetime

now = datetime.now()
# print(f"Current date and time: {now:%Y-%m-%d %H:%M:%S}")



## Splitting

t_str = "This is a\ntest sentence."
split_str = t_str.split()
# print(split_str)
test_split = t_str.split("test") # what we SPLIT on is removed from the strong
# print(test_split)
beginning_split = t_str.split("This is a") # what we SPLIT on is removed from the strong
# print(beginning_split)
# if the separator isnt encountered, you will just get the entire sentence.


# split/join example

# movie_files = [
#     "The Shawshank Redemption.mp4",
#     "Inception.mkv",
#     "The Dark Knight.avi",
#     "Pulp Fiction.mov",
#     "Fight Club.mp4"
# ]

# for movie in movie_files:
#     split_filename = movie.split()
#     join_filename = "_".join(split_filename)
    # print(join_filename)

## Cleaning

dirty = "       another example\tstring.           \n"
# print(dirty)
stripped = dirty.strip()
# print(stripped)

more_stripped = dirty.strip(" \n.!?ag") # replaces on the outside of the string!
# print(more_stripped)

#replacing

no_space = dirty.replace(" ", "")
# print(no_space)
rewrite = dirty.replace("example\t", "perfect example")
# print(rewrite)




movie_files = [
    "The Shawshank Redemption.mp4",
    "Inception.mkv",
    "The Dark Knight.avi",
    "Pulp Fiction.mov",
    "Fight Club.mp4"
]

for movie in movie_files:
    print(movie.replace(" ", "_")) #better version of the split/join nonsense we did earlier

    