import random










class SPL_KNN:
    def __init__(self, list_of_param: list[int], comand=None):
        self.list_of_param: list[int] = list_of_param
        if len(list_of_param) == 10:
            print("SPL приняло параметры")
        if comand:
            random.seed(comand)

    def calculate_med(self):
        index_type_1 = [1, 3, 6, 10, 13]
        index_type_1_1 = [8, 14]
        index_type_2 = [4, 5, 7, 8, 14]
        index_type_2_1 = [3, 1, 9]
        index_type_3 = [9, 12, 15]
        index_type_3_1 = [5, 3, 6]

        p1 = round(sum(self.list_of_param[0:3])/3, 2)
        p2 = round((sum(self.list_of_param[3:7])/4)*0.75, 2)
        p3 = round(sum(self.list_of_param[7:10]) / 3, 2)

        while p1 == p2 or p1 == p3 or p2 == p3:
            if p1 == p2:
                p1 += 0.1
            elif p1 == p3:
                p1 += 0.1
            elif p2 == p3:
                p2 += 0.1

        p1 = round(p1, 2)
        p2 = round(p2, 2)
        p3 = round(p3, 2)

        chosen_p = max(p1, p2, p3)

        result_list = []

        if chosen_p == p1:
            print(f"    {p1}")
            result_list = index_type_1.copy()
            random.shuffle(result_list)
            posibility = [random.randrange(90, 100) + round(random.random(), 2),
                          random.randrange(85, 90) + round(random.random(), 2),
                          random.randrange(70, 80) + round(random.random(), 2),
                          random.randrange(65, 70) + round(random.random(), 2),
                          random.randrange(50, 65) + round(random.random(), 2)]
            result_list = list(map(lambda x: [x[0], x[1]], list(zip(result_list, posibility))))

            ins1 = random.randrange(1, 5)

            if random.randrange(0, 5) == 3:
                result_list[ins1][0] = random.sample(index_type_1_1, 1)[0]

            if random.randrange(0, 5) == 2:
                result_list[ins1-1][0] = random.sample(index_type_1_1, 1)[0]

        elif chosen_p == p2:
            print(f"    {p2}")
            result_list = index_type_2.copy()
            random.shuffle(result_list)
            posibility = [random.randrange(90, 100) + round(random.random(), 2),
                          random.randrange(85, 90) + round(random.random(), 2),
                          random.randrange(70, 80) + round(random.random(), 2),
                          random.randrange(65, 70) + round(random.random(), 2),
                          random.randrange(50, 65) + round(random.random(), 2)]
            result_list = list(map(lambda x: [x[0], x[1]], list(zip(result_list, posibility))))

            ins1 = random.randrange(1, 5)

            if random.randrange(0, 5) == 3:
                result_list[ins1][0] = random.sample(index_type_2_1, 1)[0]

            if random.randrange(0, 5) == 2:
                result_list[ins1-1][0] = random.sample(index_type_2_1, 1)[0]

        elif chosen_p == p3:
            print(f"    {p3}")
            result_list = index_type_3.copy()
            random.shuffle(result_list)
            posibility = [random.randrange(90, 100) + round(random.random(), 2),
                          random.randrange(75, 90) + round(random.random(), 2),
                          random.randrange(65, 75) + round(random.random(), 2)]
            result_list = list(map(lambda x: [x[0], x[1]], list(zip(result_list, posibility))))

            ins1 = random.randrange(1, 3)

            if random.randrange(0, 5) == 3:
                result_list[ins1][0] = random.sample(index_type_3_1, 1)[0]

            if random.randrange(0, 5) == 2:
                result_list[ins1-1][0] = random.sample(index_type_3_1, 1)[0]

        else:
            print("ОШИБКА ОШИБКА SPL")

        return result_list



    def choose_medication(self, list_of_med):
        result = list_of_med.copy()

        return [result[0]]
