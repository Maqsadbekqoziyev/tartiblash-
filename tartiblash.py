from datetime import datetime

students = []

print("O'quvchilarni kiriting (Ism Familiya Mat Eng Ona)")
print("Tugatish uchun bo'sh qator qoldiring:\n")

while True:
    line = input()

    if line == "":
        break

    parts = line.split()

    full_name = parts[0] + " " + parts[1]
    math = int(parts[2])
    english = int(parts[3])
    mother_tongue = int(parts[4])

    total = math + english + mother_tongue

    # 🕒 real vaqt + sana
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    students.append({
        "full_name": full_name,
        "math": math,
        "english": english,
        "mother_tongue": mother_tongue,
        "total": total,
        "time": now
    })

# Saralash
students_sorted = sorted(students, key=lambda x: x["total"], reverse=True)

# Natija
print("\n📊 NATIJA:")
for i, s in enumerate(students_sorted, 1):
    print(f"{i}. {s['full_name']} | Jami: {s['total']} | 🕒 {s['time']}")