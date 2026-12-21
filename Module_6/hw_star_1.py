def describe_student(name, *scores, **extra):
    average = sum(scores) / len(scores) if scores else 0
    return {"name": name, "scores": scores, "average": average, "extra": extra}


print(describe_student("Anna", 85, 90, 80, level="B2"))
