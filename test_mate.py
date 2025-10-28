import os

class DiscreteMathTest:
    def __init__(self):
        self.score = 0
        self.questions = [
            {
                "question": "1. Convertir el número binario $1011_2$ a decimal.",
                "options": [
                    "a) 10",
                    "b) 11",
                    "c) 13",
                    "d) 15"
                ],
                "answer": "b"
            },
            {
                "question": "2. ¿Cuál es el valor decimal del número hexadecimal $2A_{16}$?",
                "options": [
                    "a) 32",
                    "b) 42",
                    "c) 44",
                    "d) 52"
                ],
                "answer": "b"
            },
            {
                "question": "3. El número decimal $25_{10}$ representado en binario es:",
                "options": [
                    "a) $10011_2$",
                    "b) $10101_2$",
                    "c) $11001_2$",
                    "d) $11011_2$"
                ],
                "answer": "c"
            },
            {
                "question": "4. Convertir el número octal $37_8$ a su equivalente decimal.",
                "options": [
                    "a) 23",
                    "b) 31",
                    "c) 35",
                    "d) 39"
                ],
                "answer": "b"
            },
            {
                "question": "5. ¿Cuál es la representación hexadecimal del número binario $11010110_2$?",
                "options": [
                    "a) $D6_{16}$",
                    "b) $6D_{16}$",
                    "c) $B6_{16}$",
                    "d) $6B_{16}$"
                ],
                "answer": "a"
            },
            {
                "question": "6. ¿Cuántos símbolos (dígitos) diferentes se utilizan en el sistema de numeración hexadecimal?",
                "options": [
                    "a) 10",
                    "b) 12",
                    "c) 16",
                    "d) 20"
                ],
                "answer": "c"
            },
            {
                "question": "7. ¿Qué significa el acrónimo ASCII?",
                "options": [
                    "a) American Standard Code for Information Interchange",
                    "b) Advanced System Code for Internet Interface",
                    "c) American Standard Computer Interface Instruction",
                    "d) Alphanumeric Standard Code for Internal Information"
                ],
                "answer": "a"
            },
            {
                "question": "8. ¿Cuál es el valor decimal ASCII estándar para el carácter 'A' mayúscula?",
                "options": [
                    "a) 65",
                    "b) 97",
                    "c) 48",
                    "d) 32"
                ],
                "answer": "a"
            },
            {
                "question": "9. ¿Cuántos bits utiliza la codificación ASCII estándar (no extendida) para representar un carácter?",
                "options": [
                    "a) 6 bits",
                    "b) 7 bits",
                    "c) 8 bits",
                    "d) 16 bits"
                ],
                "answer": "b"
            },
            {
                "question": "10. El número $123_b$ es válido si la base $b$ es:",
                "options": [
                    "a) $b = 2$",
                    "b) $b = 3$",
                    "c) $b = 4$",
                    "d) $b = 10$"
                ],
                "answer": "c"
            }
        ]

    def clear_screen(self):
        # Limpia la consola. 'cls' es para Windows, 'clear' para Linux/Mac
        os.system('cls' if os.name == 'nt' else 'clear')

    def run_test(self):
        self.clear_screen()
        print("=== Test sobre Sistemas de Números y Código ASCII ===\n")
        
        for i, q in enumerate(self.questions, 1):
            print(q["question"])
            for option in q["options"]:
                print(option)
            
            while True:
                user_answer = input("\nElige una opción (a/b/c/d): ").lower().strip()
                if user_answer in ['a', 'b', 'c', 'd']:
                    break
                print("Por favor ingresa una opción válida (a, b, c o d)")
            
            if user_answer == q["answer"]:
                self.score += 1
                print("✅ Correcto!")
            else:
                print(f"❌ Incorrecto! La respuesta correcta es {q['answer']}")
            
            input("\nPresiona Enter para continuar...")
            self.clear_screen()
        
        self.show_results()

    def show_results(self):
        print("=== Resultados ===")
        print(f"Puntuación final: {self.score}/{len(self.questions)}")
        if self.score >= 9:
            print("🎉 Excelente! Dominas la conversión entre bases y el código ASCII.")
        elif self.score >= 7:
            print("👍 Buen trabajo! Tienes una base sólida, sigue practicando.")
        elif self.score >= 5:
            print("😐 Puedes mejorar. Repasa las reglas de conversión y los valores ASCII clave.")
        else:
            print("📚 Debes repasar la unidad de Sistemas de Números y ASCII a fondo.")

if __name__ == "__main__":
    test = DiscreteMathTest()
    test.run_test()