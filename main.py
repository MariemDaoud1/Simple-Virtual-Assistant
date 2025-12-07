from neuralintents import GenericAssistant
import pandas_datareader as pdr
import pandas_datareader.data as web
import sys

stock_tickers = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']

todos = ['Buy groceries', 'Finish project report', 'Schedule dentist appointment']

def stock_function():
    for ticker in stock_tickers:
        try:
            data = web.DataReader(ticker, 'yahoo')
            print(f"Latest data for {ticker}:")
            print(data.tail(1))
        except Exception as e:
            print(f"Could not retrieve data for {ticker}: {e}")

def todo_show():
    print("Your to-do list:")
    for idx, item in enumerate(todos, 1):
        print(f"{idx}. {item}")

def todo_add():
    item = input("Enter a new to-do item: ")
    todos.append(item)
    print(f'Added "{item}" to your to-do list.')

def todo_remove():
    item = input("Enter the to-do item to remove: ")
    if item in todos:
        todos.remove(item)
        print(f'Removed "{item}" from your to-do list.')
    else:
        print(f'"{item}" not found in your to-do list.')

def exit_function():
    print("Exiting the assistant. Goodbye!")
    sys.exit(0)