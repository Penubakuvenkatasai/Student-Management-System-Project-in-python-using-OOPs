class student:
    name=""
    rno=0
    mark1=0
    mark2=0
    mark3=0
    def __init__(self,name,rno,mark1,mark2,mark3):
        self.name=name
        self.rno=rno
        self.mark1=mark1
        self.mark2=mark2
        self.mark3=mark3


    def __str__(self):
        return self.name+"\t"+str(self.rno)+"\t"+str(self.mark1)+"\t"+str(self.mark2)+"\t"+str(self.mark3)
    def find_total(self):
        return self.mark1+ self.mark2+self.mark3
    def find_avg(self):
        return (self.mark1+self.mark2+self.mark3)/3

sdict={}
def add_student(s):
    student={}
    student['name']=s.name
    student['mark1']=s.mark1
    student['mark2']=s.mark2
    student['mark3']=s.mark3
    sdict[s.rno]=student
    print(student)
    sdict[s.rno]=s
    return "stored"
def select_student():
    print("srno\tname\tmark1\tmark2\tmark3\ttotal\tavg")
    for i,j in sdict.items():
        print(i,end="\t")
        print(j.name,j.rno,j.mark1,j.mark2,j.mark3,j.find_total(),j.find_avg(),sep="\t")
def search_student(rno):
    if rno in sdict.keys():
        print(sdict.get(rno))
    else:
        return "student not found"
def delete_student(rno):
    if rno in sdict.keys():
        del sdict[rno]
        return "deleted"
    else:
        return "student not found"
def update_student(rno,mark1,mark2,mark3):
    if s in sdict.keys():
        s.mark1=mark1
        s.mark2=mark2
        s.mark3=mark3
        add_student(s)
        return "updated"
    else:
        return "student not found"

while True:
    ch=int(input("Enter The Choice:\n1.ADD\n2.SELECTALL\n3.SEARCH\n4.DELETE\n5.UPDATE"))
    if ch==1:
        name=input("enter The Name:")
        rno=int(input("enter The srno:"))
        mark1=int(input("enter The mark1:"))
        mark2=int(input("enter The mark2:"))
        mark3=int(input("enter The mark3:"))
        s=student(name,rno,mark1,mark2,mark3)
        result=add_student(s)
        print(result)
    elif ch==2:
        select_student()
    elif ch==3:
        rno=int(input("Enter The srno:"))
        result=search_student(s)
        print(result)
    elif ch==4:
        rno=int(input("Enter The srno:"))
        result=delete_student(rno)
        print(result)
    elif ch==5:
        name=input("enter the name=")
        rno=int(input("Enter The srno:"))
        mark1=int(input("Enter The mark1:"))
        mark2=int(input("Enter The mark2:"))
        mark3=int(input("Enter The mark3:"))
        result=update_student(s.mark1,s.mark1,s.mark2,s.mark3)
        print(result)
    else:
        break
