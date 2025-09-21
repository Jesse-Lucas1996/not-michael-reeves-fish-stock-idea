import random

def get_two_random_stocks(stock_list):
    if isinstance(stock_list, str):
        if stock_list.endswith('.json'):
            import json
            with open(stock_list, 'r') as file:
                data = json.load(file)
                if isinstance(data, dict):
                    stock_list = list(data.keys())
                elif isinstance(data, list):
                    stock_list = data
                else:
                    raise ValueError("JSON file must contain a list or dict of stocks")
        else:
            with open(stock_list, 'r') as file:
                stock_list = [line.strip() for line in file if line.strip()]
    elif isinstance(stock_list, list):
        pass
    else:
        raise ValueError("stock_list must be a filename (str) or a list of stocks")
    return random.sample(stock_list, 2)
