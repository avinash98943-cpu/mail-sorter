import anthropic

client = anthropic.Anthropic()
with open("emails.txt", encoding="utf-8") as file:
    subjects = file.read().splitlines()
with open("answers.txt", encoding="utf-8") as file:
    answers = file.read().splitlines()
correct = 0
for email, answer in zip(subjects, answers):
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": "Sort this insurance email into Claim, Renewal or Other. Claim means the customer needs help with a claim. Renewal means the customer needs help renewing or paying for a policy. A message that only thanks us and needs no action is Other. An email can be both Claim and Renewal. Use Other only if neither applies. Reply with the category names only, separated by commas.\n\n" + email}],
    )
    reply = ""
    for block in message.content:
        if block.type == "text":
            reply = block.text

    print(email)
    print(reply)
    print("Expected:", answer)
    if set(reply.split(", ")) == set(answer.split(", ")):
        correct = correct + 1
    for tag in reply.split(","):
        tags = reply.split(", ")
    if "Other" in tags and len(tags) > 1:
        print("NEEDS REVIEW")
        if tag.strip() not in ["Claim", "Renewal", "Other"]:
            print("NEEDS REVIEW")
print("Score:", correct, "of", len(subjects))