import collections.abc
import types
import itertools
import inspect


class VariablePrinter:
    def __init__(self,detail=0, limit=100000):
        self.detail = detail
        self.limit = limit

    def Varcheck(self, test_variable, varname = None):
        vartype = type(test_variable)
        printvalue = ''
        
        if test_variable is None:
            print('None')
            return
        
        if varname is None:
            frame = inspect.currentframe().f_back
            code_line = inspect.getframeinfo(frame).code_context[0].strip()
            varname = self.Makename('Varcheck', frame, code_line)
            
        if inspect.isclass(test_variable):
            print(f'{varname} <- class: {test_variable.__name__}')
            return
            
        if(self.detail == 1):
            print(f'type: {vartype}')

        if inspect.isclass(test_variable):
            print(f'{varname} <- class: {test_variable.__name__}')
            return
        if inspect.isfunction(test_variable):
            print(f'{varname} <- function: {test_variable.__name__}')
            return        
        
        if isinstance(test_variable, (int, float, str, bool)):
            print(f'{varname} <- {test_variable}')
            return
        
        if isinstance(test_variable, (bytes, bytearray, memoryview)):
            print(f'{varname} <- {test_variable} : {list(test_variable)}')
            return
        
        if isinstance(test_variable, types.GeneratorType):
            keep, gen, counter= itertools.tee(test_variable,3)
            count = sum(1 for _ in zip(gen, range(self.limit)))
            if(count >=self.limit):
                count =self.limit
                print(f'    note: The generator has more than {self.limit} items. Only the first {self.limit} items will be previewed.')
            preview = list(itertools.islice(counter,count))
            print(f'{varname} <- {preview}')
            print(
            '    attention: This object is a generator.\n'
            '    Its values will be consumed after iteration.\n'
            '    Please assign the returned generator to a variable before using it.'
            )
            return keep
        
        if isinstance(test_variable, collections.abc.Iterator):
            keep, gen, counter= itertools.tee(test_variable,3)
            count = sum(1 for _ in zip(gen, range(self.limit)))
            if(count >=self.limit):
                count =self.limit
                print(f'    note: The iterator has more than {self.limit} items. Only the first {self.limit} items will be previewed.')
            preview = list(itertools.islice(counter,count))
            print(f'{varname} <- {preview}')
            print(
            '    attention: This object is a iterator.\n'
            '    Its values will be consumed after iteration.\n'
            '    Please assign the returned iterator to a variable before using it.'
            )
            return keep
        
        if isinstance(test_variable, list):
            printvalue += '['
            for value in test_variable:
                printvalue += f'{value}, '
            printvalue = printvalue[:-2]
            printvalue += ']'
            print(f'{varname} <- {printvalue} ')
            return
        
        if isinstance(test_variable, tuple):
            printvalue += '('
            for value in test_variable:
                printvalue += f'{value}, '
            printvalue = printvalue[:-2]
            printvalue += ')'
            print(f'{varname} <- {printvalue} ')
            return
        
        if isinstance(test_variable, range):
            printvalue = f'start: {test_variable.start}, stop: {test_variable.stop}, step: {test_variable.step}'
            print(f'{varname} <- {test_variable} ')
            print(printvalue)
            return
        
        if isinstance(test_variable, dict):
            printvalue += '{'
            for key, value in test_variable.items():
                printvalue += f'{key}: {value}, '
            printvalue = printvalue[:-2]
            printvalue += '}'
            print(f'{varname} <- {printvalue} ')
            return

        if isinstance(test_variable, (set, frozenset)):
            printvalue += '{'
            for value in test_variable:
                printvalue += f'{value}, '
            printvalue = printvalue[:-2]
            printvalue += '}'
            print(f'{varname} <- {printvalue} ')
            return
        
        if hasattr(test_variable, "__dict__"):
            print(f"{varname} <- instance of {vartype.__name__}")
            for k, v in vars(test_variable).items():
                print(f"    {k}: {v}")
            return
        
        print(f'{varname} <- {repr(test_variable)}')
    
    def Makename(self, mesname, frame, codeline):
        start = codeline.find(mesname+'(')
        if start != -1:
            i = start + len('Varcheck(')
            depth = 1
            arg_expr = ""
            while i < len(codeline) and depth > 0:
                c = codeline[i]
                if c == '(':
                    depth += 1
                elif c ==')':
                    depth -= 1
                    if depth == 0:
                        break
                arg_expr += c
                i += 1
            varname = arg_expr.strip()
        return varname

VarPrint = VariablePrinter
