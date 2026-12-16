import json
import os


def load_prices():
    """Load pricing data from pricing.json."""
    dir_path = os.path.dirname(__file__)
    price_path = os.path.join(dir_path, "pricing.json")
    with open(price_path, "r") as f:
        return json.load(f)


def calc_cost(prices, model, input_tokens, output_tokens):
    """Calculate cost in dollars for a request."""
    inp_price = prices[model]["input_per_million"] / 1_000_000
    out_price = prices[model]["output_per_million"] / 1_000_000
    return (input_tokens * inp_price) + (output_tokens * out_price)

