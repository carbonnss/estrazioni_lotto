from operator import itemgetter

def leggi_storico(nome_file, ruota1, ruota2):

    lista_ruota1 = []
    lista_ruota2 = []
    with open(nome_file, 'r', encoding='utf-8') as f:

        set_ruote = set()
        for line in f:
            campi = line.rstrip().split()
            set_ruote.add(campi[1])
            if campi[1] == ruota1:
                lista_ruota1.append({'data': campi[0],
                                    'l_num': campi[2:],
                                    'ruota': campi[1]})
            if campi[1] == ruota2:
                lista_ruota2.append({'data': campi[0],
                                    'l_num': campi[2:],
                                    'ruota': campi[1]})

    #print(lista_ruota1)
    #print(lista_ruota2)
    return lista_ruota1, lista_ruota2, set_ruote

def trova_numeri(l_ruota1, l_ruota2):

    lista_numeri = []
    for uno in l_ruota1:
        for due in l_ruota2:
            for i in range(len(due['l_num'])):
                if uno['data'] == due['data']:
                    if due['l_num'][i] in uno['l_num']:
                        print(f"Numero comune {due['l_num'][i]} in data {uno['data']}")
                        lista_numeri.append(due['l_num'][i])

    return lista_numeri

def trova_frequenze(l_num):

    print("\nNUMERO      Frequenza")
    print("______      _________")

    non_ripetuti = set()
    for numero in l_num:
        non_ripetuti.add(numero)

    numeri = []
    for n in non_ripetuti:
        numeri.append({'num': n,
                       'frq': l_num.count(n)})


    for x in sorted(numeri, key=itemgetter('frq'), reverse=True):
        print(f"{x['num']:>6} {x['frq']:>13}")
def main():
    ruota1 = 'to'.upper()
    ruota2 = 'mi'.upper()

    lista_ruota1, lista_ruota2, set_ruote = leggi_storico('storico01-oggi.txt', ruota1, ruota2)
    print(f"Ruote disponibili:", end = ' ')
    for element in set_ruote:
        print(f"{element}", end=' ')
    print()
    lista_numeri = trova_numeri(lista_ruota1, lista_ruota2)

    trova_frequenze(lista_numeri)



main()
