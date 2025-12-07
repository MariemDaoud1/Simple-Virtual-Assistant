from neuralintents import BasicAssistant as Basic
import pandas_datareader as pdr
import pandas_datareader.data as web
import sys

import yfinance as yf

stock_tickers = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']

def stock_function():
    for ticker in stock_tickers:
        try:
            stock = yf.Ticker(ticker)
            data = stock.history(period="5d")  # derniers 5 jours
            print(f"Latest data for {ticker}:")
            print(data.tail(1))
        except Exception as e:
            print(f"Could not retrieve data for {ticker}: {e}")

todos = ["Buy groceries", "Finish project report", "Schedule dentist appointment"]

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

mappings = {
    "stocks": stock_function,
    "todoshow": todo_show,
    "addtodo": todo_add,
    "removetodo": todo_remove,
    "goodbye": exit_function
}

assistant = Basic('intents.json',mappings)
assistant.fit_model(epochs=50)
assistant.save_model()

while True:
    message = input("You: ")
    response = assistant.process_input(message)
    print("Assistant:", response)
