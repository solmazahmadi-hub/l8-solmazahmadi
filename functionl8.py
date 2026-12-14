# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 08:40:08 2026

@author: mehregano
"""

def deposit(balance:float,amount:float)->float:
    '''
    this function increase the credit 
    balace and amount must be upper than zero and
    they must be float 
    
    
    '''
    if isinstance(balance, str):
        raise TypeError("balance cant be string")
    if isinstance(amount, str):
        raise TypeError("amount cant be string")
    if amount<0:
        raise ValueError("amount has problem")
    if balance<0:
        raise ValueError("balance has problem")
    else:
        newbalance=balance+amount
        
    return newbalance

def withdraw(balance:int,amount:int)->int:
    '''
    this function decrease the balance

    Parameters
    ----------
    balance : int
        DESCRIPTION.
    amount : int
        DESCRIPTION.

    Returns
    -------
    int
        DESCRIPTION.

    Raises
    ------
    TypeError
        DESCRIPTION.
    ValueError
        DESCRIPTION.
    '''
    if isinstance(balance, str):
        
        raise TypeError("balance cant be string")
    if isinstance(amount, str):
        raise TypeError("amount cant be string")
    if amount<0:
        raise ValueError("amount must be upper")
    if balance<=0:
        raise ValueError("balance cant be zero")
    else:
        newbalance=balance-amount
    return newbalance

def transfer(balance:int,amount:int,fee=500)->int:
    '''
    this function used for transfer balace with fee

    Parameters
    ----------
    balance : int
        DESCRIPTION.
    amount : int
        DESCRIPTION.
    fee : TYPE, optional
        DESCRIPTION. The default is 500.

    Returns
    -------
    int
        DESCRIPTION.

    Raises
    ------
    TypeError
        DESCRIPTION.
    ValueError
        DESCRIPTION.
    '''
    deduction=amount+fee
    if isinstance(balance, str):
        raise TypeError
    if isinstance(amount, str):
        raise TypeError
    if amount<0:
        raise ValueError
    if balance<=0:
        raise ValueError
    if deduction>=balance:
        raise ValueError
    else:
       
        newbalance=balance-(deduction)
    return (deduction,newbalance)    
    
    
    
        
        
        
    