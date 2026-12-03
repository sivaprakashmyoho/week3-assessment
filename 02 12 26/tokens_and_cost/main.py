
import tiktoken

# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

# Five different types of text
texts = {
    "Sentence": "Python is a popular programming language used for AI development.",

    "Paragraph": """
    Artificial Intelligence is changing the world of technology.
    Machine learning helps computers learn from data.
    Python is widely used for building machine learning applications.
    Developers use libraries such as NumPy, Pandas and Scikit-learn.
    """,

    "Page": """
    Large Language Models are an important part of modern artificial intelligence.
    These models are trained using large amounts of text data.
    They can understand questions, generate responses and summarize information.

    Tokens are the basic units of text processed by language models.
    A token can represent a complete word, part of a word,
    punctuation or even a single character.

    Different languages may produce different token counts.
    English text and Tamil text can have different tokenization patterns.
    This is important when calculating the cost of AI applications.

    Context windows define how much information a model can process
    in a single interaction. Some models support thousands of tokens,
    while others support much larger context windows.

    Developers must understand token usage before building AI applications.
    Token counting helps estimate API costs and manage application performance.
    """,

    "Tamil": """
    செயற்கை நுண்ணறிவு என்பது நவீன தொழில்நுட்பத்தின் முக்கியமான பகுதியாகும்.
    Python மொழி மென்பொருள் உருவாக்கத்திற்கும் தரவு பகுப்பாய்விற்கும் பயன்படுகிறது.
    """,

    "JSON": """
    {
        "name": "Rahul",
        "age": 25,
        "department": "IT",
        "skills": ["Python", "SQL", "Machine Learning"],
        "salary": 45000,
        "is_active": true
    }
    """
}

# Count words and tokens
print("=" * 60)
print("TOKEN COUNT ANALYSIS")
print("=" * 60)

total_words = 0
total_tokens = 0

for name, text in texts.items():

    tokens = encoding.encode(text)
    words = len(text.split())

    total_words += words
    total_tokens += len(tokens)

    print(f"\n{name}")
    print("-" * 40)
    print("Words:", words)
    print("Tokens:", len(tokens))
    print("Tokens per word:", round(len(tokens) / words, 2) if words else 0)

print("\n" + "=" * 60)
print("TOTAL SUMMARY")
print("=" * 60)

print("Total words:", total_words)
print("Total tokens:", total_tokens)
print("Overall tokens per word:", round(total_tokens / total_words, 2))


# Task 1: Context Window Check

print("\n" + "=" * 60)
print("CONTEXT WINDOW CHECK")
print("=" * 60)

context_8k = 8000
context_128k = 128000

for name, text in texts.items():

    token_count = len(encoding.encode(text))

    fits_8k = token_count <= context_8k
    fits_128k = token_count <= context_128k

    print(f"\n{name}")
    print("Tokens:", token_count)
    print("Fits in 8K:", fits_8k)
    print("Fits in 128K:", fits_128k)


# Task 1: Chatbot Monthly Cost Estimation

def estimate_cost(input_tokens, output_tokens, price_in, price_out):

    input_cost = (input_tokens / 1_000_000) * price_in

    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return total_cost


# Chatbot requirements
chats_per_day = 500
input_per_chat = 1500
output_per_chat = 400
days_per_month = 30

# Calculate monthly token usage
monthly_input = chats_per_day * input_per_chat * days_per_month

monthly_output = chats_per_day * output_per_chat * days_per_month

# Example prices per 1 million tokens (USD)
price_in = 0.15
price_out = 0.60

# Calculate monthly cost
monthly_cost = estimate_cost(
    monthly_input,
    monthly_output,
    price_in,
    price_out
)

print("\n" + "=" * 60)
print("CHATBOT MONTHLY COST ESTIMATION")
print("=" * 60)

print("Chats per day:", chats_per_day)
print("Monthly input tokens:", monthly_input)
print("Monthly output tokens:", monthly_output)

print("Input price per million:", price_in)
print("Output price per million:", price_out)

print("Estimated monthly cost: $", round(monthly_cost, 3))
