Add = lambda No1, No2 : No1 + No2
# lambda mostly uses one line expression; no many lines
# there is no return
# the function name is anonomyous/unnamed, no name
# it is faster then def procedural function as no stack is used to store
# function are treated as object and are first class object
# It is used mostly for temporary purpose 
# Syntax is No of parameters followed by ":" and then expression/logic  
# lambda_expr ::= "lambda" [parameter_list] ":" expression
# parameters: expression" yields a function object. The unnamed object behaves like a function object defined

Ret = Add(10,11) # Ret = 10 + 11  (Compiler will give)

print("Addition using lambda is :", Ret)