import base64

original = "Учебный проект"
encoded = base64.b64encode(original.encode("utf-8")).decode("ascii")
decoded = base64.b64decode(encoded).decode("utf-8")

print(f"Исходная строка: {original}")
print(f"Base64: {encoded}")
print(f"Восстановленная строка: {decoded}")
