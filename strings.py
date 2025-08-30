''''slice operators use to slice the portion of some part in 
String slicing in Python allows you to extract a portion (or "slice") of a string using the syntax:

string[start:stop:step]
Parameters:
start: index to begin the slice (inclusive)

stop: index to end the slice (exclusive)

step: optional; how many steps to skip (default is 1)'''
'''| Slice      | Result            | Explanation                                |
| ---------- | ----------------- | ------------------------------------------ |
| `s[0:5]`   | `'Hello'`         | Characters from index 0 to 4               |
| `s[7:]`    | `'World!'`        | From index 7 to end                        |
| `s[:5]`    | `'Hello'`         | From start to index 4                      |
| `s[::2]`   | `'Hlo ol!'`       | Every second character                     |
| `s[::-1]`  | `'!dlroW ,olleH'` | Reverses the string                        |
| `s[-6:-1]` | `'World'`         | 6th last to 1st last character (exclusive) |
'''
s = "Hello, World!"
print(s[2:5])
print(s[:4])
print(s[2::2])
'''In Python, you can't directly modify strings because they are immutable (unchangeable). 
But you can create a new string based on modifications. Here are some common ways to modify strings:

'''
'''🔤 1. Convert to Upper or Lower Case'''
s = "Hello World"
print(s.upper())    # "HELLO WORLD"
print(s.lower())    # "hello world"
'''✂️ 2. Replace Parts of a String
python
Copy
Edit
s = "I like apples"
print(s.replace("apples", "bananas"))  # "I like bananas"
🧹 3. Remove Whitespace
python
Copy
Edit
s = "  hello  "
print(s.strip())    # "hello" (removes leading and trailing spaces)
🧩 4. Split and Join Strings
python
Copy
Edit
s = "apple,banana,cherry"
parts = s.split(",")         # ['apple', 'banana', 'cherry']
print("-".join(parts))       # "apple-banana-cherry"
🪄 5. Capitalize or Title Case
python
Copy
Edit
s = "hello world"
print(s.capitalize())  # "Hello world"
print(s.title())       # "Hello World"
🧠 6. Modify by Slicing + Concatenation
python
Copy
Edit
s = "Hello"
s = "Y" + s[1:]         # Replace first letter with "Y"
print(s)                # "Yello"
'''
In Python, string formatting lets you insert variables and expressions into strings in a clean and readable way. Here are the main methods:

✅ 1. f-Strings (Python 3.6+) – Recommended
python
Copy
Edit
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")
✔️ You can also format expressions:

python
Copy
Edit
print(f"Next year, I’ll be {age + 1}.")
🧩 2. str.format() Method
python
Copy
Edit
name = "Bob"
age = 25
print("My name is {} and I am {} years old.".format(name, age))
✔️ With numbered or named placeholders:

python
Copy
Edit
print("Name: {0}, Age: {1}".format(name, age))
print("Name: {n}, Age: {a}".format(n=name, a=age))
🔢 3. Percent % Formatting (Older Style)
python
Copy
Edit
name = "Charlie"
age = 40
print("My name is %s and I am %d years old." % (name, age))
%s: string

%d: integer

%f: float

💡 Format Specifiers (Used in all methods)
You can control how values are displayed:

python
Copy
Edit
pi = 3.14159
print(f"Pi is approximately {pi:.2f}")      # 2 decimal places
print(f"{1000:,}")                          # 1,000 (with comma)
print(f"{20:>5}")                           # Right-align in 5 spaces
print(f"{5:<5}")                            # Left-align in 5 spaces

