'''
game explanation :
game will ask the user series of questions and based on that questions
it will grant you prices game like kon banega karodpati
'''
questions = [
    ["Who is the President of India?", "Draupadi Murmu", "Pratibha Patil", "Narendra Modi", "Amit Shah", 1],
    ["Who is known as the 'Iron Man of India'?", "Subhas Chandra Bose", "Jawaharlal Nehru", "Sardar Vallabhbhai Patel", "Bhagat Singh", 3],
    ["Which is the largest planet in our solar system?", "Earth", "Mars", "Jupiter", "Saturn", 3],
    ["What is the capital of Maharashtra?", "Pune", "Mumbai", "Nagpur", "Nashik", 2],
    ["Who wrote the National Anthem of India?", "Rabindranath Tagore", "Bankim Chandra Chatterjee", "Sarojini Naidu", "Premchand", 1],
    ["Which organ purifies our blood?", "Heart", "Lungs", "Kidney", "Stomach", 3],
    ["Who was the first Indian to travel to space?", "Kalpana Chawla", "Sunita Williams", "Rakesh Sharma", "Vikram Sarabhai", 3],
    ["In which year did India win its first Cricket World Cup?", "1983", "2011", "2007", "1992", 1],
    ["Which city is known as the Pink City?", "Udaipur", "Jaipur", "Jodhpur", "Bikaner", 2],
    ["What is the chemical symbol for Water?", "O2", "CO2", "H2O", "NaCl", 3],
    ["Who is the CEO of Google (Alphabet)?", "Satya Nadella", "Elon Musk", "Mark Zuckerberg", "Sundar Pichai", 4],
    ["Which festival is known as the festival of lights?", "Holi", "Diwali", "Eid", "Christmas", 2],
    ["What is the national currency of India?", "Dollar", "Yen", "Rupee", "Euro", 3],
    ["Which is the longest river in India?", "Yamuna", "Ganga", "Godavari", "Narmada", 2],
    ["Who is known as the God of Cricket?", "Sachin Tendulkar", "M.S. Dhoni", "Virat Kohli", "Kapil Dev", 1]
]
prizes = [1000, 5000, 7000, 9000, 10000, 17000, 20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000]
i = 0
for question in questions:
   
    sum = 0
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

    #check wheather the answer is correct or not
    a = int(input("Enter your answer: 1 for a , 2 for b, 3 for c and 4 for d: "))
    if(question[5] == a):
        print("Correct Answer")
    else:
        print(f"Wrong Answer, The correct answer is:  {question[5]}")
        print("Better luck next time")
        break
    sum += prizes[i]
    print(f"You Won {sum}")
    i += 1