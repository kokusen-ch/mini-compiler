import ply.lex as lex

reserved = {'print': 'PRINT', 'let': 'LET', 'if': 'IF',
            'else': 'ELSE', 'while': 'WHILE'}

tokens = ('NUMBER', 'ASSIGN', 'ID',
          'PLUS', 'MINUS', 'MULTIPLICATION', 'DIVIDE',
          'LPAREN', 'RPAREN', 'LCBRACE', 'RCBRACE', 'SEMICOLON',
          'EQUALITY', 'NOEQUALITY', 'LESS', 'LEQUAL',
          'GREATER', 'GEQUAL') + tuple(reserved.values())

t_PLUS = r'\+'
t_MINUS = r'-'
t_MULTIPLICATION = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_ASSIGN = r'='
t_LCBRACE = r'\{'
t_RCBRACE = r'\}'
t_SEMICOLON = r';'
t_EQUALITY = r'=='
t_NOEQUALITY = r'!='
t_LESS = r'<'
t_LEQUAL = r'<='
t_GREATER = r'>'
t_GEQUAL = r'>='
t_ignore = ' \t\r'

def t_COMMENT(t):
    r'//.*'
    pass

def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

def t_ID(t):
    r'[A-Za-z_][A-Za-z0-9_]*'
    t.type = reserved.get(t.value, 'ID')
    return t

def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"illegal character, '{t.value[0]}' - Line: {t.lineno}")
    t.lexer.skip(1)

lexer = lex.lex()

if __name__ == '__main__':
    lexer.input("""// test
let x = 10;
if (x >= 5) { print(x); }
@""")
    for tok in lexer:
        print(tok.lineno, tok.type, tok.value)