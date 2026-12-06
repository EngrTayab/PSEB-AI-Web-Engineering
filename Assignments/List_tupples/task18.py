record = ("BSCS-07", "Bilal", (78, 85, 90))

roll,name,marks=record

recordlist=list(record)

marks=recordlist[2] +(88,)
markssorted=sorted(marks,reverse=True)

print(roll,name,markssorted,max(markssorted),len(markssorted))



