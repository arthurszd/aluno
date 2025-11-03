from pessoa import Pessoa
from disciplina import Disciplina

class Aluno(Pessoa):
    def __init__(self, nome, matricula, curso):
        super().__init__(nome)
        self.matricula = matricula
        self.curso = curso
        self.disciplinas = []
        self.notas_por_disciplina = {}

    def matricular(self, disciplina: Disciplina):
        if disciplina not in self.disciplinas:
            self.disciplinas.append(disciplina)
        self.notas_por_disciplina.setdefault(disciplina.nome, [])

    def adicionar_nota(self, disciplina: Disciplina, nota: float):
        if disciplina.nome not in self.notas_por_disciplina:
            self.matricular(disciplina)
        self.notas_por_disciplina[disciplina.nome].append(nota)

    def media_em(self, disciplina: Disciplina) -> float:
        notas = self.notas_por_disciplina.get(disciplina.nome, [])
        return sum(notas) / len(notas) if notas else 0.0

    def media_geral(self) -> float:
        medias = [self.media_em(d) for d in self.disciplinas if self.media_em(d) > 0]
        return sum(medias) / len(medias) if medias else 0.0

    def exibir_informacoes(self):
        print(f"\nAluno: {self.nome} | Matrícula: {self.matricula} | Curso: {self.curso}")

    def exibir_boletim(self):
        self.exibir_informacoes()
        if not self.disciplinas:
            print("Sem disciplinas matriculadas.")
            return
        for d in self.disciplinas:
            notas = self.notas_por_disciplina.get(d.nome, [])
            media = self.media_em(d)
            d.exibir_informacoes()
            print(f"  Notas: {notas if notas else '—'}")
            print(f"  Média: {media:.1f}")
        print(f"MÉDIA GERAL: {self.media_geral():.1f}")
