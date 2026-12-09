import tkinter as tk
 
class QuizApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Quiz Game") 
        self.score = 0
        self.current_question = 0

        self.questions = [
            {
                "question": "What is the return type of function id?",
                "options" : ["Float", "Int", "Dict", "Bool"],
                "correct" : 1
            },
            {
                "question" : "Which of the following data type is not supported in python?",
                "options" : ["String", "Numbers", "Slice", "LIst"],
                "correct" : 2
            },
            {
                "question" : "Select the reserved keyword in python?",
                "options" : ["else", "raise", "for", "All of the above"],
                "correct" : 3
            },
            {
                "question" : "What is the maximum possible length(characters) of an identifier?",
                "options" : ["32", "31", "49", "35"],
                "correct" : 1

            },
            {
                "question" : "What will be the output of 7^10 in python?",
                "options" : ["13", "70", "3", "1"],
                "correct" : 0
            }           
         ]

        self.setup_ui()
        self.show_question()

    def setup_ui(self):
        self.root.geometry("1000x500")

        self.question_label = tk.Label(self.root, text="",
                                      font=("Arial",14))
        self.question_label.pack(pady=20)   

        self.options_frame = tk.Frame(self.root)
        self.options_frame.pack(pady=20)    

        self.score_label = tk.Label(self.root, text="Score: 0", font=("Arial",12))
        self.score_label.pack  (pady=10)   

    def show_question(self):  
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        question = self.questions[self.current_question]
        self.question_label.config(text=question["question"])

        for i, option in enumerate(question["options"]):
            btn = tk.Button(self.options_frame, text=option,
                           command=lambda idx=i: self.check_answer(idx),
                           width=20)
            btn.pack(pady=5)
    def check_answer(self,selected_idx):
        correct_idx = self.questions[self.current_question]["correct"]

        if selected_idx == correct_idx:
            self.score += 1
            print("Correct!")
        else:
            print("Wrong")

        self.score_label.config(text=f"Score: {self.score}")
        self.next_question()


    def next_question(self):
        self.current_question += 1
         
        if self.current_question < len(self.questions):
            self.show_question()
        else:
            self.show_results()

    def show_results(self):
        self.question_label.config(text="Quiz Completed!")
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        result = tk.Label(self.options_frame,
                         text=f"Final Score: {self.score}/{len(self.questions)}")
        result.pack(pady=20)
    
    def run(self):
        self.root.mainloop()
    
if __name__ == "__main__":
     app = QuizApp()
     app.run()

