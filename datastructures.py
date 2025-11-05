# Tuples
names = ("Willis", "Andrew", "Brian", "Simon", "Wamyama", 100, 20.5)
print(names[3])
print(names[0])
print(names[4])

names2 = list(names)
names2[3] = "James"
print(names2[3])

# Lists
cars = ["Subaru", "Audi", "Mercedes", "Toyota", "Nissan", "Range", "BMW", 500, 89.645, True]
print(cars[5])
print(cars[1])
print(cars[8])
print(cars[2])
cars[2] = "Mercedes Benz"
print(cars[2])
cars.append("VW")
cars.append("Suzuki")
cars.append("Mazda")

print(cars[11])

print(len(cars))

# Dictionary
marks = {"James":78, "Brian": 80, "Willis":82, "Simon":84, "Andrew":86}
print(marks["Brian"])
marks["Andrew"] = 89
print(marks["Andrew"])

marks["Wanyama"] = 90

print(marks["Wanyama"])

marks.update({"John":92})

print(marks["John"])

# Sets
pupils = {"Jane", "Mike", "Angel","Mary", "John","Mike", "James", "Angel", "Mary"}
print(pupils)

# Nested structures
candidates = {
    "Index 1":{
        "name": "James",
        "marks": 89
    },
    "Index 2":{
        "name": "Michael",
        "marks": 93
    },
    "Index 3":{
        "name": "Willis",
        "marks": 90
    }
}
print(candidates["Index 1"]["name"])
print(candidates["Index 3"]["marks"])