from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain_allocation(allocation, goals, living_situation):
    prompt = f"""You are a friendly financial advisor helping a young Indian professional
understand their first salary. Be warm, specific, avoid jargon. Sound like a smart friend.

Salary: ₹{allocation['salary']:,} | City: {allocation['city']} | Living: {living_situation}
EMI: ₹{allocation['emi']:,} | Goals: {', '.join(goals) if goals else 'None'}

Allocation:
- Rent: ₹{allocation['rent']:,}
- Transport: ₹{allocation['transport']:,}
- Groceries: ₹{allocation['groceries']:,}
- Investments: ₹{allocation['investments']:,}
- Discretionary: ₹{allocation['discretionary']:,}
- Emergency fund target: ₹{allocation['emergency_fund_target']:,}

Give 2-3 sentences for EACH category explaining why this amount suits this person.
End with one "Key insight:" sentence.

Format:
Rent: [explanation]
Transport: [explanation]
Groceries: [explanation]
Investments: [explanation]
Discretionary: [explanation]
Emergency fund: [explanation]
Key insight: [sentence]"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a personal finance advisor for young Indian professionals."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=600,
        temperature=0.7
    )
    return response.choices[0].message.content


def explain_whatif(original, updated, change_description):
    prompt = f"""A young professional changed their finances: {change_description}

Original investments: ₹{original['investments']:,} → New: ₹{updated['investments']:,}
Original discretionary: ₹{original['discretionary']:,} → New: ₹{updated['discretionary']:,}

In 2 sentences, tell them what this means for their future. Be specific and mention a concrete outcome."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a personal finance advisor for young Indian professionals."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=150,
        temperature=0.7
    )
    return response.choices[0].message.content