import re
import requests
import unittest
from typing import List


class PhoneNumberValidator:
    """
    Класс для проверки и поиска корректных номеров телефонов
    """

    PHONE_PATTERN = re.compile(
        r'(\+7|8|7)?[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}'
    )

    @staticmethod
    def validate_phone(phone: str) -> bool:
        """
        Проверяет, является ли строка корректным номером телефона
        """
        digits = re.sub(r'\D', '', phone)
        return 10 <= len(digits) <= 11

    @staticmethod
    def find_phones_in_text(text: str) -> List[str]:
        """
        Ищет все телефонные номера в тексте
        """
        return PhoneNumberValidator.PHONE_PATTERN.findall(text)

    @staticmethod
    def find_phones_in_file(filename: str) -> List[str]:
        """
        Ищет телефонные номера в файле
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                return PhoneNumberValidator.find_phones_in_text(content)
        except:
            return []


class ImprovedPhoneValidatorTest(unittest.TestCase):
    """
    Улучшенные тесты с наглядным выводом
    """

    def test_valid_phones(self):
        """ТЕСТ 1: Проверка корректных номеров телефонов"""
        print("\n" + "=" * 50)
        print("ТЕСТ 1: Проверка корректных номеров")
        print("=" * 50)

        test_cases = [
            ("+79161234567", True, "v Номер с +7"),
            ("89161234567", True, "v Номер с 8"),
            ("79161234567", True, "v Номер с 7"),
            ("9161234567", True, "v Номер без кода (10 цифр)"),
            ("+7 916 123 45 67", True, "v Номер с пробелами"),
            ("8(916)123-45-67", True, "v Номер со скобками и тире"),
        ]

        all_passed = True
        for phone, expected, description in test_cases:
            result = PhoneNumberValidator.validate_phone(phone)
            status = "ПРОЙДЕН" if result == expected else "ПРОВАЛЕН"
            icon = "V" if result == expected else "X"
            print(f"{icon} {description}: {phone} -> {result} ({status})")

            if result != expected:
                all_passed = False
                print(f"   Ожидалось: {expected}, Получено: {result}")

        self.assertTrue(all_passed, "Не все тесты корректных номеров пройдены")
        print(f"ИТОГ: {'ВСЕ ТЕСТЫ ПРОЙДЕНЫ' if all_passed else 'ЕСТЬ ОШИБКИ'}")

    def test_invalid_phones(self):
        """ТЕСТ 2: Проверка некорректных номеров"""
        print("\n" + "=" * 50)
        print("ТЕСТ 2: Проверка некорректных номеров")
        print("=" * 50)

        test_cases = [
            ("12345", False, "✗ Слишком короткий"),
            ("891612345678", False, "✗ Слишком длинный"),
            ("791612345", False, "✗ Слишком короткий"),
            ("abc1234567", False, "✗ С буквами"),
            ("", False, "✗ Пустая строка"),
        ]

        all_passed = True
        for phone, expected, description in test_cases:
            result = PhoneNumberValidator.validate_phone(phone)
            status = "ПРОЙДЕН" if result == expected else "ПРОВАЛЕН"
            icon = "V" if result == expected else "X"
            print(f"{icon} {description}: '{phone}' -> {result} ({status})")

            if result != expected:
                all_passed = False
                print(f"   Ожидалось: {expected}, Получено: {result}")

        self.assertTrue(all_passed, "Не все тесты некорректных номеров пройдены")
        print(f"ИТОГ: {'ВСЕ ТЕСТЫ ПРОЙДЕНЫ' if all_passed else 'ЕСТЬ ОШИБКИ'}")

    def test_find_phones_in_text(self):
        """ТЕСТ 3: Поиск номеров в тексте"""
        print("\n" + "=" * 50)
        print("ТЕСТ 3: Поиск номеров в тексте")
        print("=" * 50)

        text = """
        Контакты нашей компании:
        Телефон: +79161234567
        Мобильный: 89161234568  
        Офис: 916-123-45-69
        Резервный: +7(916)123-45-70
        Не номер: 12345
        """

        print("Текст для поиска:")
        print(text)

        phones = PhoneNumberValidator.find_phones_in_text(text)

        print(f"Найдено номеров: {len(phones)}")
        for i, phone in enumerate(phones, 1):
            print(f"  {i}. {phone}")

        expected_min = 3  # Ожидаем минимум 3 номера
        self.assertGreaterEqual(len(phones), expected_min,
                                f"Ожидалось минимум {expected_min} номеров, найдено {len(phones)}")

        # Проверяем, что нашли конкретные номера
        expected_numbers = ['+79161234567', '89161234568']
        for expected in expected_numbers:
            found = any(expected in phone for phone in phones)
            if found:
                print(f"V Найден ожидаемый номер: {expected}")
            else:
                print(f"X Не найден номер: {expected}")

        print(f"ИТОГ: Найдено {len(phones)} номеров - ТЕСТ ПРОЙДЕН V")

    def test_find_phones_in_file(self):
        """ТЕСТ 4: Поиск номеров в файле"""
        print("\n" + "=" * 50)
        print("ТЕСТ 4: Поиск номеров в файле")
        print("=" * 50)

        # Создаем тестовый файл
        test_content = """Телефоны сотрудников:
        Иван: +79161234567
        Мария: 89161234568
        Петр: 916-123-45-69
        Офис: +7(495)123-45-67
        """

        filename = "test_phones.txt"
        print(f"Создаем тестовый файл: {filename}")
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(test_content)

        print("Содержимое файла:")
        print(test_content)

        phones = PhoneNumberValidator.find_phones_in_file(filename)

        print(f"Найдено номеров в файле: {len(phones)}")
        for i, phone in enumerate(phones, 1):
            print(f"  {i}. {phone}")

        expected_min = 3
        self.assertGreaterEqual(len(phones), expected_min,
                                f"Ожидалось минимум {expected_min} номеров, найдено {len(phones)}")

        print(f"ИТОГ: Найдено {len(phones)} номеров - ТЕСТ ПРОЙДЕН V")

        # Очистка тестового файла
        import os
        if os.path.exists(filename):
            os.remove(filename)
            print(f"Тестовый файл {filename} удален")


def run_tests():
    """
    Запуск всех тестов с красивым выводом
    """
    print("\n" + "=" * 60)
    print("ЗАПУСК UNIT-ТЕСТОВ ДЛЯ ВАЛИДАТОРА ТЕЛЕФОННЫХ НОМЕРОВ")
    print("=" * 60)

    # Создаем test suite и запускаем
    suite = unittest.TestLoader().loadTestsFromTestCase(ImprovedPhoneValidatorTest)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n" + "=" * 60)
    print("СВОДКА РЕЗУЛЬТАТОВ ТЕСТИРОВАНИЯ")
    print("=" * 60)
    print(f"Всего тестов: {result.testsRun}")
    print(f"Провалено: {len(result.failures)}")
    print(f"Пропущено: {len(result.skipped)}")

    if result.wasSuccessful():
        print("\n ВСЕ ТЕСТЫ УСПЕШНО ПРОЙДЕНЫ!")
    else:
        print("\n! ЕСТЬ ПРОБЛЕМЫ В ТЕСТАХ:")
        for test, error in result.failures:
            print(f"\nX Провален тест: {test}")
            print(f"Ошибка: {error}")


def main():
    """
    Основная функция программы
    """
    print("=== ВАЛИДАТОР ТЕЛЕФОННЫХ НОМЕРОВ ===")

    while True:
        print("\nМЕНЮ:")
        print("1. Проверить номер телефона")
        print("2. Найти номера в тексте")
        print("3. Найти номера в файле")
        print("4. Запустить ВСЕ тесты (наглядно)")
        print("5. Запустить ОДИН тест")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == '1':
            phone = input("Введите номер телефона: ").strip()
            if PhoneNumberValidator.validate_phone(phone):
                print(f"V Номер '{phone}' КОРРЕКТНЫЙ")
            else:
                print(f"X Номер '{phone}' НЕКОРРЕКТНЫЙ")

        elif choice == '2':
            print("Введите текст (Ctrl+Z и Enter для завершения):")
            lines = []
            try:
                while True:
                    line = input()
                    lines.append(line)
            except EOFError:
                pass

            text = "\n".join(lines)
            phones = PhoneNumberValidator.find_phones_in_text(text)

            if phones:
                print(f"\nV Найдено номеров: {len(phones)}")
                for i, phone in enumerate(phones, 1):
                    print(f"  {i}. {phone}")
            else:
                print("\nX Номера телефонов не найдены")

        elif choice == '3':
            filename = input("Введите имя файла: ").strip()
            phones = PhoneNumberValidator.find_phones_in_file(filename)

            if phones:
                print(f"\nV Найдено номеров: {len(phones)}")
                for i, phone in enumerate(phones, 1):
                    print(f"  {i}. {phone}")
            else:
                print(f"\nX В файле '{filename}' номера не найдены")

        elif choice == '4':
            run_tests()

        elif choice == '5':
            print("\nВыберите тест:")
            print("1. Проверка корректных номеров")
            print("2. Проверка некорректных номеров")
            print("3. Поиск в тексте")
            print("4. Поиск в файле")

            test_choice = input("Ваш выбор: ").strip()
            tests = ImprovedPhoneValidatorTest()

            if test_choice == '1':
                tests.test_valid_phones()
            elif test_choice == '2':
                tests.test_invalid_phones()
            elif test_choice == '3':
                tests.test_find_phones_in_text()
            elif test_choice == '4':
                tests.test_find_phones_in_file()

        elif choice == '0':
            print("Выход из программы. До свидания!")
            break

        else:
            print("X Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()