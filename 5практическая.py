a = int(input())
def steps_to_zero(a):
    steps = 0
    while a > 0:
        digit_sum = 0
        temp = a
        while temp > 0:
            digit_sum += temp % 10
            temp //=10

        a -= digit_sum
        steps +=1
    return steps
print("потребуется", steps_to_zero(a),"шагов(шага)")
