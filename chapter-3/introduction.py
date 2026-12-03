# String is the technical name for text.
# To define a block of code as a string, you need to include it in either double quotes (") or single quotes (').
# It doesn’t matter which you use so long as you are consistent.

# Python strings are immutable sequences of characters, and their built-in methods are best learned by grouping them into 6 practical categories.


# 1. Case Conversion Methods
# ==========================

# Used to standardize user input (like emails, usernames, or answers) before comparing them.
# -----------------------------------------------------------------------------------------

# .upper()	Converts all characters to uppercase	s.upper()	"HELLO WORLD"

# .lower()	Converts all characters to lowercase	"HELLO".lower()	"hello"

# .capitalize()	Uppercases only the first character	s.capitalize()	"Hello world"

# .title()	Uppercases the first letter of every word	s.title()	"Hello World"

# .swapcase()	Flips uppercase to lowercase and vice versa	"PyThOn".swapcase()	"pYtHoN"

# .casefold()	Aggressive lowercase (best for international text)	"Straße".casefold()	"strasse"


# 2. Trimming & Padding Methods
# =============================

# Essential for cleaning messy spaces around input() or formatting console output.
# -------------------------------------------------------------------------------

# .strip()	Removes leading & trailing whitespace (or given chars)	"  hi  ".strip()	"hi"

# .lstrip()	Removes whitespace from the left (start) only	"  hi  ".lstrip()	"hi  "

# .rstrip()	Removes whitespace from the right (end) only	"  hi  ".rstrip()	"  hi"

# .zfill(w)	Pads a numeric string on the left with zeros to width w	"42".zfill(5)	"00042"

# .center(w, c)	Centers string in width w using fill character c	"hi".center(6, "-")	"--hi--"

# .ljust(w, c) / .rjust(w, c)	Left- or right-aligns string in width w	"hi".ljust(5, ".")	"hi..."


# 3. Searching, Counting & Replacing Methods
# ==========================================

# Used to locate substrings, check prefixes/suffixes, or swap text.
# -----------------------------------------------------------------

# .find(sub)	Returns lowest index of sub, or -1 if not found	s.find("na")	2

# .rfind(sub)	Returns highest (rightmost) index of sub, or -1	s.rfind("na")	4

# .index(sub)	Same as .find(), but raises ValueError if not found	s.index("na")	2

# .count(sub)	Counts non-overlapping occurrences of sub	s.count("a")	3

# .replace(old, new)	Replaces all occurrences of old with new	s.replace("a", "o")	"bonono"

# .startswith(pre)	Returns True if string starts with pre	"test.py".startswith("test")	True

# .endswith(suf)	Returns True if string ends with suf	"test.py".endswith(".py")	True

# .removeprefix(pre)	Removes prefix if present (Python 3.9+)	"unhappy".removeprefix("un")	"happy"

# .removesuffix(suf)	Removes suffix if present (Python 3.9+)	"file.txt".removesuffix(".txt")	"file"


# 4. Splitting & Joining Methods
# ==============================

# Used to convert between strings and lists (the most common pattern in coding interviews).
# ----------------------------------------------------------------------------------------

# .split(sep)	Splits string into a list by sep (default: whitespace)	"a,b,c".split(",")	['a', 'b', 'c']

# .rsplit(sep, max)	Splits starting from the right	"a.b.c".rsplit(".", 1)	['a.b', 'c']

# .splitlines()	Splits string at line breaks (\n) into a list	"hi\nbye".splitlines()	['hi', 'bye']

# .join(iterable)	Joins a list of strings using the caller as glue	"-".join(['a', 'b', 'c'])	"a-b-c"

# .partition(sep)	Splits at first occurrence of sep into a 3-tuple	"a=b=c".partition("=")	('a', '=', 'b=c')


# 5. Validation / Boolean Check Methods (is...)
# =============================================

# Every method here returns True or False. They are heavily used in if-elif-else input validation.
# ------------------------------------------------------------------------------------------------

# .isalpha()	All characters are letters (A-Z, a-z) and non-empty	"Rajesh".isalpha()	True

# .isdigit()	All characters are digits (0-9) and non-empty	"12345".isdigit()	True

# .isalnum()	All characters are letters or digits (no spaces/symbols)	"User123".isalnum()	True

# .isspace()	String contains only whitespace (" ", \t, \n)	"   ".isspace()	True

# .islower()	All cased letters are lowercase	"python 3".islower()	True

# .isupper()	All cased letters are uppercase	"VIP".isupper()	True

# .istitle()	Every word starts with an uppercase letter	"Hello World".istitle()	True

# .isidentifier()	String is a valid Python variable name	"first_name".isidentifier()	True


# 6. Encoding & Formatting Methods
# ================================


# Used when working with templates or converting text into raw bytes for files/networks.
# --------------------------------------------------------------------------------------

# .format(*args)	Inserts values into {} placeholders (older style than f-strings)	"Hi {}".format("Rajesh")	"Hi Rajesh"

# .encode(enc)	Converts string to bytes (default utf-8)	"hi".encode("utf-8")	b'hi'

# .maketrans() / .translate()	Maps and replaces multiple characters simultaneously	"abc".translate(str.maketrans("ab", "12"))	"12c"


# 3 Interview Takeaways to Remember
# =================================

# 1. Immutability trap: Writing name.upper() alone does nothing to name. You must reassign it: name = name.upper().

# 2. .find() vs .index(): Use .find() inside if conditions when the substring might be missing (it safely returns -1), whereas .index() will crash your program with an error if not found.

# 3. Cleaning input in one line: Combining methods (method chaining) like name = input("Name: ").strip().title() cleans accidental spaces and fixes capitalization immediately.


