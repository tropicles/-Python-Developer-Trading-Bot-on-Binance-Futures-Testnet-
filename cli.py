import argparse
import os
from dotenv import load_dotenv 
from bot.logging_config import setup_logger
from bot.validators import validate_inputs
from bot.client import BinanceFuturesClient

def main():
    
    load_dotenv()
    
    logger = setup_logger()
    
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=['BUY', 'SELL'], help="BUY or SELL")
    parser.add_argument("--type", type=str, required=True, choices=['MARKET', 'LIMIT'], help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Amount to trade")
    parser.add_argument("--price", type=float, help="Target price (Required if type is LIMIT)")
    
    args = parser.parse_args()
    
    
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        
        logger.error("Missing credentials. Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file.")
        return

   
    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
    except ValueError as e:
        logger.error(f"Input Validation Failed: {e}")
        return

    
    print("\n" + "="*30)
    print("📋 ORDER REQUEST SUMMARY")
    print("="*30)
    print(f"Symbol:   {args.symbol}")
    print(f"Side:     {args.side}")
    print(f"Type:     {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.type == 'LIMIT':
        print(f"Price:    {args.price}")
    print("="*30 + "\n")

    client = BinanceFuturesClient(api_key, api_secret)
    response = client.place_order(args.symbol, args.side, args.type, args.quantity, args.price)
    
  
    if response:
        print("\n✅ ORDER PLACED SUCCESSFULLY")
        print("-" * 30)
        print(f"Order ID:      {response.get('orderId')}")
        print(f"Status:        {response.get('status')}")
        print(f"Executed Qty:  {response.get('executedQty')}")
        avg_price = response.get('avgPrice', 'N/A')
        print(f"Average Price: {avg_price}")
        print("-" * 30 + "\n")
    else:
        print("\n❌ ORDER FAILED. Please check the logs/bot.log file for error details.\n")

if __name__ == "__main__":
    main()