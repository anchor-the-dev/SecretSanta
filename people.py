import json
import random
import sys
from pprint import pprint


class people:
    def __init__(self, file="people.jsonl", /, seed=None):
        if seed is not None:
            random.seed()
        self.file = file

    def create(self, name, number):
        number = self.parse_number(number)
        r = self.read()
        for person in r:
            if person.get("number") == number:
                person["name"] = name.strip()
                with open(self.file, "w", encoding="utf-8") as f:
                    f.writelines(json.dumps(item, ensure_ascii=False) + "\n" for item in r)
                break
        else:
            j = {"name": name.strip(), "number": number}
            with open(self.file, "a", encoding="utf-8") as f:
                json.dump(j, f, ensure_ascii=False)
                f.write("\n")

        r = self.read()
        #os.unlink(self.file)
        for i in r:
            print(json.dumps(i, ensure_ascii=False))

            """
            with open(self.file, "a") as f:
                json.dump(j, f, ensure_ascii=False)
                f.write("\n")
            """

            


    def parse_number(self, number):
        return number.replace(" ","").replace("+","")

    def get(self, number):
        for i in self.read():
            if i.get("number") == self.parse_number(number):
                return i
        return None

    def read(self):
        with open(self.file, "r") as f:
            lines = f.readlines()
        return [json.loads(x) for x in lines]

    def remove(self, number):
        r = self.read()

        write = []
        n = self.parse_number(number)

        for i in r:
            if i.get("number") == n:
                continue
            write.append(json.dumps(i, ensure_ascii=False) + "\n")
        
        with open(self.file, "w", encoding="utf-8") as f:
            f.writelines(write)

    def get_shuffled(self):
        people = self.read()
        random.shuffle(people)
        return people

    def get_pairs(self):
        r = self.get_shuffled()
        pairs = [[r[-1], r[0]]]

        for i in range(len(r)-1):
            pairs.append([r[i], r[i+1]])

        return pairs

    def print(self):
        for i in self.get_pairs():
            print(f"{i[0]["name"]} -> {i[1]["name"]}")

if __name__=="__main__":
    manager = people()
    if len(sys.argv) > 1:
        match sys.argv [1]:
            case "-add" | "-a":
                manager.create(input("type name "), input("type number "))
            case "-r" | "-remove":
                manager.remove(input("enter number "))



#pprint(manager.get_shuffled())
    else:
        pprint(manager.read())
