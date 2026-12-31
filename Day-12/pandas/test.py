import pandas as pd
data={
    "question":[
        "What is the admission process?.",
        "What is the exam fee?.",
        "When does college reopnes?."
    ],
    "expected_answer":[
        "submit the admission form.",
        "The Exam fee is 1000.",
        "College reopnes in after pongal 18 Jan."
    ],
    "actual_answer":[
        "Submit the admission form.",
        "The exam fee is 1500.",
        "College reopnes in June."
    ],
    "context":[
        "Admission require a complete form.",
        "Exam fee is 1000.",
        "College reopens in June. "
    ]
}

df = pd.DataFrame(data)
#print(df.head())
#print(df.shape)
#df.info()

#df.to_csv("test_cases.csv")
#print("Saved successfully")

#print(df[['question','context']])

#print(df[df['context'] == "Exam fee is 1000."])

passed = df[df['expected_answer'] == df['actual_answer']]
print(passed)