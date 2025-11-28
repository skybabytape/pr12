import random
import string

def generate_password(length=12):
    """
    Простой генератор паролей
    """
    # Все возможные символы для пароля
    characters = string.ascii_letters + string.digits + "!@#$%"
    
    # Генерируем пароль
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password

def main():
    print("🎯 ГЕНЕРАТОР ПАРОЛЕЙ")
    print("-" * 20)
    
    try:
        # Запрашиваем длину пароля
        length = int(input("Введите длину пароля (по умолчанию 12): ") or "12")
        
        # Запрашиваем количество паролей
        count = int(input("Сколько паролей сгенерировать? (по умолчанию 1): ") or "1")
        
        print("\n" + "=" * 30)
        print("ВАШИ ПАРОЛИ:")
        print("=" * 30)
        
        # Генерируем и выводим пароли
        for i in range(count):
            password = generate_password(length)
            print(f"{i+1}. {password}")
            
    except ValueError:
        print("❌ Ошибка! Введите корректное число.")
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")

# Запускаем программу
if __name__ == "__main__":
    main()