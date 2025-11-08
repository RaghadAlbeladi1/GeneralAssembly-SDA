import math
class FormulaError(Exception):
    pass

def eval_formula(line: str) -> float:
    function = line.split() 
    if len(function) != 3:
        raise FormulaError("must be three in function number->factor->number")
    left_str, op, right_str = function 
    try:
        left = float(left_str)
        right = float(right_str)
    except ValueError:
        raise FormulaError("must be numbers")
    if op not in {"+", "-"}:
        raise FormulaError("must be add or subtract")
    return left + right if op == "+" else left - right

def interactive_calculator():
    while True:
        line = input().strip()
        if line.lower() == "quit":
            break
        if not line:
            continue  
        try:
            result = eval_formula(line)
            print(result)
        except FormulaError as fe:
            print(f"FormulaError: {fe}")


C = 50
H = 30

def q_values(csv_d: str) -> str:
    d_strings = [d.strip() for d in csv_d.split(",") if d.strip() != ""]
    outputs = []
    for d_str in d_strings:
        d = float(d_str)                       
        q = math.sqrt((2 * C * d) / H)          
        outputs.append(str(int(q)))             
    return ",".join(outputs)

#---------------------------------------------------------------------------
if __name__ == "__main__":
    interactive_calculator()
    s = input().strip()      
    print(q_values(s))
