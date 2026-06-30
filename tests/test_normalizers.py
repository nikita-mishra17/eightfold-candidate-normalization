from src.normalizers.phone import normalize_phone
from src.normalizers.email import normalize_email
from src.normalizers.skills import normalize_skill

print(normalize_phone("+91 7735612546"))
print(normalize_email(" MishNiki1704@GMAIL.COM "))
print(normalize_skill("python"))
print(normalize_skill("JAVA"))