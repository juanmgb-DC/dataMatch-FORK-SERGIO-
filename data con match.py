from curses.ascii import isdigit


class Data:
    def __init__(self, dia, *mesAno):
        match dia:
            case int():
                match mesAno:
                    case (mes,ano):
                        self.setAno(ano)
                        self.setMes(mes)
                        self.setDia(dia)

            case str(data):
                if isdigit(data):
                    dia = int(dia)

                    self.setDia(dia), self.setMes(mesAno[0]), self.setAno(mesAno[1])
                else:
                    raise ValueError("el string tiene que estar conformado por numeros")
            case _:
                raise ValueError('Operador no válido')
    def setAno(self, ano):
        if ano >= 0:
            self.__ano = ano

        else:
           raise ValueError ("mondongo")

    def setMes(self, mes):
            if mes > 0 and mes < 13:
                self.__mes = mes

            else:
                raise ValueError("mes fail")


    def setDia(self, dia):
            if dia > 0 and dia < 32:
                self.__dia = dia

            else:
                raise ValueError("dia fail")

    def setComprobar(self, dia, mes, ano):
        if type(dia) == 0 or type(mes) == 0 or type(ano) == 0:
            dia = 0
            mes = 0
            ano = 0
        if mes == 2:
            if dia < 28 or dia > 0:
                self.__dia = 0
                self.__mes = 0
                self.__ano = 0
        return self.dia, self.mes, self.ano


    def getAno(self):
        return self.__ano

    def getMes(self):
        return self.__mes

    def getDia(self):
        return self.__dia

    def getComprobar(self):
        return self.__dia, self.__mes, self.__ano

    def aCadea(self):
                cadeaData = "Horario: \n\t dia= " + str(self.__dia) + "\n\t mes = " + str(self.__mes) + "\n\t ano = " + str(
                    self.__ano)
                return cadeaData


data = Data(1,[11,2003])
data2 = Data(1,[12,2007])
print(data.aCadea())
