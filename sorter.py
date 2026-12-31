with open("emails.txt") as file:
    subjects = file.read().splitlines()
results = []
counts = {}
for email in subjects:
    text = email.lower()
    print(email)
    categories=[]
    if "claim" in text or "hospital" in text or "reimburse" in text:
        categories.append("Claim")
    if "renew" in text:
        categories.append("Renewal")
    if len(categories)==0:
        categories.append("Other")
    print(categories)
    results.append(email+":"+",".join(categories))
    for c in categories:
        counts[c] = counts.get(c, 0) + 1
print("done")
with open("results.txt","w") as out:
    out.write("\n".join(results))
print(counts)