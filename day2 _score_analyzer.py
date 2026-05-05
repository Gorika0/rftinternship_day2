#calculate average
marks=[78,85,90,67,85,92,78]
average=sum(marks)/len(marks)
print("average:",average)
#get highest or lowset
def high_low(marks):
    return max(marks),min(marks)
print("highest,lowest marks:",high_low(marks))
#count student above average
def count(marks,avg):
    count=0
    for m in marks:
        if m>avg:
            count+=1
    return count
print("student above average:",count(marks,average))
#grade distribution
def grade(marks):
    grades={"A":0,"B":0,"C":0,"D":0}

    for m in marks:
        if m>=90:
            grades["A"]+=1
        elif m>=75:
            grades["B"]+=1
        elif m>=50:
            grades["C"]+=1
        else:
            grades["FAIL"]+=1
    return grades
print("grade distribution:",grade(marks))
