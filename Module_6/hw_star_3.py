def apply_pipeline(value, *functions):
    for function in functions:
        # результат сразу передаем дальше
        value = function(value)
    return value


print(apply_pipeline(" Hello ", str.strip, str.lower))
