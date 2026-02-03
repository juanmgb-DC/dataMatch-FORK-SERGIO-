case list(dia):
if isdigit(dia):
    self.setDia(dia), self.setMes(mes), self.setAno(ano)
case
tuple(dia):
if isdigit(dia):
    self.setDia(dia), self.setMes(mes), self.setAno(ano)

case str(dia):
                if isdigit(dia):
                    dia = int(dia)

                    self.setDia(dia), self.setMes(mes), self.setAno(ano)
                else:
                    raise ValueError("el string tiene que estar conformado por numeros")
