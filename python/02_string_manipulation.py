# String Manipulation

#1 String Creation

single_quote = 'Hello'                      # Single Quote (one liner)
double_quote = "World"                      # Double Quote (one liner)
triple_quote = """Multi-line-string"""      # Triple Quote (multi liner)

#2 String Indexing and slicing
# Indexing : number(position) for each character
# Slicing : grabbing multiple characters [start:stop:step]

#3 String Methods
# len(): Length including space
# strip: Remove space
# upper(): UPPERCASE
# lower(): lowercase
# title(): Titlecase
# replace(): ("old","new")

#4 String Formatting:
# f-string
# str.format()
# %-formatting

text = "Python Programming"         #2 String indexing and slicing
name = " bob the builder "          #3 String methods

my_name = "Afiq Azmy"               #4 String formatting
age = 30
message_1 = f"My name is {my_name} and I am {age} years old."               # f-strings
message_2 = "My name is {} and I am {} years old.".format(my_name, age)     # str.format()
message_3 = "My name is %s and I am %d years old." % (my_name, age)            # %-formatting  

# Exercise:
# Build a simple text analyzer that counts words, characters and sentences in a given text

text_1 = """Python is a powerful programming language. It's easy to learn 
and versatile! 
You can use Python for web development, data science, and 
automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike."""

word_count = len(text_1.split())
char_count = len(text_1)
sentence_count = (text_1.count(".") + text_1.count("!") + text_1.count("?"))

print(text[0])          # First character
print(text[-1])         # Last character
print(text[0:6])        # Slice 0 to 5
print(text[:6])         # From start to 5
print(text[7:])         # 7 to end

print(len(name))                         # Length
print(name.strip())                      # Remove space
print(name.upper())                      # UPPERCASE
print(name.lower())                      # lowercase
print(name.title())                      # Titlecase
print(name.replace("bob", "jane"))        # Replace ("old", "new")

print(message_1)
print(message_2)
print(message_3)

print(f"Words: {word_count}")
print(f"Characters: {char_count}")
print(f"Sentences: {sentence_count}")