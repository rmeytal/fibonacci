def fibonacci(pos: int) -> int:
    '''
    prints the number in position 'pos' in the
    fibonacci sequence
    '''
    if pos == 0:
        return 0
    elif pos == 1:
        return 1
    
    return fibonacci(pos - 1) + fibonacci(pos - 2)