import collections.abc
import types
import itertools
import inspect


class VariablePrinter:
    def __init__(self,detail=0, limit=100000):
        self.detail = detail
        self.limit = limit  
    
    def Print_variable(self, test_variable, varname = 'variable'):
        if test_variable is None:
            print('None')
            return
        
        vartype = type(test_variable)
        printvalue = ''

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

VarPrint = VariablePrinter
