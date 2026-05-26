
from typing import List
import random
import string
from wordfreq import top_n_list
import math
import time

allowed_chars = string.ascii_letters + string.digits + \
    string.punctuation + " ĄĆĘŁŃÓŚŹŻąćęłńóśźż\n"

population_size = 100
generation_count = 10000
crossover_rate = 0.95
mutation_rate = 0.99
elitism_rate = 0.05

elitism_count = math.ceil(population_size * elitism_rate)

default_fitness = -1000
heuretic_seeded_passwords_count = 15
tournament_size = 3
max_password_size = 300
password = """
Szanowny Panie, Szanowni Państwo

Obawiam się, że tym razem odpowiedź musi być niestety nieco dłuższa. Znudzonych ewentualnym czytaniem z góry przepraszam.

Zatem:
Rzeczonej kwestii nie można załatwiać na zasadzie wymiany postów z pojedynczą osobą. Widząc tylko Pana post, nie mam absolutnie żadnej wiedzy odnośnie ważnych aspektów Pana reprezentatywności. Póki co, jest Pan jak gdyby wyłącznie prywatną osobą, reprezentującą wyłącznie swój prywatny pogląd. A jeżeli inne osoby mają odmienną opinię? A jak potraktować osoby które jednak trzymały się warunków i zadanie już zaliczyły lub zaliczą w 
"""


class Individual:
    def __init__(self, char_arr: str, fitness: int = default_fitness):
        self.__char_arr: str = char_arr
        self.__fitness: int = fitness

    def get_char_arr(self) -> str:
        return self.__char_arr

    def set_char_arr(self, char_arr: str) -> None:
        self.__char_arr = char_arr

    def add_char(self, var: str) -> None:
        self.__char_arr += var

    def get_fitness(self) -> int:
        return self.__fitness

    def set_fitness(self, new_fitness: int) -> None:
        self.__fitness = new_fitness

    def __lt__(self, another_individual: Individual) -> bool:
        return self.get_fitness() < another_individual.get_fitness()

    def __gt__(self, another_individual: Individual) -> bool:
        return self.get_fitness() > another_individual.get_fitness()

    def __repr__(self) -> str:
        return f"accuracy: {self.get_fitness()}, password: {self.get_char_arr()}"

# Złożoność obliczeniowa O(min(n,m)) gdzie n = len(current_guess.get_char_arr()) m = len(password)


def evaluate(current_guess: Individual, password: str) -> None:
    if current_guess.get_fitness() == default_fitness:
        len_guess = len(current_guess.get_char_arr())
        len_pass = len(password)

        eval_len = min(len_guess, len_pass)
        current_fitness = 0
        for idx in range(eval_len):
            if current_guess.get_char_arr()[idx] == password[idx]:
                current_fitness += 10
        current_fitness -= abs(len_guess - len_pass)
        current_guess.set_fitness(current_fitness)


# złożoność O(n) gdzie n = len(current_guess)
def mutate(current_guess: str) -> str:
    potential_answers: List[str] = ["insert", "delete", "change"]
    current_action: str = random.choice(potential_answers)
    if current_action == "insert":
        if len(current_guess) <= 0:
            current_guess = random.choice(allowed_chars)
        else:
            insert_pos = random.randint(0, len(current_guess))
            current_guess = current_guess[0:insert_pos] + \
                random.choice(allowed_chars) + current_guess[insert_pos:]
    elif current_action == "delete":
        if len(current_guess) > 0:
            deletePos = random.randint(0, len(current_guess) - 1)
            current_guess = current_guess[0:deletePos] + \
                current_guess[deletePos + 1:]
    else:
        if len(current_guess) > 0:
            changePos = random.randint(0, len(current_guess) - 1)
            current_guess = current_guess[0:changePos] + random.choice(
                allowed_chars) + current_guess[changePos + 1: len(current_guess)]
    return current_guess

# złożoność O(max(n,m)) gdzie n - len(parent_one), m - len(parent_two)


def crossover(parent_one: str, parent_two: str) -> Individual:
    child: Individual = Individual("")
    len_parent_one: int = len(parent_one)
    len_parent_two: int = len(parent_two)

    end_smaller_parent: int = min(len_parent_one, len_parent_two)
    end_bigger_parent: int = max(len_parent_one, len_parent_two)

    smaller_parent: str = parent_one if end_smaller_parent == len_parent_one else parent_two
    bigger_parent: str = parent_two if end_bigger_parent == len_parent_two else parent_one

    for idx in range(end_smaller_parent):
        child.add_char(random.choice(
            [smaller_parent[idx], bigger_parent[idx]]))
    for idx in range(end_smaller_parent, end_bigger_parent):
        should_add: float = random.random()
        if should_add >= 0.5:
            child.add_char(bigger_parent[idx])

    return child

# złożoność O(n * m) gdzie n = winners_count, m = len(fighters_list)


def selectParents(potential_parents_arr: List[Individual], winners_count: int, fighters_count: int) -> List[Individual]:
    winners_list: List[Individual] = []
    fighters_list: List[Individual] = []
    for _ in range(winners_count):
        fighters_list = random.sample(potential_parents_arr, fighters_count)
        winners_list.append(max(fighters_list))

    return winners_list

 # złożoność O(k) gdzie k = random.randint(min(5,max_password_size), max_password_size)


def generate_random_password() -> str:
    size = random.randint(min(5, max_password_size), max_password_size)
    return "".join(random.choices(allowed_chars, k=size))


# złożoność O(k * max(a1, a2, a3, ..., ak)) gdzie k = to_fill_count, natomiast ai = random.randint(min(5, max_password_size)), max_password_size)
def fill_answers(destination: List[str], to_fill_count: int) -> None:
    for _ in range(to_fill_count):
        destination.append(generate_random_password())


# złożoność O(k * min(n,m)) gdzie k to len(source) a n = len(individual.get_char_arr()) m = len(password)
def evaluate_to_tab(destination: List[Individual], source: List[str]) -> None:
    for value in source:
        individual = Individual(value)
        evaluate(individual, password)
        destination.append(individual)


# złożoność O(k * min(n,m)) gdzie k to len(source) a n = len(individual.get_char_arr()) m = len(password)
def evaluate_in_tab(source: List[Individual]) -> None:
    for individual in source:
        evaluate(individual, password)


# tutaj
if __name__ == "__main__":
    # złożoność O(heuretic_seeded_passwords_count + (population_size - heuretic_seeded_passwords_count) * k) gdzie k = random.randint(min(5,max_password_size), max_password_size
    potential_answers_str: List[str] = top_n_list(
        "pl", heuretic_seeded_passwords_count)
    fill_answers(potential_answers_str, population_size -
                 heuretic_seeded_passwords_count)

    potential_answers: List[Individual] = []
    parents_arr: List[Individual] = []
    next_generation: List[Individual] = []

    # złożoność O(k * min(n,m)) gdzie k to len(potential_answers_str) a n = len(potential_answers_str[i]) m = len(password)
    evaluate_to_tab(potential_answers, potential_answers_str)

    # złożoność O(len(potential_answers) * log(len(potential_answers)))
    potential_answers.sort(reverse=True)

    # Złożoność pętli: O(generation_count * (E + P * T + (P - E) * (max(n, m) + n) + P * min(n, m) + P * log(P)))
    # gdzie:
    # G = generation_count
    # P = population_size
    # E = elitism_count
    # T = tournament_size
    # n = len(individual.get_char_arr())
    # m = len(password) (lub len(drugiego rodzica))

    for i in range(generation_count):
        start = time.perf_counter()
        # 1. Selekcja
        # do nowej generacji idzie x elementów elitarnych (najlepszych)
        # złożoność O(E) gdzie E = elitism_count
        next_generation.extend(potential_answers[:elitism_count])

        # złożoność O(E) gdzie E = elitism_count
        # elementy elitarne dodajemy do puli wygranych (parentow)
        parents_arr.extend(next_generation)

        # złożoność O(population_size-elitism_count * n * m) gdzie n = tournament_size, 1 <= m < n, m -> naturalna

        # dodajemy na reszte miejsc elementy które wygrały w turnieju
        parents_arr.extend(selectParents(potential_answers,
                           population_size - elitism_count, tournament_size))

        # złożoność O((P - E) * (max(n, m) + n))
        # gdzie:
        # P = population_size
        # E = elitism_count
        # n = len(child.get_char_arr())
        # m = len(parent_two.get_char_arr())

        for _ in range(population_size-elitism_count):
            # wybieramy dwóch parentóœ
            # złożoność O(1)
            parent_one, parent_two = random.sample(parents_arr, 2)
            # 2. Crossover
            # jeśli tak to wykonujemy unifrorm crossover, jesli nie to przypisujemy mu rodzica 1
            child: Individual | None = None

            if random.random() < crossover_rate:
                # złożoność O(max(n,m)) gdzie n - len(parent_one.get_char_arr()), m - len(parent_two.get_char_arr())
                child = crossover(parent_one.get_char_arr(),
                                  parent_two.get_char_arr())
                child.set_fitness(default_fitness)
            else:
                # złożoność O(1)
                child = Individual(parent_one.get_char_arr(),
                                   parent_one.get_fitness())

            # 3. Mutacja
            # jesli nastapi mutacja to zmieniamy zawartość stringa osobnika "child"
            if random.random() < mutation_rate:
                # złożoność O(n) gdzie n = len(child.get_char_arr())
                child.set_char_arr(mutate(child.get_char_arr()))
                child.set_fitness(default_fitness)
            # złożoność O(1)
            next_generation.append(child)

        # 4. Ustawienie nowej generacji
        potential_answers = next_generation
        # czyscimy tablice aby zrobic miejsce na nowa generacje w nastepnej generacji
        next_generation = []
        parents_arr = []
        # ponownie ewaluujemy fitness odpowiedzi ponieważ mogły pojawić się nowe odpowiedzi
        #  złożoność O(k * min(n,m)) gdzie k to len(potential_answers) a n = len(potential_answers[i].get_char_arr()) m = len(password)
        evaluate_in_tab(potential_answers)

        # złożoność O(n * log(n)) gdzie n = len(potential_answers)
        potential_answers.sort(reverse=True)
        end = time.perf_counter()
        # n = population_size
        # złożoność obliczeniowa O(n)
        if i % 10 == 0:
            average_fitness = 0
            standard_deviation = 0
            sum_standard_power_two = 0
            for individual in potential_answers:
                average_fitness += individual.get_fitness()
                sum_standard_power_two += individual.get_fitness() ** 2
            standard_deviation = math.sqrt(abs(sum_standard_power_two/len(
                potential_answers) - (average_fitness / len(potential_answers)) ** 2))
            average_fitness /= len(potential_answers)

            print(f"genearcja: {i}")
            print(f"\npassword: {potential_answers[0]}\n")
            print(
                f"fitness: {potential_answers[0].get_fitness()}, average_fitness: {average_fitness}, time: {end-start}s, standard deviation: {standard_deviation}\n")
