from typing import List
import random
import math
import time

default_fitness = -10000
# Miasta: 0, 1, 2, 3, 4
# Indeksy: 0  1   2   3   4
distance_matrix = [
    [0,  45,  73,  21,  88,  12,  56,  92,  34,  67,  81,  14,  49,  27,  60],
    [45,   0,  38,  64,  51,  40,  85,  19,  76,  22,  59,  48,  31,  83,  72],
    [73,  38,   0,  55,  29,  68,  42,  77,  15,  91,  33,  62,  84,  50,  18],
    [21,  64,  55,   0,  71,  25,  39,  58,  82,  46,  13,  79,  24,  66,  93],
    [88,  51,  29,  71,   0,  95,  63,  36,  47,  11,  86,  53,  75,  41,  28],
    [12,  40,  68,  25,  95,   0,  74,  89,  52,  37,  61,  16,  90,  32,  44],
    [56,  85,  42,  39,  63,  74,   0,  26,  69,  57,  94,  43,  17,  80,  35],
    [92,  19,  77,  58,  36,  89,  26,   0,  87,  65,  23,  70,  54,  96,  49],
    [34,  76,  15,  82,  47,  52,  69,  87,   0,  78,  30,  81,  60,  20,  97],
    [67,  22,  91,  46,  11,  37,  57,  65,  78,   0,  51,  28,  88,  73,  42],
    [81,  59,  33,  13,  86,  61,  94,  23,  30,  51,   0,  64,  38,  55,  21],
    [14,  48,  62,  79,  53,  16,  43,  70,  81,  28,  64,   0,  71,  92,  63],
    [49,  31,  84,  24,  75,  90,  17,  54,  60,  88,  38,  71,   0,  19,  85],
    [27,  83,  50,  66,  41,  32,  80,  96,  20,  73,  55,  92,  19,   0,  58],
    [60,  72,  18,  93,  28,  44,  35,  49,  97,  42,  21,  63,  85,  58,   0]
]


class Individual:
    def __init__(self, tour: List[int], fitness: float = default_fitness):
        self.__tour: List[int] = tour
        self.__fitness: float = fitness

    def get_tour(self) -> List[int]:
        return self.__tour

    def set_tour(self, tour: List[int]) -> None:
        self.__tour = tour

    def swap_two_towns(self, position_one: int, position_two: int) -> None:
        self.__tour[position_one], self.__tour[position_two] = self.__tour[position_two], self.__tour[position_one]

    def add_town(self, town: int) -> None:
        self.__tour.append(town)

    def get_fitness(self) -> float:
        return self.__fitness

    def set_fitness(self, new_fitness) -> None:
        self.__fitness = new_fitness

    def __lt__(self, another_tour) -> bool:
        return self.get_fitness() < another_tour.get_fitness()

    def __gt__(self, another_tour) -> bool:
        return self.get_fitness() > another_tour.get_fitness()

    def __repr__(self) -> str:
        return f"edges: {self.get_tour()}, fitness: {self.get_fitness()}"


# złożoność obliczeniowa: O(n) gdzie n = len(current_guess.get_tour()) - 1
def evaluate(current_guess: Individual) -> None:
    fitness = 0
    if current_guess.get_fitness() == default_fitness:
        for idx in range(len(current_guess.get_tour())-1):
            from_edge: int = current_guess.get_tour()[idx]
            to_edge: int = current_guess.get_tour()[idx + 1]

            fitness += distance_matrix[from_edge][to_edge]
        current_guess.set_fitness(fitness)


# złożoność obliczeniowa: O(R) gdzie R = (end - start)
def mutate(current_guess: Individual) -> None:
    if len(current_guess.get_tour()) >= 2:
        pos_one, pos_two = random.sample(
            range(len(current_guess.get_tour())), 2)
        start = min(pos_one, pos_two)
        end = max(pos_one, pos_two)

        tour = current_guess.get_tour()
        tour[start:end+1] = reversed(tour[start:end+1])
        current_guess.set_tour(tour)

# n = len(parent_one)
# złożoność obliczeniowa: O(n)


def crossover(
        parent_one: List[int], parent_two: List[int]) -> Individual:
    already_in = set()

    pos_one, pos_two = random.sample(range(len(parent_one)), 2)
    starting_point = pos_one if pos_one < pos_two else pos_two
    ending_point = pos_one if pos_one > pos_two else pos_two

    parent_lenght = len(parent_one)

    # złożoność O(n)
    child = [-1] * parent_lenght
    # złożoność O(R)
    for idx in range(starting_point, ending_point + 1):
        child[idx] = parent_one[idx]
        already_in.add(parent_one[idx])
    starting_point = ending_point + 1
    adding_point = ending_point + 1

    # złożoność O(n)
    for idx in range(starting_point, starting_point + parent_lenght):
        curr_idx = idx % parent_lenght
        adding_point = adding_point % parent_lenght
        if parent_two[curr_idx] not in already_in:
            child[adding_point] = parent_two[curr_idx]
            adding_point += 1
            already_in.add(parent_two[curr_idx])
    return Individual(child, default_fitness)

# w = winners_count
# f = fighters_count
# złożoność obliczeniowa: O(w * f)


def selectParents(potential_parents_arr: List[Individual], winners_count: int, fighters_count: int) -> List[Individual]:
    winners_list: List[Individual] = []
    fighters_list: List[Individual] = []
    for _ in range(winners_count):
        fighters_list = random.sample(potential_parents_arr, fighters_count)
        winners_list.append(min(fighters_list))

    return winners_list
# c = num_cities
# złożoność obliczeniowa: O(c)


def generate_random_combination(num_cities: int) -> Individual:
    return Individual(random.sample(range(num_cities), num_cities))

# t = to_fill_count
# d = len(distance_matrix)
# złożoność obliczeniowa O(t * d)


def fill_answers(destination: List[Individual], to_fill_count: int) -> None:
    for _ in range(to_fill_count):
        destination.append(generate_random_combination(len(distance_matrix)))

# s = len(source)
# pi = len(source[i])
# złożoność obliczeniowa O(s * max(p1,p2,...,pk))


def evaluate_in_tab(source: List[Individual]) -> None:
    for individual in source:
        evaluate(individual)


population_size = 500      # Różnorodność genetyczna
generation_count = 5000    # Czas na ewolucję
crossover_rate = 0.90      # 90% szans na krzyżowanie
mutation_rate = 0.10      # 5% szans na mutację
elitism_rate = 0.02        # 2% najlepszych przeżywa (4 osobniki)
tournament_size = 2        # Umiarkowana presja selekcyjna


elitism_count = math.ceil(population_size * elitism_rate)


if __name__ == "__main__":
    potential_answers: List[Individual] = []
    parents_arr: List[Individual] = []
    next_generation: List[Individual] = []

    # złożoność O(population_size)
    fill_answers(potential_answers, population_size)

    # s = len(potential_answers)
    # pi = len(potential_answers[i])
    # złożoność obliczeniowa O(s * max(p1,p2,...,pk))
    evaluate_in_tab(potential_answers)

    # p = len(potential_answers)
    # złożoność oblieczeniowa: O(p * log(p))
    potential_answers.sort()

    # n = len(len(distance_matrix[0]))
    # złożoność obliczeniowa: O(generation_count * ((population_size-elitism_count) * n))
    for i in range(generation_count):
        start = time.perf_counter()

        # 1. Selekcja
        # do nowej generacji idzie x elementów elitarnych (najlepszych)
        # E = elitism_count
        # złożoność oblieczeniowa: O(E)
        next_generation.extend(potential_answers[:elitism_count])

        # E = elitism_count
        # złożoność oblieczeniowa: O(E)
        parents_arr.extend(next_generation)

        # dodajemy na reszte miejsc elementy które wygrały w turnieju
        # w = population_size-elitism_count
        # f = tournament_size
        # złożoność obliczeniowa: O(w * f)
        parents_arr.extend(selectParents(potential_answers,
                           population_size - elitism_count, tournament_size))

        # n = len(parent_one)
        # pos_one -> unikalny indeks parent_one
        # pos_two -> unikalny indeks parent_two
        # start = min(pos_one, pos_two)
        # end = max(pos_one, pos_two)
        # R = (end - start)
        # s = len(potential_answers)
        # pi = len(potential_answers[i])
        # P = len(potential_answers)
        # złożoność oblieczeniowa: O(population_size-elitism_count * (O(n) + O(R) + (s * max(p1,p2,...,pi))) + P * log(P))
        # czyli O((population_size-elitism_count) * n)
        for _ in range(population_size-elitism_count):
            # wybieramy dwóch parentóœ
            parent_one, parent_two = random.sample(parents_arr, 2)
            # 2. Crossover
            # jeśli tak to wykonujemy unifrorm crossover, jesli nie to przypisujemy mu rodzica 1
            child: Individual | None = None
            if random.random() < crossover_rate:
                # n = len(parent_one)
                # złożoność obliczeniowa: O(n)
                child = crossover(parent_one.get_tour(), parent_two.get_tour())
                child.set_fitness(default_fitness)
            else:
                # n = len(parent_one.get_tour())
                # złożoność obliczeniowa: O(n)
                child = Individual(parent_one.get_tour().copy(),
                                   parent_one.get_fitness())

            # 3. Mutacja
            # jesli nastapi mutacja to zmieniamy zawartość stringa osobnika "child"
            if random.random() < mutation_rate:
                # pos_one -> unikalny indeks parent_one
                # pos_two -> unikalny indeks parent_two
                # start = min(pos_one, pos_two)
                # end = max(pos_one, pos_two)

                # złożoność obliczeniowa: O(R) gdzie R = (end - start)
                mutate(child)
                child.set_fitness(default_fitness)

            next_generation.append(child)

        # 4. Ustawienie nowej generacji
        potential_answers = next_generation
        # czyscimy tablice aby zrobic miejsce na nowa generacje w nastepnej generacji
        next_generation = []
        parents_arr = []
        # ponownie ewaluujemy fitness odpowiedzi ponieważ mogły pojawić się nowe odpowiedzi
        # s = len(potential_answers)
        # pi = len(potential_answers[i])
        # złożoność obliczeniowa O(s * max(p1,p2,...,pk))
        evaluate_in_tab(potential_answers)

        # P = len(potential_answers)
        # złożonosc O(P * log(P))
        potential_answers.sort()

        end = time.perf_counter()
        # n = population_size
        # złożoność O(n)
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
            print(
                f"\n\n\ncombination: {potential_answers[0].get_tour()}\n\n\n, fitness: {potential_answers[0].get_fitness()}, average_fitness: {average_fitness}, time: {end-start}s, standard deviation: {standard_deviation}")
