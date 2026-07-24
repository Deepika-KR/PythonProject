class Parent:
    def house(self):
        print("This is parent house")

class Child(Parent):
    def bike(self):
        print("This is child bike")

c = Child()
c.bike()
c.house()

class ChatBot():
    def welcome_user(self):
        print("Welcome to Gen AI chatbot")
    def collect_question(self,question):
        print("User Question:", question)

class CustomerSupportChatBot(ChatBot):
    def solve_customer_issue(self):
        print("Solving Customer issue using AI")
class CourseCounsellingBot(ChatBot):
    def suggest_course(self):
        print("Suggesting best course using AI")

bot1 = CustomerSupportChatBot()
bot1.welcome_user()
bot1.collect_question("Why my outlook is not working?")
bot1.solve_customer_issue()

print("-------------------")
bot2 = CourseCounsellingBot()
bot2.welcome_user()
bot2.collect_question("Which course is best for me?")
bot2.suggest_course()
