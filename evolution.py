import random
import numpy as np

# Целевая функция, которую мы хотим минимизировать
def objective_function(x):
    return x**2 + 10*np.sin(x)

class Individual:
    def __init__(self, value=None):
        if value is None:
            # Генерируем случайное число в диапазоне [-10, 10]
            self.value = random.uniform(-10, 10)
        else:
            self.value = value
    
    def fitness(self):
        # Приспособленность равна значению целевой функции
        return objective_function(self.value)
    
    def mutate(self):
        # Мутация: добавляем небольшой шум
        noise = random.gauss(0, 0.1)
        self.value += noise

class EvolutionaryAlgorithm:
    def __init__(self, population_size=50, mutation_rate=0.1, max_generations=100):
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.max_generations = max_generations
    
    def run(self):
        # Создаем популяцию случайных индивидов
        population = [Individual() for _ in range(self.population_size)]
        
        best_solution = None
        best_fitness = float('inf')
        
        for generation in range(self.max_generations):
            # Оцениваем приспособленность всех индивидов
            fitnesses = [(individual.fitness(), individual) for individual in population]
            
            # Сортируем по приспособленности
            sorted_population = sorted(fitnesses, key=lambda x: x[0])
            
            # Берём лучших особей (элитизм)
            elite_count = int(len(population)*0.1)
            elites = [indiv[1] for indiv in sorted_population[:elite_count]]
            
            new_population = []
            
            # Добавляем элиту в новую популяцию
            new_population.extend(elites)
            
            while len(new_population) < self.population_size:
                parent = random.choice(sorted_population)[1]
                
                child = Individual(value=parent.value)
                
                # Применяем мутацию
                if random.random() < self.mutation_rate:
                    child.mutate()
                    
                new_population.append(child)
            
            # Обновляем популяцию
            population = new_population
            
            current_best = min([individual.fitness() for individual in population])
            
            print(f'Generation {generation+1}, Best Fitness: {current_best}')
            
            if current_best < best_fitness:
                best_fitness = current_best
                best_solution = min(population, key=lambda ind: ind.fitness())
        
        return best_solution.value, best_fitness


if __name__ == "__main__":
    ea = EvolutionaryAlgorithm()
    solution, fitness = ea.run()
    print(f'\nBest Solution Found: {solution}, Fitness Value: {fitness}')