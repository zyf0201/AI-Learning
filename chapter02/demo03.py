import pandas as pd
import numpy as np


original_prices = np.array([100, 150, 200, 250])

discounted_prices = original_prices * 0.75

print(discounted_prices)

products_data = {
    'name': ['Product A', 'Product B', 'Product C', 'Product D'],
    'price': original_prices,
    'discounted_price': discounted_prices
}

product_df = pd.DataFrame(products_data)

print(product_df)