1) First download/clone this repository
2) Create a .env inside main directory (same directory of cli.py)
   
    .env must contain these variables , replace with api keys

    BINANCE_API_KEY=

    BINANCE_API_SECRET=

3) Create a virtual environment (.venv) - (All of this terminal task shall run in main directory 
                                          eg (base) PS C:\Users\hp\Desktop\pyton-proj-binance> )
   
   Run command in terminal:-
   python -m venv .venv

   Activate virtual Environment:-
   .venv\Scripts\activate 

   A (.venv) should appear eg (.venv) (base) PS C:\Users\hp\Desktop\pyton-proj-binance> 

4) Install libraries 
    
    Run command :-
    pip install -r requirements.txt

5) Run the code:-
   
   The cli.py is from where we can run the code

   It has arguements along with it

   
   Eg.  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.05 --price 95000.50  (for Selling)
        
        python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.05    (for buying)

    