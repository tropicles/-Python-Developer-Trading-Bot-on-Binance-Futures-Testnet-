def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be exactly 'BUY' or 'SELL'")
    
    if order_type not in ['MARKET', 'LIMIT']:
        raise ValueError("Order type must be exactly 'MARKET' or 'LIMIT'")
    
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    
    if order_type == 'LIMIT' and (price is None or price <= 0):
        raise ValueError("A valid price (>0) must be provided for LIMIT orders")
        
    return True