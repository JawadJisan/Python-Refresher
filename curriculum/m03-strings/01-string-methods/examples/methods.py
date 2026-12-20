line = "  Ada , Lovelace ,1815 "
parts = [p.strip() for p in line.split(",")]
print(parts)                            # ['Ada', 'Lovelace', '1815']
print(" | ".join(parts))                # Ada | Lovelace | 1815

course = "python for beginners"
print(course.title())                   # Python For Beginners
print(course.replace("for", "basics for"))
print("python" in course, course.startswith(("py", "js")))
print(course.find("for"), course.find("java"))   # 7 -1
print("a  b   c".split())               # ['a', 'b', 'c']
print("report.pdf".removesuffix(".pdf"))
