import csv
from decimal import Decimal
from pathlib import Path
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from quote_assistant.config import LLM_MODEL, BASE_DIR
from quote_assistant.model import Quote, ModelReply, QuoteWrapper


EMAIL_PATH = BASE_DIR / "data" / "sample_email.txt"
TIMEOUT = 60
SYSTEM_PROMPT_V3 = """You extract offers from aircraft-parts supplier emails.
Return {"quote_list": [...]} with one record per offer the buyer could accept on its own.
If the email makes no offer (e.g. no stock), return an empty quote_list.
A part that is in stock is an offer even if no price is given: return it with price null.

Rules:
- Only use values that appear in the email. Never guess. If a field is not stated, use null.
- part_number: exactly as written.
- quantity: units in stock now; do not count units in repair or available later.
- condition: OH = overhauled, SV = serviceable (incl. "Inspected/Tested"), NE = new.
  As-removed, untested, or not stated -> null.
  Use only the condition stated for this offer; never copy it from another offer in the email.
- currency: the ISO code exactly as stated (e.g. USD, EUR, GBP, CAD); null if no currency is stated.
- price: the number as a plain decimal (e.g. 3.450,00 -> 3450.00); null if no price is stated.
- price_basis: PER_UNIT if the price is per unit/each, LOT if it is a total for all units.
- sale_basis: OUTRIGHT or EXCHANGE. For exchanges, price is the exchange fee.
- core_charge: the amount owed if an exchange core is not returned; null for outright offers.
- price_phrase: copy the exact words from the email that state the price, character for character.
  null if no price is stated.
"""

def load_quotes(path):
    with open(path, "r") as file:
        csv_reader = csv.DictReader(file)
        data = []
        i = 2
        for row in csv_reader:
            row['quantity'] = int(row['quantity'])
            row['unit_price'] = int(Decimal(row['unit_price']) * 100)
            row['file_name'] = Path(path).name
            row['row_number'] = i
            i += 1
            data.append(row)
        return data

quotes = load_quotes(EMAIL_PATH)

messages = [
    SystemMessage(SYSTEM_PROMPT_V3),
    HumanMessage(quotes)
]

def extract_quotes_langchain(email_text, llm_model = LLM_MODEL, timeout=TIMEOUT) -> tuple[list[Quote], ModelReply]:
    llm = ChatOllama(model = llm_model, temperature=0)
    llm_wrapped = llm.with_structured_output(QuoteWrapper, include_raw=True)
    response = llm_wrapped.invoke(email_text)
    return response

response = extract_quotes_langchain(messages)
print(response)