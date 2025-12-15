
def open_arq(nome):
    arq= open(nome+'.txt',"w")
    line=input("Digite o texto do arquivo")
    arq.write(line)

    arq.close()
    return None


nome=str(input("digite nome do arquivo"))

open_arq(nome)
