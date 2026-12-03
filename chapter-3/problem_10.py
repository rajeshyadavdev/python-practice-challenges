# When websites (like blogs or news sites) publish an article, they convert the article title into a clean, URL-friendly "slug" (for example, "  Top 5 Python Tips & Tricks!  " becomes "top-5-python-tips-tricks").
# Ask the user for an article title and convert it into a valid URL slug following these exact rules:
# 1. Convert the entire title to lowercase.
# 2. Remove common punctuation symbols (!, ?, ., ,, &, ', ").
# 3. Collapse any extra spaces (at the start, end, or multiple spaces in the middle) so words are separated by a single hyphen (-) instead of spaces.
# 4. Check if the resulting slug is empty (e.g., if the user only entered "!!!" or spaces). If empty, print "Invalid title: cannot generate slug". Otherwise, print the final slug!


title: str = input("Enter article title: ")

clean_title: str = (
    title.lower()
    .replace("!", "")
    .replace("?", "")
    .replace(".", "")
    .replace(",", "")
    .replace("&", "")
    .replace("'", "")
    .replace('"', "")
)

slug: str = "-".join(clean_title.split())

if slug:
    print(f"Generated Slug: {slug}")
else:
    print("Invalid title: cannot generate slug")


# Enter article title: welcome to python code
# Generated Slug: welcome-to-python-code
