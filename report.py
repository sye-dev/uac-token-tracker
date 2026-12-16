from pricing import calc_cost


def print_report(conn, prices, compare_model):
    """Print actual cost, would-have-cost, and savings per model."""
    query = "SELECT model, SUM(input_tokens), SUM(output_tokens) FROM requests GROUP BY model"
    rows = conn.execute(query).fetchall()

    total_actual = 0.0
    total_would_have = 0.0

    for model, input_tok, output_tok in rows:
        if model in prices:
            actual = calc_cost(prices, model, input_tok, output_tok)
        else:
            actual = 0.0
        would_have = calc_cost(prices, compare_model, input_tok, output_tok)
        total_actual += actual
        total_would_have += would_have
        saved = would_have - actual
        print(f"{model}: actual ${actual:.4f}, would have ${would_have:.4f}, saved ${saved:.4f}")

    total_saved = total_would_have - total_actual
    print(f"TOTAL: actual ${total_actual:.4f}, would have ${total_would_have:.4f}, saved ${total_saved:.4f}")