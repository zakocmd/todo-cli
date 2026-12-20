"""Sadə konsol to-do proqramı."""

import json
from pathlib import Path

# Tapşırıqlar main.py ilə eyni qovluqdakı bu faylda saxlanılır.
TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Tapşırıqları fayldan oxuyur. Fayl yoxdursa, boş siyahı qaytarır."""
    if not TASKS_FILE.exists():
        return []
    return json.loads(TASKS_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks):
    """Tapşırıqları fayla yazır."""
    text = json.dumps(tasks, ensure_ascii=False, indent=2)
    TASKS_FILE.write_text(text, encoding="utf-8")


def show_tasks(tasks):
    """Bütün tapşırıqları nömrə ilə göstərir."""
    if not tasks:
        print("Siyahı boşdur.")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def add_task(tasks):
    """Yeni tapşırıq əlavə edir."""
    title = input("Tapşırığın adı: ").strip()
    if not title:
        print("Tapşırığın adı boş ola bilməz.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Tapşırıq əlavə edildi.")


def complete_task(tasks):
    """Seçilmiş tapşırığı tamamlandı kimi işarələyir."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        number = int(input("Tamamlanan tapşırığın nömrəsi: "))
    except ValueError:
        print("Zəhmət olmasa, rəqəm yaz.")
        return
    if not 1 <= number <= len(tasks):
        print("Belə nömrə yoxdur.")
        return
    tasks[number - 1]["done"] = True
    save_tasks(tasks)
    print("Tapşırıq tamamlandı kimi işarələndi.")


def delete_task(tasks):
    """Seçilmiş tapşırığı siyahıdan silir."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        number = int(input("Silinən tapşırığın nömrəsi: "))
    except ValueError:
        print("Zəhmət olmasa, rəqəm yaz.")
        return
    if not 1 <= number <= len(tasks):
        print("Belə nömrə yoxdur.")
        return
    removed = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Tapşırıq silindi: {removed['title']}")


def main():
    try:
        tasks = load_tasks()
    except ValueError:
        print("tasks.json faylı zədələnib. Onu düzəlt və proqramı yenidən başlat.")
        return

    while True:
        print("\n--- To-Do ---")
        print("1. Tapşırıq əlavə et")
        print("2. Siyahıya bax")
        print("3. Tamamlandı kimi işarələ")
        print("4. Tapşırığı sil")
        print("0. Çıxış")
        choice = input("Seçim: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "0":
            print("Sağ ol!")
            break
        else:
            print("Yanlış seçim. 0, 1, 2, 3 və ya 4 yaz.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProqram dayandırıldı.")
