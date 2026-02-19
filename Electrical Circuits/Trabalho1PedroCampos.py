import numpy as np
import scipy as sp
#Vamos definir classes para ajudar na organizaçao do códgio
class Resistor():
    def __init__(self,elementos):
        R = elementos.split(' ')
        self.identificacao = R[0]
        self.origem  = int(R[1])
        self.destino = int(R[2])
        self.valor   = int(R[3])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.origem] += 1/self.valor
        MG[self.origem,self.destino] += -1/self.valor
        MG[self.destino,self.destino] += +1/self.valor
        MG[self.destino,self.origem] += -1/self.valor
        return MG
class Fonte_independente():
    def __init__(self,elementos):
        I = elementos.split(' ')
        self.identificacao = I[0]
        self.origem  = int(I[1])
        self.destino = int(I[2])
        self.valor   = int(I[4])
    def adicionar_estampa(self,I):
        I[self.origem,0] += -self.valor
        I[self.destino,0] += self.valor
        return I
class Fonte_controlada():
    def __init__(self,elementos):
        G = elementos.split(' ')
        self.identificacao = G[0]
        self.origem  = int(G[1])
        self.destino = int(G[2])
        self.positivo = int(G[3])
        self.negativo = int(G[4])
        self.valor   = int(G[5])
    def adicionar_estampa(self,MG):
        MG[self.origem,self.positivo] += self.valor
        MG[self.origem,self.negativo] -= self.valor
        MG[self.destino,self.positivo] -= self.valor
        MG[self.destino,self.negativo] += self.valor
        return MG
def main(netlist):
    #Parte 1: leitura da Netlist
    with open(netlist, 'r') as arquivo:
        linhas = []
        for linha in arquivo:
            linha = linha.strip()  # Remover linhas em branco
            if linha and not linha.startswith('*'):  # Remover comentários
                linhas.append(linha)
    #Parte 2:separar os componentes e achar o número de nós
    R = []
    FCI = []
    FCD = []
    Node_numbers = []
    for ramo in linhas:
        if ramo[0]=='R':
            """separei as informacoes contidas na netlist do ramo
            para pegar o nó de origem e o de chegada"""
            Node_numbers.append(ramo.split(' ')[1])
            Node_numbers.append(ramo.split(' ')[2])
            R.append(ramo)
        elif ramo[0]=='I':
            Node_numbers.append(ramo.split(' ')[1])
            Node_numbers.append(ramo.split(' ')[2])
            FCI.append(ramo)
        else:
            Node_numbers.append(ramo.split(' ')[1])
            Node_numbers.append(ramo.split(' ')[2])
            Node_numbers.append(ramo.split(' ')[3])
            Node_numbers.append(ramo.split(' ')[4])
            FCD.append(ramo)
    Node_numbers = int(max(Node_numbers))+1
    """print(R)
    print(FCI)
    print(FCD)
    print(Node_numbers)"""
    #Parte 3:Vamos criar as matrizes
    MG = np.zeros([Node_numbers,Node_numbers])
    #print(MG)
    #print()
    I = np.zeros([Node_numbers,1])
    #print(I)
    #print()
    #Parte 4: vou criar os elementos para as classes definidas anteriormente 
    Resisores = []
    FontesD = []
    FontesI =[]
    for resistor in R:
        resistor = Resistor(resistor)
        #print(resistor.identificacao,resistor.valor,'\n')
        Resisores.append(resistor)
    for Fonte in FCI:
        Fonte = Fonte_independente(Fonte)
        #print(Fonte.identificacao,Fonte.valor,'\n')
        FontesI.append(Fonte)
    for Fonte in FCD:
        Fonte = Fonte_controlada(Fonte)
        #print(Fonte.identificacao,Fonte.valor,'\n')
        FontesD.append(Fonte)
    #print(Resisores)
    #print(FontesI)
    #print(FontesD)
    #Parte 5: Adicionar as estampas nas matrizes
    for resistor in Resisores:
        MG = resistor.adicionar_estampa(MG)
        #print(MG)    
    for Fonte in FontesI:
        I = Fonte.adicionar_estampa(I)
        #print(I)
    for Fonte in FontesD:
        MG = Fonte.adicionar_estampa(MG)
        #print(MG)
    #Parte 6: retirar as linhas e colunas que correspondem ao terra
    G = MG[1:,1:]
    I = I[1:,:]
    #print(G)
    #print(I)
    #Parte 7: resolver o sistema e retornar o array
    e = np.linalg.solve(G,I)
    #print(e)
    return np.transpose(e)

#Main('netlist0.txt')
#main('netlist1.txt')
#print()
#main('netlist2.txt')
#print()
#main('netlist3.txt')