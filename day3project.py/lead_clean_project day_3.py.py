raw_name = input("Enter raw prospect full name")
raw_email = input("Enter raw prospect email")
raw_note = input("Enter short company note")

clean_name = (raw_name.strip().title())
clean_email = raw_email.strip().lower()
clean_note = (raw_note.strip())


print("Cleaned Name ",clean_name)
print("Cleaned Email ", clean_email)
print("Cleaned note ",clean_note)

at_index = clean_email.find("@")
domain = clean_email[at_index +1: ]
print("Domain: ",domain)
char_count = len(clean_note)
words_count = len(clean_note.split())
has_dot = "." in domain
print(f"\nlead: {clean_name},({clean_email}, |Domain: {domain}")
print(f"Words : {words_count}, Chars{char_count}, Has dot: {has_dot}")


 


