# Removing the 'https://' prefix directly from the URL using removeprefix()
nostarch_url = 'https://nostarch.com'
print(nostarch_url.removeprefix('https://'))



# Removing the 'https://' prefix and storing the result in a new variable
nostarch_url = 'https://nostarch.com'
simple_url = nostarch_url.removeprefix('https://')
print(simple_url)
