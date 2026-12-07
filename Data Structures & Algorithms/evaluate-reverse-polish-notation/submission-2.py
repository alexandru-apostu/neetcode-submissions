class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "*", "-", "/"]
        rpn = []
        i = 0
        while i < len(tokens):
            if tokens[i] in operators:
                operand_1 = rpn.pop()
                operand_2 = rpn.pop()
                if tokens[i] == operators[0]:
                    merged = operand_1 + operand_2
                elif tokens[i] == operators[1]:
                    merged = operand_1 * operand_2
                elif tokens[i] == operators[2]:
                    merged = operand_2 - operand_1
                else:
                    merged = int(operand_2 / operand_1)
                rpn.append(merged)
            else:
                rpn.append(int(tokens[i]))
            i+=1
        return rpn[0]
