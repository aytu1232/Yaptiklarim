# lst1 = [1,2,3]
# lst2 = [1,2,3,4]

# result = type(lst1)
# result = type(lst2)

# print(result)

# import datetime


# class Person :
    
#     address ="no location"
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         print("init metodu calıştı.")
#     def intro (self):
#         print("hello there "+self.name)
#     def calculateAge(self):
#         self.age = datetime.datetime.strptime(self.age,"%d/%m/%Y")
#         simdi = datetime.datetime.today()
#         fark = simdi - self.age
        
#         return int(fark.days / 365.25)
# p1 = Person("aytu",age = input(" yaş gün/ay/yıl olarak"))
# p2 = Person("meryem",age = input(" yaş gün/ay/yıl olarak"))

# p1.address ="ankara"
# p2.address = "istanbul"

# print(p1)
# print(p2)
# p1.intro()
# p2.intro()
# print(f"name : {p1.name} age : {p1.calculateAge()} location : {p1.address}")
# print(f"name : {p2.name} age : {p2.calculateAge()} location : {p2.address}")

# today = datetime.datetime.today
# print(today)


# class Circle :
#     pi = 3.14

#     def __init__(self, yaricap = 1):
#         self.yaricap = yaricap

#     def cevre_hesapla(self):
#         return 2 * self.pi + self.yaricap
    
#     def alan_hesapla(self):
#         return (self.pi *  (self.yaricap**2))

# c1 = Circle()
# c2 = Circle(5)

# print(f"c1: alan = {c1.alan_hesapla()} ve c1 : cevre {c1.cevre_hesapla()}")
# print(f"c2: alan = {c2.alan_hesapla()} ve c2 : cevre {c2.cevre_hesapla()}")

# ---------------------------İNHERİTANCE ---------------------------

# class Person():
#     def __init__(self, fname, lname):
#         self.firstName = fname
#         self.lastName = lname
#         print("person created")

#     def who_am_i(self):
#         print("i am a person")

#     def eat(self):
#         print("i am eating")


# class Student(Person):
#     def __init__(self, fname , lname , number):
#         Person.__init__(self, fname , lname)
#         print("öğrenci created")
#         self.studentNumber = number
#     def who_am_i(self):
#         print("i am a student")
# class Teacher(Person):
#     def __init__(self, fname, lname, branch):
#         super().__init__(fname, lname)
#         self.branch = branch
#     def who_am_i(self):
#         print(f"i am  {self.branch} teacher")
    
# p1 = Person("aytu"," meryem")
# s1 = Student("john"," artem",31)
# t1 = Teacher("miller","anna","math")

# print(p1.firstName +""+ p1.lastName)
# print(s1.firstName +""+ s1.lastName +" "+str(s1.studentNumber))

# t1.who_am_i()
# p1.who_am_i()
# s1.who_am_i()
# p1.eat()
# s1.eat()

class Question :
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self,answer):

        return self.answer == answer
class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        self.questionIndex = 0
    def getQuestion(self):
        return self.questions[self.questionIndex]
    def displayQuestion(self):
        question = self.getQuestion()
        print(f"Soru {self.questionIndex+1}: {question.text}")
        for q in question.choices :
            print("-"+ q)
        answer = input("cevap: ")
        self.guess(answer)
        self.loadQuestion()
    def guess(self,answer):
        question = self.getQuestion()
        if question.checkAnswer(answer):
            self.score +=1
        self.questionIndex += 1 
        
    def loadQuestion(self):
        if len(self.questions)==self.questionIndex:
            self.showScore()
            self.displayProgress() 
        else:
            self.displayProgress()
            self.displayQuestion() 
              
    def showScore (self):
        print(f"score: {self.score}")
    def displayProgress(self):
        totalQuestion = len(self.questions)
        questionNumber = self.questionIndex + 1
        
        if questionNumber > totalQuestion:
            print("Quiz bitti")
        else:
            print(f"Question {questionNumber} of {totalQuestion}".center(100,"*"))
            

q1 =Question("en iyi programlama dili hangisidir",["python","java","javascript","C#"],"python")
q2 =Question("en ünlü programlama dili hangisidir",["python","java","javascript","C#"],"python")
q3 =Question("en kazanclı programlama dili hangisidir",["python","java","javascript","C#"],"python")
questions = [q1,q2,q3]
quiz = Quiz(questions)
quiz.loadQuestion()