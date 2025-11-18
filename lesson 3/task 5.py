# C форматной строкой
seconds = int(input("Ведите количество секунд: "))
print(f"Время: {seconds // 3600:02}:{seconds % 3600 // 60:02}:{seconds % 60:02}"
      )

# Без форматной строки
print(
    "Время: ",
    str(seconds // 3600).zfill(2),":",
    str(seconds % 3600 // 60).zfill(2),":",
    str(seconds % 60).zfill(2),
    sep="",
)