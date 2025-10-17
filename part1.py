#1
t1 = 1, 4, 3, 4, 5
t2 = 3, 4, 5, 6, 7
t3 = 5, 4, 3, 8, 9
result = tuple(set(t1) & set(t2) & set(t3))
print("Спільні елементи: ", result)

#2
unique_t1 = tuple(set(t1) - set(t2) - set(t3))
unique_t2 = tuple(set(t2) - set(t1) - set(t3))
unique_t3 = tuple(set(t3) - set(t1) - set(t2))
print("Унікальні для t1:", unique_t1)
print("Унікальні для t2:", unique_t2)
print("Унікальні для t3:", unique_t3)

#3
same_position = tuple(
    t1[i] for i in range(min(len(t1), len(t2), len(t3)))
    if t1[i] == t2[i] == t3[i]
)
print("Однакові елементи на тих самих позиціях:", same_position)
