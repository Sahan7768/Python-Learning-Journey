from logger import logging


def addition(num1, num2):
    add = num1 + num2
    logging.info(f"{num1} + {num2} = {add}")
    return add

def subtraction(num1, num2):
    sub = num1 - num2
    logging.info(f"{num1} - {num2} = {sub}")
    return sub

def divition(num1, num2):
    try:
        div = num1 / num2
        logging.info(f"{num1} / {num2} = {div}")
        return div
    except ZeroDivisionError:
        logging.error("Division by ZERO is not Allowed")
        return None
    

def multification(num1, num2):
    mul = num1 * num2
    logging.info(f"{num1} * {num2} = {mul}")
    return mul