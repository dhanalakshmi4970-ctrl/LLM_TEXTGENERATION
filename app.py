from transformers import pipeline

# --------------------------------------------------
# LOAD HUGGING FACE TEXT GENERATION MODEL
# --------------------------------------------------

generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

print("========================================")
print("     TEXT GENERATION USING HUGGING FACE")
print("========================================")

# --------------------------------------------------
# GET PROMPT FROM USER
# --------------------------------------------------

prompt = input("\nEnter your prompt: ")

# --------------------------------------------------
# GENERATE TEXT
# --------------------------------------------------

result = generator(
    prompt,
    max_new_tokens=100,
    num_return_sequences=1
)

generated_text = result[0]["generated_text"]

# --------------------------------------------------
# DISPLAY GENERATED TEXT
# --------------------------------------------------

print("\nGenerated Text:")
print("----------------------------------------")
print(generated_text)
print("----------------------------------------")

# --------------------------------------------------
# SAVE GENERATED TEXT INTO A FILE
# --------------------------------------------------

with open("generated_text.txt", "w", encoding="utf-8") as file:

    file.write("TEXT GENERATION USING HUGGING FACE\n")
    file.write("=" * 50 + "\n\n")

    file.write("PROMPT:\n")
    file.write(prompt + "\n\n")

    file.write("GENERATED TEXT:\n")
    file.write(generated_text)

print("\nGenerated text has been saved to generated_text.txt")