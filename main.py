from operator import itemgetter

def leggi_storico(nome_file):
    infile = open(nome_file, "r", encoding="utf-8")
    lines = infile.readlines()

    lista_diz = []
    lista_ID = []
    for line in lines:
        line = line.rstrip()
        campo = line.split("\t")
        lista_ID.append(campo[1])
        indice_inizio = campo.index(campo[2])
        lista_numeri = [campo[indice_inizio:]]

        diz = {'data': campo[0],
               'ID': campo[1],
               'l_numeri': lista_numeri}

        lista_diz.append(diz)


    #print(lista_diz)
    infile.close()
    return lista_diz

def ruote_disponibili(lista_diz):

    insieme_ID = set()
    for diz in lista_diz:
        insieme_ID.add(diz['ID'])

    return insieme_ID

def trova_ruota1(ruota1, lista_diz):

    lista_ruota1 = []
    for diz in lista_diz:
        if diz['ID'] == ruota1:
            informazioni_ruota1 = {"data": diz['data'],
                                   "numeri": diz['l_numeri']}
            lista_ruota1.append(informazioni_ruota1)

    return lista_ruota1

def trova_ruota2(ruota2, lista_diz):

    lista_ruota2 = []
    for diz in lista_diz:
        if diz['ID'] == ruota2:
            informazioni_ruota2 = {"data": diz['data'],
                                   "numeri": diz['l_numeri']}
            lista_ruota2.append(informazioni_ruota2)

    return lista_ruota2

def confronto_ruote(lista_ruota1, lista_ruota2):
    lista_numeri = []
    for ruota1 in lista_ruota1:
        for ruota2 in lista_ruota2:
            if ruota1['data'] == ruota2['data']:
                data = ruota1['data']


                for numero in ruota1['numeri']:
                    for n in numero:
                        for NUMERO in ruota2['numeri']:
                            for N in NUMERO:
                                if n == N:
                                    print(f"Numero comune {n} in data {data}")
                                    lista_numeri.append(n)


    return lista_numeri


def frequenza(lista_num):

    lista_numeri_non_ripetuti = []
    lista_diz = []
    for n in lista_num:
        if n not in lista_numeri_non_ripetuti:
            diz = {"numero": n,
                   "frequenze": lista_num.count(n)}
            lista_numeri_non_ripetuti.append(n)
            lista_diz.append(diz)

    tabella = sorted(lista_diz, key=itemgetter("frequenze"), reverse=True)

    print("\nNUMERO   FREQUENZA")
    print("------   ---------")
    for i in tabella:
        print(f"{i['numero']:>6}{i['frequenze']:12}")




    #for num in lista_num:




def main():
    try:
        lista_diz = leggi_storico("storico01-oggi.txt")
    except FileNotFoundError:
        print("file non trovato")

    insieme_ID = ruote_disponibili(lista_diz)
    print(f" ruote disponibili: {sorted(insieme_ID)}")

    ruota1 = input("inserisci la prima ruota: ")
    ruota2 = input("inserisci la seconda ruota: ")
    print()

    lista_ruota1 = trova_ruota1(ruota1, lista_diz)
    lista_ruota2 = trova_ruota2(ruota2, lista_diz)

    lista_num = confronto_ruote(lista_ruota1, lista_ruota2)

    frequenza(lista_num)


main()
