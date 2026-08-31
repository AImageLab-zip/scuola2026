# def farfallino_encode(s: str) -> str:
#     ris = ''
#     for c in s:
#         ris += c
#         if c in 'aeiouAEIOUàèéìòùÀÈÉÌÒÙ':
#             ris += 'f' + c
#     return ris
def farfallino_encode(s: str) -> str:
    return (s.replace('a', 'afa')
            .replace('e', 'efe')
            .replace('i', 'ifi')
            .replace('o', 'ofo')
            .replace('u', 'ufu'))

# def translate(s: str, from_lst: str, to_lst: str) -> str:
#     ris = ''
#     trans = dict(zip(from_lst, to_lst))
#     for c in s:
#         ris += trans.get(c, c)
#     return ris

def translate(s: str, from_lst: str, to_lst: str) -> str:
    trans = str.maketrans(from_lst, to_lst)
    return s.translate(trans)

# def translate(s: str, from_lst: str, to_lst: str) -> str:
#     ris = ''
#     for c in s:
#         pos = from_lst.find(c)
#         if pos != -1:
#             ris += to_lst[pos]
#         else:
#             ris += c
#     return ris


if __name__ == '__main__':
    print(farfallino_encode('ciao'))
    print(farfallino_encode('aiuola'))
    print(farfallino_encode('Questa è una prova'))
    print(farfallino_encode('QUESTA È UNA PROVA'))

    print(translate('ciao', 'abdc', 'wxzy'))
    print(translate('abcdefghijklmnopqrstuvwxyz',
                    'abcdefghijklmnopqrstuvwxyz',
                    'zyxwvutsrqponmlkjihgfedcba'))
